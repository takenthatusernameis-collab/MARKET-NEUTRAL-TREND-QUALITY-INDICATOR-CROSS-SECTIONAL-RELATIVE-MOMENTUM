#!/usr/bin/env python3
"""Eight independent USD/BTC-relative weekly-decision Trend-Quality paper accounts.

The script is called by the existing serialized five-minute MEXC workflow. It
never places exchange orders and never changes the established daily accounts.
"""
from __future__ import annotations

import importlib.util
import json
import os
import sys
from copy import deepcopy
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from typing import Any

from trend_quality.btc_relative import (
    find_btc_benchmarks,
    rank_btc_relative_universe,
    size_mexc_notional,
)
from trend_quality.event_journal import (
    build_event_batch,
    order_event_batches,
    verify_event_batch,
)
from trend_quality.github_state import GitHubStatePublisher
from trend_quality.market_data_store import MarketDataStore
from trend_quality.mexc_api import MEXCPublicClient
from trend_quality.mexc_paper import MEXCRankings, rank_mexc_universe
from trend_quality.mexc_portfolio import (
    account_report,
    append_daily_equity,
    append_equity_snapshot,
    initial_portfolio_state,
    portfolio_nav,
    reset_daily_risk_window,
)
from trend_quality.paper_status import _equity_svg, _risk_profile
from trend_quality.ranking import Candidate
from trend_quality.weekly_simulations import (
    aggregate_daily_to_weekly,
    history_through,
    latest_completed_week_bar_ms,
    notional_fractions,
    update_daily_equity_from_snapshot,
)

DAY_MS = 86_400_000
INITIAL_CAPITAL = Decimal("100")
BASE_LEVERAGE = Decimal("2")
MAX_PAIRS_TO_CHECK = 100
MAX_CANDIDATES_PER_SIDE = 10
ZERO = Decimal("0")
ONE = Decimal("1")
TWO = Decimal("2")
PROBE_PROTOCOL = "PUBLISH_READBACK_THEN_FRESH_CHECKOUT"


def _load_btc_helpers():
    path = Path(__file__).with_name("btc_relative_paper_cycle.py")
    spec = importlib.util.spec_from_file_location("weekly_simulation_btc_helpers", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load established MEXC paper-cycle helpers")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


BTC = _load_btc_helpers()
CYCLE = BTC.CYCLE


def _dec(value: object, default: str = "0") -> Decimal:
    try:
        result = Decimal(str(default if value is None else value))
    except Exception:
        return Decimal(default)
    return result if result.is_finite() else Decimal(default)


def _account_configs() -> tuple[dict[str, str], ...]:
    rows: list[dict[str, str]] = []
    for family, label in (("usd", "USD-relative"), ("btc", "BTC-relative")):
        for signal_timeframe in ("daily", "weekly"):
            group = f"{family}_{signal_timeframe}"
            for sizing in ("equal", "inverse"):
                account_id = (
                    f"mexc-weekly-{family}-relative-{signal_timeframe}-q-"
                    f"{sizing}-100usdt-v1"
                )
                strategy_id = (
                    f"trend-quality-weekly-decision-{family}-relative-"
                    f"{signal_timeframe}-q-{sizing}-v1-100usdt"
                )
                rows.append({
                    "account_id": account_id,
                    "strategy_id": strategy_id,
                    "slug": sizing,
                    "group": group,
                    "family": family,
                    "family_label": label,
                    "signal_timeframe": signal_timeframe,
                    "decision_timeframe": "weekly",
                    "sizing_mode": sizing,
                    "label": (
                        f"{label} — {signal_timeframe.title()} Q / Weekly Decisions — "
                        f"{'Equal Exposure' if sizing == 'equal' else 'Inverse Volatility'}"
                    ),
                })
    return tuple(rows)


ACCOUNTS = _account_configs()
ACCOUNT_BY_ID = {row["account_id"]: row for row in ACCOUNTS}
GROUPS: dict[str, list[dict[str, str]]] = {}
for _config in ACCOUNTS:
    GROUPS.setdefault(_config["group"], []).append(_config)
for _group in GROUPS.values():
    _group.sort(key=lambda row: row["sizing_mode"])


class WeeklyPaperError(RuntimeError):
    """Raised when weekly paper state or execution invariants fail."""


def _load_state_chain(
    state_dir: Path,
) -> tuple[dict[str, dict[str, Any]], dict[str, bool], str | None, list[dict[str, Any]]]:
    batches: list[dict[str, Any]] = []
    for path in sorted((state_dir / "events").glob("**/*.json")):
        try:
            batch = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise WeeklyPaperError(f"Cannot read state event {path}: {exc}") from exc
        if not isinstance(batch, dict) or not verify_event_batch(batch):
            raise WeeklyPaperError(f"Invalid immutable state event batch: {path}")
        batches.append(batch)

    ordered = order_event_batches(batches)
    previous_hash: str | None = None
    states: dict[str, dict[str, Any]] = {}
    probes = {account_id: False for account_id in ACCOUNT_BY_ID}
    events: list[dict[str, Any]] = []
    for batch in ordered:
        if batch.get("previous_batch_hash") != previous_hash:
            raise WeeklyPaperError("Shared paper-event chain is broken or out of order")
        previous_hash = str(batch["batch_hash"])
        for event in batch["events"]:
            events.append(event)
            account_id = str(event.get("account_id", ""))
            if account_id not in ACCOUNT_BY_ID:
                continue
            payload = event.get("payload", {})
            details = payload.get("details", {}) if isinstance(payload, dict) else {}
            if (
                event.get("event_type") == "paper_state_recovery_probe"
                and isinstance(details, dict)
                and details.get("protocol") == PROBE_PROTOCOL
                and details.get("financial_state_created") is False
                and details.get("account_initialized") is False
                and details.get("orders_submitted") == 0
                and "portfolio_state" not in payload
            ):
                probes[account_id] = True
            state = payload.get("portfolio_state") if isinstance(payload, dict) else None
            if isinstance(state, dict) and state.get("account_id") == account_id:
                states[account_id] = state
    return states, probes, previous_hash, events


def _publish_events(
    rows: list[dict[str, Any]],
    server_ms: int,
    previous_hash: str | None,
) -> str:
    token = os.environ.get("GITHUB_TOKEN", "")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    if not token or not repository:
        raise WeeklyPaperError("Missing GitHub state-publisher configuration")
    run_id = os.environ.get("GITHUB_RUN_ID", "local")
    attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
    batch_id = f"weekly-multitimeframe-{run_id}-{attempt}-{server_ms}"
    batch = build_event_batch(
        run_id=batch_id,
        created_at_ms=int(server_ms),
        events=rows,
        previous_batch_hash=previous_hash,
    )
    result = GitHubStatePublisher(
        repository,
        token,
        branch="state",
        worktree_path=os.environ.get("PAPER_STATE_DIR"),
    ).publish_batch(batch)
    if not result.batch_hash:
        raise WeeklyPaperError("GitHub state publisher returned no batch hash")
    return str(result.batch_hash)


def _probe_event(config: dict[str, str], server_ms: int, batch_id: str) -> dict[str, Any]:
    account_id = config["account_id"]
    return {
        "event_id": f"{batch_id}-{account_id}",
        "idempotency_key": f"{batch_id}-{account_id}",
        "account_id": account_id,
        "strategy_id": config["strategy_id"],
        "occurred_at_ms": int(server_ms),
        "event_type": "paper_state_recovery_probe",
        "payload": {
            "details": {
                "protocol": PROBE_PROTOCOL,
                "purpose": "Verify weekly paper state publisher before account initialization",
                "financial_state_created": False,
                "account_initialized": False,
                "orders_submitted": 0,
            }
        },
    }


def _initial_state(config: dict[str, str], server_ms: int) -> dict[str, Any]:
    state = initial_portfolio_state(
        INITIAL_CAPITAL,
        account_id=config["account_id"],
        strategy_id=config["strategy_id"],
    )
    state.update({
        "signal_family": config["family"],
        "signal_timeframe": config["signal_timeframe"],
        "decision_timeframe": "weekly",
        "sizing_mode": config["sizing_mode"],
        "last_processed_weekly_bar_ms": None,
        "last_weekly_decision_timestamp_ms": None,
        "pending_weekly_signal": None,
    })
    append_daily_equity(state, int(server_ms), INITIAL_CAPITAL)
    return state


def _encode_candidates(
    rows: list[Candidate],
    instruments_by_key: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    return [
        {
            "symbol": row.symbol,
            "contract": str(instruments_by_key.get(row.symbol, {}).get("symbol", row.symbol)),
            "q": str(row.q),
            "b": None if row.b is None else str(row.b),
            "direction": row.direction,
            "cycle_age": row.cycle_age,
            "semi_cycle_direction": row.semi_cycle_direction,
        }
        for row in rows[:MAX_CANDIDATES_PER_SIDE]
    ]


def _decode_candidates(rows: list[dict[str, Any]]) -> list[Candidate]:
    return [
        Candidate(
            symbol=str(row["symbol"]),
            q=float(row["q"]),
            b=None if row.get("b") is None else float(row["b"]),
            direction=str(row["direction"]),
            cycle_age=None if row.get("cycle_age") is None else int(row["cycle_age"]),
            semi_cycle_direction=(
                None if row.get("semi_cycle_direction") is None
                else str(row["semi_cycle_direction"])
            ),
        )
        for row in rows
    ]


def _ranking_for_group(
    group: list[dict[str, str]],
    instruments: list[dict[str, Any]],
    daily_history: dict[int, list[dict[str, Any]]],
    weekly_history: dict[int, list[dict[str, Any]]],
    tickers: dict[int, dict[str, Any]],
    benchmarks_by_quote: dict[str, dict[str, Any]],
    nav: Decimal,
    weekly_bar_ms: int,
) -> MEXCRankings:
    signal_timeframe = group[0]["signal_timeframe"]
    signal_history = (
        daily_history if signal_timeframe == "daily" else weekly_history
    )
    if group[0]["family"] == "usd":
        return rank_mexc_universe(
            instruments,
            signal_history,
            tickers,
            nav,
            execution_histories=daily_history,
        )
    benchmark_ids = {
        quote: int(row["instrument_id"])
        for quote, row in benchmarks_by_quote.items()
    }
    return rank_btc_relative_universe(
        instruments,
        signal_history,
        tickers,
        nav,
        benchmark_instrument_ids_by_quote=benchmark_ids,
        cutoff_ms=weekly_bar_ms,
        execution_histories=daily_history,
    )


def _pending_from_rankings(
    group: list[dict[str, str]],
    rankings: MEXCRankings,
    weekly_bar_ms: int,
    server_ms: int,
) -> dict[str, Any]:
    return {
        "weekly_bar_ms": int(weekly_bar_ms),
        "created_at_ms": int(server_ms),
        "last_attempt_ms": int(server_ms),
        "retry_count": 0,
        "group": group[0]["group"],
        "family": group[0]["family"],
        "signal_timeframe": group[0]["signal_timeframe"],
        "flatten_only": False,
        "long_candidates": _encode_candidates(
            rankings.executable_longs, rankings.instruments_by_key
        ),
        "short_candidates": _encode_candidates(
            rankings.executable_shorts, rankings.instruments_by_key
        ),
        "research_long_top": _encode_candidates(
            rankings.research_longs, rankings.instruments_by_key
        ),
        "research_short_top": _encode_candidates(
            rankings.research_shorts, rankings.instruments_by_key
        ),
    }


def _rankings_from_pending(
    pending: dict[str, Any],
    instrument_by_id: dict[int, dict[str, Any]],
) -> MEXCRankings:
    longs = _decode_candidates(list(pending.get("long_candidates", [])))
    shorts = _decode_candidates(list(pending.get("short_candidates", [])))
    research_longs = _decode_candidates(list(pending.get("research_long_top", [])))
    research_shorts = _decode_candidates(list(pending.get("research_short_top", [])))
    symbols = {
        row.symbol
        for row in longs + shorts + research_longs + research_shorts
    }
    instruments_by_key: dict[str, dict[str, Any]] = {}
    for symbol in symbols:
        try:
            instrument_id = int(symbol.split(":", 1)[1])
        except (IndexError, ValueError):
            continue
        instrument = instrument_by_id.get(instrument_id)
        if instrument is not None:
            instruments_by_key[symbol] = instrument
    return MEXCRankings(
        research_longs=research_longs,
        research_shorts=research_shorts,
        executable_longs=longs,
        executable_shorts=shorts,
        instruments_by_key=instruments_by_key,
        excluded=[],
    )


def _profile_text(profile: dict[str, Any]) -> dict[str, str]:
    result = {
        str(key): str(value)
        for key, value in profile.items()
        if key != "leverage_multiplier"
    }
    result["status"] = "INVERSE_VOLATILITY_WEIGHTS_NO_LEVERAGE_OVERLAY"
    result["leverage_overlay"] = "disabled"
    return result


def _position_notionals(
    state: dict[str, Any],
    tickers: dict[int, dict[str, Any]],
) -> tuple[Decimal, Decimal]:
    long_notional = ZERO
    short_notional = ZERO
    for position in state.get("positions", []):
        iid = int(position["instrument_id"])
        ticker = tickers.get(iid, {})
        mark = _dec(
            ticker.get("mark_price", position.get("last_mark_price", position["entry_price"]))
        )
        if mark <= ZERO:
            mark = _dec(position.get("last_mark_price", position["entry_price"]))
        notional = _dec(position["quantity"]) * mark
        if position["side"] == "long":
            long_notional += notional
        else:
            short_notional += notional
    return long_notional, short_notional


def _try_group_pair(
    client: MEXCPublicClient,
    group: list[dict[str, str]],
    rankings: MEXCRankings,
    daily_history: dict[int, list[dict[str, Any]]],
    tickers: dict[int, dict[str, Any]],
    trial_states: dict[str, dict[str, Any]],
    cutoff_ms: int,
    now_ms: int,
) -> dict[str, Any] | None:
    """Find one pair whose fills and lot sizes work for both sizing alternatives."""
    attempted = 0
    fill_cache: dict[tuple[int, str, str], tuple[Any, dict[str, Any]] | Exception] = {}
    errors: list[str] = []

    def cached_fill(
        instrument: dict[str, Any], order_side: str, quantity: Decimal
    ) -> tuple[Any, dict[str, Any]]:
        key = (int(instrument["instrument_id"]), order_side, str(quantity))
        if key not in fill_cache:
            try:
                fill_cache[key] = CYCLE._fill(client, instrument, order_side, quantity, now_ms)
            except Exception as exc:
                fill_cache[key] = exc
        value = fill_cache[key]
        if isinstance(value, Exception):
            raise value
        return value

    for long_candidate in rankings.executable_longs[:MAX_CANDIDATES_PER_SIDE]:
        for short_candidate in rankings.executable_shorts[:MAX_CANDIDATES_PER_SIDE]:
            if attempted >= MAX_PAIRS_TO_CHECK:
                break
            attempted += 1
            if long_candidate.symbol == short_candidate.symbol:
                continue
            long_instrument = rankings.instruments_by_key.get(long_candidate.symbol)
            short_instrument = rankings.instruments_by_key.get(short_candidate.symbol)
            if long_instrument is None or short_instrument is None:
                continue
            long_id = int(long_instrument["instrument_id"])
            short_id = int(short_instrument["instrument_id"])
            long_ticker = tickers.get(long_id)
            short_ticker = tickers.get(short_id)
            if long_ticker is None or short_ticker is None:
                continue
            long_reference = (
                _dec(long_ticker.get("mark_price"))
                or _dec(long_ticker.get("mid_price"))
            )
            short_reference = (
                _dec(short_ticker.get("mark_price"))
                or _dec(short_ticker.get("mid_price"))
            )
            if min(long_reference, short_reference) <= ZERO:
                continue
            atr_by_id = {
                long_id: CYCLE._atr(daily_history.get(long_id, [])),
                short_id: CYCLE._atr(daily_history.get(short_id, [])),
            }
            if any(value is None for value in atr_by_id.values()):
                continue

            profile = _risk_profile(long_id, short_id, daily_history, cutoff_ms)
            long_weight = _dec(profile.get("long_weight", "0.5"))
            short_weight = _dec(profile.get("short_weight", "0.5"))
            if long_weight <= ZERO or short_weight <= ZERO:
                continue
            weight_total = long_weight + short_weight
            long_weight /= weight_total
            short_weight /= weight_total

            proposed_by_sizing: dict[str, list[dict[str, Any]]] = {}
            fills_by_sizing: dict[str, list[dict[str, Any]]] = {}
            pair_valid = True
            for config in group:
                sizing = config["sizing_mode"]
                nav = portfolio_nav(trial_states[sizing], tickers)
                if nav <= ZERO:
                    pair_valid = False
                    break
                proposed: list[dict[str, Any]] = []
                fills: list[dict[str, Any]] = []
                long_fraction, short_fraction = notional_fractions(
                    sizing, long_weight, short_weight
                )
                legs = (
                    (long_instrument, long_ticker, "long", long_reference,
                     long_fraction, atr_by_id[long_id]),
                    (short_instrument, short_ticker, "short", short_reference,
                     short_fraction, atr_by_id[short_id]),
                )
                for instrument, ticker, side, reference, fraction, atr in legs:
                    maximum_leverage = _dec(instrument.get("max_leverage", BASE_LEVERAGE))
                    if BASE_LEVERAGE > maximum_leverage or atr is None:
                        pair_valid = False
                        break
                    quantity = size_mexc_notional(instrument, nav, reference, fraction)
                    if quantity <= ZERO:
                        pair_valid = False
                        break
                    order_side = "buy" if side == "long" else "sell"
                    try:
                        simulated, book = cached_fill(instrument, order_side, quantity)
                    except Exception as exc:
                        errors.append(
                            f"{instrument['symbol']}: {type(exc).__name__}: {str(exc)[:120]}"
                        )
                        pair_valid = False
                        break
                    if not simulated.complete or simulated.filled_quantity <= ZERO:
                        pair_valid = False
                        break
                    mark = _dec(ticker.get("mark_price")) or reference
                    proposed.append({
                        "instrument": instrument,
                        "ticker": ticker,
                        "side": side,
                        "atr": atr,
                        "fill": simulated,
                        "target_quantity": str(quantity),
                        "current_quantity": "0",
                        "quantity_delta": str(quantity),
                        "final_quantity": str(quantity),
                        "mark_price": str(mark),
                        "mark_notional_usdt": str(quantity * mark),
                        "retained_position": False,
                        "leverage": str(BASE_LEVERAGE),
                    })
                    fills.append({
                        "instrument_id": int(instrument["instrument_id"]),
                        "symbol": str(instrument["symbol"]),
                        "side": side,
                        "action": "OPEN",
                        "quantity_base": str(simulated.filled_quantity),
                        "entry_or_exit_price": str(simulated.average_price),
                        "notional_usdt": str(simulated.notional),
                        "mark_notional_usdt": str(quantity * mark),
                        "fee_usdt": str(simulated.fee),
                        "shortfall_bps": str(simulated.shortfall_bps),
                        "book_timestamp_ms": int(book.get("timestamp_ms", now_ms)),
                        "target_leverage": str(BASE_LEVERAGE),
                    })
                if not pair_valid or len(proposed) != 2:
                    pair_valid = False
                    break
                proposed_by_sizing[sizing] = proposed
                fills_by_sizing[sizing] = fills

            if pair_valid and set(proposed_by_sizing) == {"equal", "inverse"}:
                return {
                    "pair": (long_candidate.symbol, short_candidate.symbol),
                    "symbols": (
                        str(long_instrument["symbol"]),
                        str(short_instrument["symbol"]),
                    ),
                    "profile": profile,
                    "proposed_by_sizing": proposed_by_sizing,
                    "fills_by_sizing": fills_by_sizing,
                    "pairs_checked": attempted,
                    "execution_errors": errors[-20:],
                }
        if attempted >= MAX_PAIRS_TO_CHECK:
            break
    return {
        "pair": None,
        "symbols": None,
        "profile": None,
        "proposed_by_sizing": {},
        "fills_by_sizing": {},
        "pairs_checked": attempted,
        "execution_errors": errors[-20:],
    }


def _flatten_group(
    client: MEXCPublicClient,
    group: list[dict[str, str]],
    states: dict[str, dict[str, Any]],
    instrument_by_id: dict[int, dict[str, Any]],
    tickers: dict[int, dict[str, Any]],
    weekly_bar_ms: int,
    server_ms: int,
) -> dict[str, Any]:
    trials = {
        config["sizing_mode"]: deepcopy(states[config["account_id"]])
        for config in group
    }
    closes: dict[str, list[dict[str, Any]]] = {"equal": [], "inverse": []}
    try:
        for config in group:
            slug = config["sizing_mode"]
            if trials[slug].get("positions"):
                closes[slug] = CYCLE._close_all(
                    client, trials[slug], instrument_by_id, server_ms
                )
        committed_trials: dict[str, dict[str, Any]] = {}
        for config in group:
            slug = config["sizing_mode"]
            state = trials[slug]
            nav = portfolio_nav(state, tickers)
            state["last_processed_weekly_bar_ms"] = int(weekly_bar_ms)
            state["last_weekly_decision_timestamp_ms"] = int(server_ms)
            state["pending_weekly_signal"] = None
            long_notional, short_notional = _position_notionals(state, tickers)
            append_equity_snapshot(state, server_ms, nav, long_notional, short_notional)
            update_daily_equity_from_snapshot(state)
            committed_trials[config["account_id"]] = state
        states.update(committed_trials)
        return {
            "status": "FLAT_NO_EXECUTABLE_PAIR",
            "selected_pair": None,
            "profile": None,
            "close_actions": closes,
            "open_actions": {"equal": [], "inverse": []},
        }
    except Exception as exc:
        for config in group:
            states[config["account_id"]]["pending_weekly_signal"] = {
                "weekly_bar_ms": int(weekly_bar_ms),
                "created_at_ms": int(server_ms),
                "last_attempt_ms": int(server_ms),
                "retry_count": 1,
                "group": group[0]["group"],
                "family": group[0]["family"],
                "signal_timeframe": group[0]["signal_timeframe"],
                "flatten_only": True,
            }
        return {
            "status": f"WEEKLY_FLATTEN_PENDING_RETRY:{type(exc).__name__}:{str(exc)[:160]}",
            "selected_pair": None,
            "profile": None,
            "close_actions": {"equal": [], "inverse": []},
            "open_actions": {"equal": [], "inverse": []},
        }


def _attempt_group_decision(
    client: MEXCPublicClient,
    group: list[dict[str, str]],
    rankings: MEXCRankings,
    states: dict[str, dict[str, Any]],
    daily_history: dict[int, list[dict[str, Any]]],
    tickers: dict[int, dict[str, Any]],
    instrument_by_id: dict[int, dict[str, Any]],
    weekly_bar_ms: int,
    server_ms: int,
    pending: dict[str, Any],
) -> dict[str, Any]:
    if pending.get("flatten_only") or not (
        rankings.executable_longs and rankings.executable_shorts
    ):
        return _flatten_group(
            client, group, states, instrument_by_id, tickers, weekly_bar_ms, server_ms
        )

    trials = {
        config["sizing_mode"]: deepcopy(states[config["account_id"]])
        for config in group
    }
    close_actions: dict[str, list[dict[str, Any]]] = {"equal": [], "inverse": []}
    try:
        for config in group:
            slug = config["sizing_mode"]
            if trials[slug].get("positions"):
                close_actions[slug] = CYCLE._close_all(
                    client, trials[slug], instrument_by_id, server_ms
                )
    except Exception as exc:
        retry = dict(pending)
        retry["retry_count"] = int(retry.get("retry_count", 0)) + 1
        retry["last_attempt_ms"] = int(server_ms)
        retry["last_error"] = f"{type(exc).__name__}: {str(exc)[:160]}"
        for config in group:
            states[config["account_id"]]["pending_weekly_signal"] = retry
        return {
            "status": "WEEKLY_CLOSE_PENDING_RETRY",
            "selected_pair": None,
            "profile": None,
            "close_actions": {"equal": [], "inverse": []},
            "open_actions": {"equal": [], "inverse": []},
        }

    selection = _try_group_pair(
        client,
        group,
        rankings,
        daily_history,
        tickers,
        trials,
        weekly_bar_ms,
        server_ms,
    )
    if selection["pair"] is None:
        retry = dict(pending)
        retry["retry_count"] = int(retry.get("retry_count", 0)) + 1
        retry["last_attempt_ms"] = int(server_ms)
        retry["last_error"] = (
            "; ".join(selection.get("execution_errors", []))[-700:]
            or "No pair passed both sizing methods' lot, leverage and book-fill checks"
        )
        for config in group:
            states[config["account_id"]]["pending_weekly_signal"] = retry
        return {
            "status": "WEEKLY_EXECUTION_PENDING_RETRY",
            "selected_pair": None,
            "profile": None,
            "close_actions": {"equal": [], "inverse": []},
            "open_actions": {"equal": [], "inverse": []},
            "pairs_checked": selection["pairs_checked"],
            "execution_errors": selection.get("execution_errors", []),
        }

    execution_ms = client.server_time_ms()
    open_actions: dict[str, list[dict[str, Any]]] = {"equal": [], "inverse": []}
    fills_by_sizing = selection["fills_by_sizing"]
    committed_trials: dict[str, dict[str, Any]] = {}
    try:
        for config in group:
            slug = config["sizing_mode"]
            trial = trials[slug]
            open_actions[slug] = CYCLE._apply_selected_pair(
                trial, selection["proposed_by_sizing"][slug], execution_ms
            )
            CYCLE._validate_two_sided_portfolio(trial, tickers)
            if len(trial.get("positions", [])) != 2:
                raise WeeklyPaperError("Weekly rebuild did not create exactly two paper legs")
            trial["last_processed_weekly_bar_ms"] = int(weekly_bar_ms)
            trial["last_weekly_decision_timestamp_ms"] = int(execution_ms)
            trial["pending_weekly_signal"] = None
            trial["weekly_signal_family"] = config["family"]
            trial["weekly_signal_timeframe"] = config["signal_timeframe"]
            trial["weekly_selected_pair"] = list(selection["symbols"])
            trial["weekly_sizing_mode"] = slug
            trial["weekly_risk_profile"] = _profile_text(selection["profile"])
            post_nav = portfolio_nav(trial, tickers)
            reset_daily_risk_window(
                trial, int(execution_ms), post_nav,
                reference="weekly_multi_timeframe_full_refresh",
            )
            long_notional, short_notional = _position_notionals(trial, tickers)
            append_equity_snapshot(
                trial, execution_ms, post_nav, long_notional, short_notional
            )
            update_daily_equity_from_snapshot(trial)
            committed_trials[config["account_id"]] = trial
    except Exception as exc:
        retry = dict(pending)
        retry["retry_count"] = int(retry.get("retry_count", 0)) + 1
        retry["last_attempt_ms"] = int(server_ms)
        retry["last_error"] = f"{type(exc).__name__}: {str(exc)[:160]}"
        for config in group:
            states[config["account_id"]]["pending_weekly_signal"] = retry
        return {
            "status": "WEEKLY_REBUILD_PENDING_RETRY",
            "selected_pair": list(selection["symbols"]),
            "profile": _profile_text(selection["profile"]),
            "close_actions": {"equal": [], "inverse": []},
            "open_actions": {"equal": [], "inverse": []},
            "pairs_checked": selection["pairs_checked"],
            "execution_errors": [retry["last_error"]],
        }
    states.update(committed_trials)

    return {
        "status": "PAIR_REBUILT",
        "selected_pair": list(selection["symbols"]),
        "profile": _profile_text(selection["profile"]),
        "close_actions": close_actions,
        "open_actions": open_actions,
        "fills": fills_by_sizing,
        "pairs_checked": selection["pairs_checked"],
        "execution_errors": selection.get("execution_errors", []),
    }


def _group_decision(
    client: MEXCPublicClient,
    group: list[dict[str, str]],
    states: dict[str, dict[str, Any]],
    instruments: list[dict[str, Any]],
    daily_history: dict[int, list[dict[str, Any]]],
    weekly_history: dict[int, list[dict[str, Any]]],
    tickers: dict[int, dict[str, Any]],
    benchmarks_by_quote: dict[str, dict[str, Any]],
    instrument_by_id: dict[int, dict[str, Any]],
    weekly_bar_ms: int,
    server_ms: int,
) -> dict[str, Any] | None:
    group_states = [states[config["account_id"]] for config in group]
    raw_pending = [state.get("pending_weekly_signal") for state in group_states]
    pending_values = [
        value for value in raw_pending if isinstance(value, dict)
    ]
    if pending_values and len(pending_values) != len(group_states):
        raise WeeklyPaperError(
            f"Paired accounts in {group[0]['group']} have inconsistent pending weekly state"
        )
    if pending_values:
        frozen_keys = {
            (
                int(value.get("weekly_bar_ms", 0)),
                str(value.get("group", "")),
                str(value.get("signal_timeframe", "")),
                bool(value.get("flatten_only", False)),
            )
            for value in pending_values
        }
        if len(frozen_keys) != 1:
            raise WeeklyPaperError(
                f"Paired accounts in {group[0]['group']} disagree on their frozen weekly decision"
            )
    pending = pending_values[0] if pending_values else None

    last_values = [
        state.get("last_processed_weekly_bar_ms")
        for state in group_states
    ]
    risk_latched = any(
        state.get("daily_risk", {}).get("stop_triggered")
        or state.get("emergency_liquidation_pending")
        for state in group_states
    )
    if risk_latched:
        if any(state.get("positions") for state in group_states):
            flattened = _flatten_group(
                client, group, states, instrument_by_id, tickers,
                weekly_bar_ms, server_ms,
            )
            if flattened.get("status") == "FLAT_NO_EXECUTABLE_PAIR":
                flattened["status"] = "WEEKLY_DECISION_BLOCKED_BY_RISK_STOP"
            return flattened
        return {
            "status": "WEEKLY_DECISION_BLOCKED_BY_RISK_STOP",
            "selected_pair": None,
            "profile": None,
            "close_actions": {"equal": [], "inverse": []},
            "open_actions": {"equal": [], "inverse": []},
        }

    already_processed = all(
        value is not None and int(value) >= weekly_bar_ms
        for value in last_values
    )
    if already_processed and not (
        pending and int(pending.get("weekly_bar_ms", 0)) == weekly_bar_ms
    ):
        return None

    if not (pending and int(pending.get("weekly_bar_ms", 0)) == weekly_bar_ms):
        nav = max(portfolio_nav(state, tickers) for state in group_states)
        rankings = _ranking_for_group(
            group,
            instruments,
            daily_history,
            weekly_history,
            tickers,
            benchmarks_by_quote,
            nav,
            weekly_bar_ms,
        )
        pending = _pending_from_rankings(group, rankings, weekly_bar_ms, server_ms)
        pending["research_long_count"] = len(rankings.research_longs)
        pending["research_short_count"] = len(rankings.research_shorts)
        pending["executable_long_count"] = len(rankings.executable_longs)
        pending["executable_short_count"] = len(rankings.executable_shorts)
        for config in group:
            states[config["account_id"]]["pending_weekly_signal"] = pending

    if not pending or int(pending.get("weekly_bar_ms", 0)) != weekly_bar_ms:
        return None
    if pending.get("flatten_only"):
        rankings = MEXCRankings([], [], [], [], {}, [])
    else:
        rankings = _rankings_from_pending(pending, instrument_by_id)

    decision = _attempt_group_decision(
        client,
        group,
        rankings,
        states,
        daily_history,
        tickers,
        instrument_by_id,
        weekly_bar_ms,
        server_ms,
        pending,
    )
    for field in (
        "research_long_count", "research_short_count",
        "executable_long_count", "executable_short_count",
    ):
        if field in pending:
            decision[field] = int(pending[field])
    for field in (
        "research_long_top", "research_short_top",
        "long_candidates", "short_candidates",
    ):
        decision[field] = list(pending.get(field, []))
    return decision


def _daily_history_coverage_failures(
    instruments: list[dict[str, Any]],
    manifest_rows: dict[str, Any],
    history: dict[int, list[dict[str, Any]]],
    latest_daily_bar_ms: int,
) -> list[str]:
    """Require checked active instruments and current candles for Q-eligible histories."""
    failures: list[str] = []
    terminal_non_candidates = {"INSUFFICIENT_HISTORY", "NO_TRADES_IN_WINDOW"}
    for instrument in instruments:
        instrument_id = int(instrument["instrument_id"])
        row = manifest_rows.get(str(instrument_id))
        if row is None or not bool(row.get("bootstrap_complete")):
            failures.append(str(instrument["symbol"]))
            continue
        if int(row.get("last_checked_daily_bar_ms") or 0) < latest_daily_bar_ms:
            failures.append(str(instrument["symbol"]))
            continue
        history_status = str(row.get("history_status") or "")
        if history_status in terminal_non_candidates:
            # Explicitly ineligible histories cannot contribute a Q signal.
            continue
        if history_status != "AVAILABLE":
            failures.append(str(instrument["symbol"]))
            continue
        candles = history.get(instrument_id, [])
        latest_stamp = int(candles[-1]["timestamp_ms"]) if candles else 0
        if (
            int(row.get("last_candle_timestamp_ms") or 0) < latest_daily_bar_ms
            or latest_stamp < latest_daily_bar_ms
        ):
            failures.append(str(instrument["symbol"]))
    return failures


def _load_market_context(
    client: MEXCPublicClient,
    store: MarketDataStore,
    server_ms: int,
) -> dict[str, Any]:
    instruments = client.instruments()
    benchmarks = find_btc_benchmarks(instruments)
    benchmark_ids = {
        quote: int(row["instrument_id"]) for quote, row in benchmarks.items()
    }
    benchmark_symbols = {
        quote: str(row["symbol"]) for quote, row in benchmarks.items()
    }
    instrument_by_id = {int(row["instrument_id"]): row for row in instruments}
    for raw_id, row in store.manifest.get("instruments", {}).items():
        instrument_by_id.setdefault(int(raw_id), row)

    ticker_rows = client.tickers()
    ticker_by_id, missing_tickers = CYCLE._ticker_maps(instruments, ticker_rows)
    latest_daily_bar_ms = BTC._last_completed_daily_bar(server_ms)
    weekly_bar_ms = latest_completed_week_bar_ms(server_ms)
    history = store.load_all_candles(
        start_timestamp_ms=max(0, server_ms - 365 * DAY_MS)
    )
    daily_history = history_through(history, weekly_bar_ms)

    manifest_rows = store.manifest.get("instruments", {})
    coverage_failures = _daily_history_coverage_failures(
        instruments,
        manifest_rows,
        history,
        latest_daily_bar_ms,
    )

    market_data_ready = (
        int(store.manifest.get("last_research_daily_bar_ms") or 0) >= latest_daily_bar_ms
        and not missing_tickers
        and not coverage_failures
    )
    weekly_history, weekly_diagnostics = aggregate_daily_to_weekly(
        history, cutoff_ms=weekly_bar_ms
    )
    rankable_instruments = [
        row
        for row in instruments
        if manifest_rows.get(str(row["instrument_id"]), {}).get("history_status")
        != "NO_TRADES_IN_WINDOW"
    ]
    return {
        # Keep the full active universe in instrument_by_id for marking existing
        # holdings; only current-trading candidates enter cross-sectional ranking.
        "instruments": rankable_instruments,
        "instrument_by_id": instrument_by_id,
        "benchmarks_by_quote": benchmarks,
        "benchmark_ids": benchmark_ids,
        "benchmark_symbols": benchmark_symbols,
        "tickers": ticker_by_id,
        "missing_tickers": missing_tickers,
        "history": history,
        "daily_history": daily_history,
        "weekly_history": weekly_history,
        "weekly_diagnostics": weekly_diagnostics,
        "latest_daily_bar_ms": latest_daily_bar_ms,
        "weekly_bar_ms": weekly_bar_ms,
        "market_data_ready": market_data_ready,
        "coverage_failures": coverage_failures,
    }


def _write_outputs(
    states: dict[str, dict[str, Any]],
    events: list[dict[str, Any]],
    server_ms: int,
    context: dict[str, Any],
    group_reports: dict[str, dict[str, Any]],
    monitor_reports: dict[str, dict[str, Any]],
    cycle_status: str,
) -> None:
    root = Path(os.environ.get("WEEKLY_PAPER_STATUS_DIR", str(Path.cwd().parent)))
    root.mkdir(parents=True, exist_ok=True)
    daily_stamp = int(context["latest_daily_bar_ms"])
    weekly_stamp = int(context["weekly_bar_ms"])
    lines = [
        "# Weekly-Decision Trend-Quality Paper Simulations",
        "",
        f"- Updated (UTC): {datetime.fromtimestamp(server_ms / 1000, tz=UTC).isoformat()}",
        f"- Latest completed daily bar: "
        f"{datetime.fromtimestamp(daily_stamp / 1000, tz=UTC).isoformat()}",
        f"- Weekly decision cutoff (Sunday daily-bar timestamp): "
        f"{datetime.fromtimestamp(weekly_stamp / 1000, tz=UTC).isoformat()}",
        f"- Market-data coverage gate: {context['market_data_ready']}",
        f"- Cycle status: {cycle_status}",
        "- Initial capital: 100 USDT per independent paper account",
        "- Paper-only: no exchange orders, private endpoints, API credentials or wallet access",
        "",
        "## Experiment matrix",
        "",
        "| Relative family | Q timeframe | Decision timeframe | Sizing | "
        "Account | NAV (USDT) | Last weekly decision | Status |",
        "|---|---|---|---|---|---:|---|---|",
    ]
    latest_details: dict[str, dict[str, Any]] = {}
    for event in events:
        account_id = str(event.get("account_id", ""))
        if account_id not in ACCOUNT_BY_ID:
            continue
        payload = event.get("payload", {})
        details = payload.get("details", {}) if isinstance(payload, dict) else {}
        if isinstance(details, dict):
            latest_details[account_id] = details

    for config in ACCOUNTS:
        account_id = config["account_id"]
        state = states.get(account_id)
        details = latest_details.get(account_id, {})
        if state is None:
            lines.append(
                f"| {config['family_label']} | {config['signal_timeframe']} | weekly | "
                f"{config['sizing_mode']} | {account_id} | — | — | awaiting recovery probe |"
            )
            continue
        account = account_report(state, context["tickers"])
        last_week = state.get("last_processed_weekly_bar_ms")
        last_week_text = (
            "—" if last_week is None else
            datetime.fromtimestamp(int(last_week) / 1000, tz=UTC).strftime("%Y-%m-%d")
        )
        lines.append(
            f"| {config['family_label']} | {config['signal_timeframe']} | weekly | "
            f"{config['sizing_mode']} | {account_id} | {account['nav']} | "
            f"{last_week_text} | {details.get('status', cycle_status)} |"
        )

    for group_name, report in group_reports.items():
        lines.extend([
            "",
            f"## {group_name.replace('_', ' ').title()}",
            "",
            f"- Decision status: {report.get('status', 'MONITORING_ONLY')}",
            f"- Selected pair: {report.get('selected_pair') or 'None'}",
            f"- Candidate pairs checked: {report.get('pairs_checked', 0)}",
            f"- Research candidates: {report.get('research_long_count', 0)} long / "
            f"{report.get('research_short_count', 0)} short",
            f"- Executable candidates: {report.get('executable_long_count', 0)} long / "
            f"{report.get('executable_short_count', 0)} short",
        ])
        for heading, key in (
            ("Research longs", "research_long_top"),
            ("Research shorts", "research_short_top"),
            ("Executable longs", "long_candidates"),
            ("Executable shorts", "short_candidates"),
        ):
            candidates = report.get(key, [])
            if candidates:
                lines.extend([
                    "",
                    f"### {heading}",
                    "",
                    "| Contract | Q | B | Direction |",
                    "|---|---:|---:|---|",
                ])
                for candidate in candidates[:10]:
                    lines.append(
                        f"| {candidate.get('contract', candidate.get('symbol', '—'))} | "
                        f"{candidate.get('q', '—')} | "
                        f"{candidate.get('b', '—')} | {candidate.get('direction', '—')} |"
                    )
        profile = report.get("profile")
        if isinstance(profile, dict):
            lines.extend([
                f"- Inverse-volatility weights (long / short): "
                f"{profile.get('long_weight', '—')} / {profile.get('short_weight', '—')}",
                "- Volatility estimator: trailing 30 completed daily return observations",
                "- Leverage overlay: disabled",
                "- Equal/inverse books use the same selected pair",
            ])

    for config in ACCOUNTS:
        account_id = config["account_id"]
        state = states.get(account_id)
        lines.extend(["", f"## {config['label']}", ""])
        if state is None:
            lines.append("Awaiting verified state-branch recovery-probe checkout.")
            continue
        account = account_report(state, context["tickers"])
        lines.extend([
            f"- Account: {account_id}",
            f"- Strategy: {config['strategy_id']}",
            f"- NAV: {account['nav']} USDT",
            f"- ROI: {account['roi_pct']}%",
            f"- Realized gross P&L: {account['realized_gross_pnl']} USDT",
            f"- Unrealized P&L: {account['unrealized_pnl']} USDT",
            f"- Fees paid: {account['fees_paid']} USDT",
            f"- Confirmed funding: {account['confirmed_funding']} USDT",
            f"- Lifetime maximum drawdown: "
            f"{account.get('lifetime_max_drawdown_pct') or 'Unavailable'}%",
            f"- Gross exposure / NAV: {account['gross_exposure']}x",
            f"- Net exposure / NAV: {account['net_exposure']}x",
            f"- Open positions: {len(state.get('positions', []))}",
            f"- Closed trades: {account['closed_trade_count']}",
            f"- Last monitoring status: "
            f"{monitor_reports.get(account_id, {}).get('risk_status', '—')}",
        ])
        if state.get("positions"):
            lines.extend([
                "",
                "| Side | Contract | Quantity | Entry | Mark | Leverage |",
                "|---|---|---:|---:|---:|---:|",
            ])
            for position in state["positions"]:
                lines.append(
                    f"| {position['side']} | {position['symbol']} | {position['quantity']} | "
                    f"{position['entry_price']} | {position.get('last_mark_price', '—')} | "
                    f"{position.get('leverage', '2')}x |"
                )
        lines.extend(["", "### Daily NAV from five-minute snapshots", ""])
        daily_rows = state.get("daily_equity", [])
        if daily_rows:
            lines.extend([
                "| UTC observation | NAV (USDT) |",
                "|---|---:|",
            ])
            lines.extend(
                f"| {datetime.fromtimestamp(row['timestamp_ms'] / 1000, tz=UTC).isoformat()} "
                f"| {row['nav']} |"
                for row in daily_rows[-45:]
            )
        else:
            lines.append("No snapshots recorded yet.")
        svg_name = _curve_filename(config)
        lines.extend(["", f"![{config['label']} equity curve]({svg_name})", ""])
        points = list(daily_rows)
        svg = _equity_svg(
            points,
            INITIAL_CAPITAL,
            config["label"],
            "Daily NAV observations derived from five-minute paper snapshots.",
            "#2563eb" if config["sizing_mode"] == "equal" else "#7253a6",
        )
        (root / svg_name).write_text(svg, encoding="utf-8")

    lines.extend([
        "",
        "## Weekly signal semantics",
        "",
        "- Daily-Q accounts use daily observations through the completed Sunday cutoff "
        "and make decisions weekly.",
        "- Weekly-Q accounts use only complete Monday-Sunday UTC bars derived from "
        "stored daily OHLCV.",
        "- The weekly signal history is never mixed with the daily turnover, ATR "
        "or volatility histories.",
        "- Weekly decisions are idempotent by the Sunday bar timestamp.",
        "- A delayed invocation reuses the same completed-week cutoff; it never "
        "includes later daily observations.",
        "- Five-minute invocations monitor positions, funding, emergency drawdown "
        "and daily equity; they do not create new signals.",
        "- The 30-observation inverse-volatility estimator remains daily for both "
        "signal timeframes.",
        "",
        "No exchange orders were submitted. All entries, exits, fees and slippage are simulated.",
        "",
    ])
    (root / "WEEKLY_PAPER_STATUS.md").write_text("\n".join(lines), encoding="utf-8")

    relevant = [
        event for event in events
        if str(event.get("account_id", "")) in ACCOUNT_BY_ID
        and str(event.get("event_type", "")) in {
            "weekly_paper_decision",
            "weekly_paper_flat",
            "weekly_paper_pending_retry",
            "weekly_paper_risk_update",
        }
    ]
    journal = [
        "# Weekly-Decision Paper Trade Journal",
        "",
        "Independent event-chain records for the eight weekly-decision paper accounts.",
        "",
    ]
    if not relevant:
        journal.append("No weekly simulation financial decisions have been recorded.")
    for event in relevant[-300:]:
        config = ACCOUNT_BY_ID[str(event["account_id"])]
        details = event.get("payload", {}).get("details", {})
        if not isinstance(details, dict):
            details = {}
        stamp = datetime.fromtimestamp(
            int(event["occurred_at_ms"]) / 1000, tz=UTC
        ).isoformat()
        journal.extend([
            f"## {stamp} — {config['label']}",
            "",
            f"- Event: {event['event_type']}",
            f"- Status: {details.get('status', '—')}",
            f"- Signal timeframe: {config['signal_timeframe']}",
            f"- Decision week: {details.get('weekly_bar_ms', '—')}",
        ])
        pair = details.get("selected_pair")
        if pair:
            journal.append(f"- Selected pair: {pair}")
        fills = details.get("fills", [])
        if isinstance(fills, list) and fills:
            journal.extend([
                "",
                "| Action | Side | Contract | Quantity | Price | Fee (USDT) |",
                "|---|---|---|---:|---:|---:|",
            ])
            for row in fills:
                if isinstance(row, dict):
                    journal.append(
                        f"| {row.get('action', 'OPEN')} | {row.get('side', '—')} | "
                        f"{row.get('symbol', '—')} | {row.get('quantity_base', '—')} | "
                        f"{row.get('entry_or_exit_price', '—')} | {row.get('fee_usdt', '—')} |"
                    )
        journal.append("")
    (root / "WEEKLY_PAPER_TRADE_JOURNAL.md").write_text(
        "\n".join(journal), encoding="utf-8"
    )


def _curve_filename(config: dict[str, str]) -> str:
    return (
        f"weekly_{config['family']}_{config['signal_timeframe']}_q_"
        f"{config['sizing_mode']}_equity_curve.svg"
    )


def _run() -> int:
    market_data_dir = Path(os.environ.get("MARKET_DATA_DIR", "../market-data"))
    state_dir = Path(os.environ.get("PAPER_STATE_DIR", "../state"))
    writer_enabled = (
        os.environ.get("PAPER_STATE_WRITE_ENABLED", "").strip().lower() == "true"
    )
    store = MarketDataStore(market_data_dir, provider="mexc")
    client = MEXCPublicClient()
    server_ms = client.server_time_ms()
    context = _load_market_context(client, store, server_ms)
    states, probes, previous_hash, events = _load_state_chain(state_dir)
    for account_id, state in states.items():
        expected = ACCOUNT_BY_ID[account_id]
        if str(state.get("strategy_id")) != expected["strategy_id"]:
            raise WeeklyPaperError(
                f"Restored strategy ID mismatch for independent account {account_id}"
            )
        if (
            str(state.get("signal_family")) != expected["family"]
            or str(state.get("signal_timeframe")) != expected["signal_timeframe"]
            or str(state.get("decision_timeframe")) != "weekly"
            or str(state.get("sizing_mode")) != expected["sizing_mode"]
        ):
            raise WeeklyPaperError(
                f"Restored strategy configuration mismatch for {account_id}"
            )

    missing_accounts = [
        config for config in ACCOUNTS if config["account_id"] not in states
    ]
    if writer_enabled and missing_accounts:
        unprobed = [
            config for config in missing_accounts
            if not probes[config["account_id"]]
        ]
        if unprobed:
            run_id = os.environ.get("GITHUB_RUN_ID", "local")
            attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
            batch_id = f"weekly-probe-{run_id}-{attempt}-{server_ms}"
            probe_rows = [
                _probe_event(config, server_ms, batch_id) for config in unprobed
            ]
            previous_hash = _publish_events(probe_rows, server_ms, previous_hash)
            return _write_probe_report(context, server_ms, unprobed)
        for config in missing_accounts:
            if not probes[config["account_id"]]:
                raise WeeklyPaperError(
                    "All eight recovery probes must be verified before initialization"
                )
            state = _initial_state(config, server_ms)
            states[config["account_id"]] = state

    monitor_reports: dict[str, dict[str, Any]] = {}
    ticker_by_id = context["tickers"]
    history = context["history"]
    instrument_by_id = context["instrument_by_id"]
    positions = [
        position
        for state in states.values()
        for position in state.get("positions", [])
    ]
    missing_ids = {
        int(position["instrument_id"])
        for position in positions
        if int(position["instrument_id"]) not in ticker_by_id
    }
    if missing_ids:
        refreshed, _, _ = CYCLE._current_position_tickers(
            client, positions, server_ms
        )
        ticker_by_id.update(refreshed)

    for config in ACCOUNTS:
        account_id = config["account_id"]
        if account_id not in states:
            continue
        if not writer_enabled:
            monitor_reports[account_id] = {"risk_status": "BLOCKED_STATE_WRITE_GATE"}
            continue
        state = states[account_id]
        position_rows = list(state.get("positions", []))
        state_missing = [
            str(row["symbol"]) for row in position_rows
            if int(row["instrument_id"]) not in ticker_by_id
        ]
        position_tickers = {
            int(row["instrument_id"]): ticker_by_id[int(row["instrument_id"])]
            for row in position_rows
            if int(row["instrument_id"]) in ticker_by_id
        }
        monitoring = BTC._monitor_account(
            client,
            store,
            state,
            instrument_by_id,
            position_tickers,
            state_missing,
            history,
            int(context["latest_daily_bar_ms"]),
            server_ms,
        )
        monitor_reports[account_id] = monitoring
        update_daily_equity_from_snapshot(state)

    group_reports: dict[str, dict[str, Any]] = {}
    if writer_enabled and context["market_data_ready"]:
        for group_name, group in GROUPS.items():
            decision = _group_decision(
                client,
                group,
                states,
                context["instruments"],
                context["daily_history"],
                context["weekly_history"],
                ticker_by_id,
                context["benchmarks_by_quote"],
                instrument_by_id,
                int(context["weekly_bar_ms"]),
                server_ms,
            )
            if decision is not None:
                group_reports[group_name] = decision
    elif not context["market_data_ready"]:
        for group_name in GROUPS:
            group_reports[group_name] = {
                "status": "BLOCKED_INCOMPLETE_DAILY_MARKET_DATA",
                "selected_pair": None,
                "profile": None,
                "close_actions": {"equal": [], "inverse": []},
                "open_actions": {"equal": [], "inverse": []},
            }

    cycle_status = (
        "WEEKLY_DECISION_OR_RETRY"
        if group_reports else
        "FIVE_MINUTE_WEEKLY_PORTFOLIO_SNAPSHOT"
    )
    if not writer_enabled:
        cycle_status = "BLOCKED_STATE_WRITE_GATE"
    elif not context["market_data_ready"]:
        cycle_status = "BLOCKED_INCOMPLETE_DAILY_MARKET_DATA"

    if writer_enabled and states:
        account_events: list[dict[str, Any]] = []
        run_id = os.environ.get("GITHUB_RUN_ID", "local")
        attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
        batch_id = f"weekly-cycle-{run_id}-{attempt}-{server_ms}"
        for config in ACCOUNTS:
            account_id = config["account_id"]
            if account_id not in states:
                continue
            state = states[account_id]
            group_report = group_reports.get(config["group"], {})
            monitoring = monitor_reports.get(account_id, {})
            group_status = str(group_report.get(
                "status", monitoring.get("risk_status", cycle_status)
            ))
            event_type = (
                "weekly_paper_decision"
                if group_status in {"PAIR_REBUILT", "FLAT_NO_EXECUTABLE_PAIR",
                                    "WEEKLY_DECISION_BLOCKED_BY_RISK_STOP"}
                else (
                    "weekly_paper_pending_retry"
                    if "PENDING" in group_status
                    else "weekly_paper_snapshot"
                )
            )
            fills = list(
                group_report.get("fills", {}).get(config["sizing_mode"], [])
            )
            fills.extend(
                group_report.get("close_actions", {}).get(config["sizing_mode"], [])
            )
            details = {
                "provider": "mexc",
                "status": group_status,
                "signal_family": config["family"],
                "signal_timeframe": config["signal_timeframe"],
                "decision_timeframe": "weekly",
                "latest_completed_daily_bar_ms": int(context["latest_daily_bar_ms"]),
                "weekly_bar_ms": int(context["weekly_bar_ms"]),
                "weekly_candle_closed_at_ms": int(context["weekly_bar_ms"]) + DAY_MS,
                "workflow_run_started_at": os.environ.get("WEEKLY_WORKFLOW_RUN_STARTED_AT"),
                "decision_trigger": (
                    "first_eligible_five_minute_cycle_after_week_close_or_frozen_retry"
                ),
                "last_processed_weekly_bar_ms": state.get("last_processed_weekly_bar_ms"),
                "market_data_ready": bool(context["market_data_ready"]),
                "selected_pair": group_report.get("selected_pair"),
                "risk_profile": group_report.get("profile"),
                "research_long_top": group_report.get("research_long_top", []),
                "research_short_top": group_report.get("research_short_top", []),
                "executable_long_top": group_report.get("long_candidates", []),
                "executable_short_top": group_report.get("short_candidates", []),
                "sizing_mode": config["sizing_mode"],
                "monitoring": monitoring,
                "fills": fills,
                "open_actions": group_report.get("open_actions", {}).get(
                    config["sizing_mode"], []
                ),
                "close_actions": group_report.get("close_actions", {}).get(
                    config["sizing_mode"], []
                ),
                "pairs_checked": int(group_report.get("pairs_checked", 0)),
                "weekly_aggregation_diagnostics": context["weekly_diagnostics"],
                "weekly_candidate_counts": {
                    "research_long": int(group_report.get("research_long_count", 0)),
                    "research_short": int(group_report.get("research_short_count", 0)),
                    "executable_long": int(group_report.get("executable_long_count", 0)),
                    "executable_short": int(group_report.get("executable_short_count", 0)),
                },
                "paper_only": True,
                "orders_submitted": 0,
            }
            account_events.append({
                "event_id": f"{batch_id}-{account_id}",
                "idempotency_key": f"{batch_id}-{account_id}",
                "account_id": account_id,
                "strategy_id": config["strategy_id"],
                "occurred_at_ms": int(server_ms),
                "event_type": event_type,
                "payload": {
                    "details": details,
                    "portfolio_state": state,
                },
            })
        previous_hash = _publish_events(account_events, server_ms, previous_hash)
        events.extend(account_events)

    store.save_manifest(server_ms)
    store.prune_snapshots(server_ms)
    _write_outputs(
        states,
        events,
        server_ms,
        context,
        group_reports,
        monitor_reports,
        cycle_status,
    )
    report_dir = market_data_dir / "data" / "reports" / "mexc"
    report_dir.mkdir(parents=True, exist_ok=True)
    report = {
        "status": cycle_status,
        "run_utc": datetime.fromtimestamp(server_ms / 1000, tz=UTC).isoformat(),
        "provider": "mexc",
        "account_count": len(states),
        "expected_account_count": len(ACCOUNTS),
        "market_data_ready": context["market_data_ready"],
        "missing_tickers": context["missing_tickers"][:50],
        "coverage_failure_sample": context["coverage_failures"][:50],
        "latest_completed_daily_bar_ms": context["latest_daily_bar_ms"],
        "weekly_decision_bar_ms": context["weekly_bar_ms"],
        "weekly_candle_closed_at_ms": int(context["weekly_bar_ms"]) + DAY_MS,
        "workflow_run_started_at": os.environ.get("WEEKLY_WORKFLOW_RUN_STARTED_AT"),
        "weekly_aggregation_diagnostics": context["weekly_diagnostics"],
        "group_reports": group_reports,
        "monitor_reports": monitor_reports,
        "orders_submitted": 0,
        "credentials_used": False,
        "private_endpoints_used": False,
        "wallet_used": False,
    }
    (report_dir / "weekly_portfolio_cycle.json").write_text(
        json.dumps(report, indent=2, sort_keys=True, default=str) + "\n",
        encoding="utf-8",
    )
    (report_dir / "weekly_portfolio_cycle.md").write_text(
        "# Weekly Multi-Timeframe Paper Cycle\n\n"
        f"- Run (UTC): {report['run_utc']}\n"
        f"- Status: {cycle_status}\n"
        f"- Initialized accounts: {len(states)} / {len(ACCOUNTS)}\n"
        f"- Market-data gate: {context['market_data_ready']}\n"
        f"- Weekly decision cutoff: {context['weekly_bar_ms']}\n"
        "- Five-minute portfolio snapshots; weekly decision cadence.\n"
        "- No exchange orders were submitted.\n",
        encoding="utf-8",
    )
    print(json.dumps(report, indent=2, sort_keys=True, default=str))
    return 0 if cycle_status != "BLOCKED_INCOMPLETE_DAILY_MARKET_DATA" else 1


def _write_probe_report(
    context: dict[str, Any],
    server_ms: int,
    unprobed: list[dict[str, str]],
) -> int:
    root = Path(os.environ.get("WEEKLY_PAPER_STATUS_DIR", str(Path.cwd().parent)))
    root.mkdir(parents=True, exist_ok=True)
    content = [
        "# Weekly-Decision Trend-Quality Paper Simulations",
        "",
        f"- Updated (UTC): {datetime.fromtimestamp(server_ms / 1000, tz=UTC).isoformat()}",
        "- Status: recovery probes published; awaiting a fresh state-branch checkout",
        f"- Recovery probes published: {len(unprobed)}",
        "- Financial accounts initialized: 0",
        "- Exchange orders submitted: 0",
        "- Existing daily portfolios modified: no",
        "",
    ]
    (root / "WEEKLY_PAPER_STATUS.md").write_text("\n".join(content), encoding="utf-8")
    (root / "WEEKLY_PAPER_TRADE_JOURNAL.md").write_text(
        (
            "# Weekly-Decision Paper Trade Journal\n\n"
            "No financial events: recovery-probe phase only.\n"
        ),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(_run())
    except Exception as exc:
        print(json.dumps({
            "status": "FAILED",
            "error": f"{type(exc).__name__}: {str(exc)[:1000]}",
            "provider": "mexc",
            "orders_submitted": 0,
            "credentials_used": False,
            "private_endpoints_used": False,
            "wallet_used": False,
        }, indent=2))
        raise SystemExit(1) from exc
