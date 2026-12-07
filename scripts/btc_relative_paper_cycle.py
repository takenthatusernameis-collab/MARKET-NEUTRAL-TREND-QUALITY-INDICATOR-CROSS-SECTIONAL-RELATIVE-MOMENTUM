#!/usr/bin/env python3
"""Forward-paper simulations ranking all MEXC perpetuals against quote-matched BTC.

Both books use the same BTC-relative Q signal and the same selected pair.
Only sizing differs: equal notional versus inverse-volatility weights. Both
accounts retain the same 2x-per-leg leverage ceiling; no volatility-matching
leverage overlay is applied to the inverse-volatility counterfactual.
No live orders, private exchange endpoints, credentials or wallet access are used.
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
from trend_quality.mexc_portfolio import (
    account_report,
    append_daily_equity,
    append_equity_snapshot,
    initial_portfolio_state,
    portfolio_nav,
    reset_daily_risk_window,
)
from trend_quality.paper_status import _equity_svg, _risk_profile


def _json_text(payload: Any) -> str:
    """Serialize paper diagnostics and reports containing Decimal values."""
    return json.dumps(payload, indent=2, sort_keys=True, default=str)


DAY_MS = 86_400_000
INITIAL_CAPITAL = Decimal("100")
BASE_LEVERAGE = Decimal("2")
RISK_MATCH_LOOKBACK = 30
MAX_PAIRS_TO_CHECK = 100
ACCOUNTS = (
    {
        "account_id": "mexc-btc-relative-equal-exposure-100usdt-v1",
        "strategy_id": "btc-relative-q-equal-exposure-v1",
        "slug": "equal",
        "label": "BTC-relative Q — Equal Exposure",
    },
    {
        "account_id": "mexc-btc-relative-inverse-volatility-100usdt-v2",
        "strategy_id": "btc-relative-q-inverse-volatility-unlevered-v2",
        "slug": "inverse",
        "label": "BTC-relative Q — Inverse Volatility, Unlevered",
    },
)
ACCOUNT_IDS = {row["account_id"] for row in ACCOUNTS}


class RelativePaperError(RuntimeError):
    """Raised when a safe BTC-relative paper decision cannot be completed."""


def _load_cycle_helpers():
    path = Path(__file__).with_name("mexc_paper_cycle.py")
    spec = importlib.util.spec_from_file_location("btc_relative_primary_cycle_helpers", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load the established MEXC paper-cycle helpers")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


CYCLE = _load_cycle_helpers()


def _last_completed_daily_bar(server_ms: int) -> int:
    return (int(server_ms) // DAY_MS) * DAY_MS - DAY_MS


def _load_shared_event_chain(
    state_dir: Path,
) -> tuple[dict[str, dict[str, Any]], dict[str, bool], str | None, list[dict[str, Any]]]:
    """Verify the complete shared state-branch chain and restore both BTC books."""
    batches: list[dict[str, Any]] = []
    for path in sorted((state_dir / "events").glob("**/*.json")):
        try:
            batch = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise RelativePaperError(f"Invalid event file {path}: {exc}") from exc
        if not verify_event_batch(batch):
            raise RelativePaperError(f"Invalid immutable paper event batch: {path}")
        batches.append(batch)

    ordered = order_event_batches(batches)
    previous_hash: str | None = None
    states: dict[str, dict[str, Any]] = {}
    probes = {account_id: False for account_id in ACCOUNT_IDS}
    events: list[dict[str, Any]] = []
    for batch in ordered:
        if batch.get("previous_batch_hash") != previous_hash:
            raise RelativePaperError("Shared paper-event chain is broken or out of order")
        previous_hash = str(batch["batch_hash"])
        for event in batch["events"]:
            events.append(event)
            account_id = str(event.get("account_id", ""))
            if account_id not in ACCOUNT_IDS:
                continue
            payload = event.get("payload", {})
            details = payload.get("details", {}) if isinstance(payload, dict) else {}
            if (
                event.get("event_type") == "paper_state_recovery_probe"
                and isinstance(details, dict)
                and details.get("protocol") == "PUBLISH_READBACK_THEN_FRESH_CHECKOUT"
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


def _publish_account_event(
    account: dict[str, str],
    event_type: str,
    details: dict[str, Any],
    timestamp_ms: int,
    previous_hash: str | None,
    *,
    state: dict[str, Any] | None = None,
    probe: bool = False,
) -> tuple[str, dict[str, Any]]:
    token = os.environ.get("GITHUB_TOKEN", "")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    if not token or not repository:
        raise RelativePaperError("Missing GitHub state-publisher configuration")

    slug = account["slug"]
    account_id = account["account_id"]
    key = f"btc-relative-{slug}-{event_type}-{int(timestamp_ms)}"
    payload: dict[str, Any] = {"details": details}
    if state is not None:
        payload["portfolio_state"] = state
    event = {
        "event_id": f"{key}-{account_id}",
        "idempotency_key": f"{key}-{account_id}",
        "account_id": account_id,
        "strategy_id": account["strategy_id"],
        "occurred_at_ms": int(timestamp_ms),
        "event_type": event_type,
        "payload": payload,
    }
    batch = build_event_batch(
        run_id=key,
        created_at_ms=int(timestamp_ms),
        events=[event],
        previous_batch_hash=previous_hash,
    )
    publisher = GitHubStatePublisher(
        repository,
        token,
        branch="state",
        worktree_path=os.environ.get("PAPER_STATE_DIR"),
    )
    result = publisher.publish_batch(batch)
    if not result.batch_hash:
        raise RelativePaperError("GitHub publisher returned no event-batch hash")
    if probe and not result.created:
        # Duplicate probe is valid only after the publisher's remote read-back.
        pass
    return str(result.batch_hash), batch["events"][0]


def _position_notionals(
    state: dict[str, Any],
    tickers: dict[int, dict[str, Any]],
) -> tuple[Decimal, Decimal]:
    long_notional = Decimal("0")
    short_notional = Decimal("0")
    for position in state.get("positions", []):
        iid = int(position["instrument_id"])
        ticker = tickers.get(iid, {})
        mark = CYCLE.dec(
            ticker.get("mark_price", position.get("last_mark_price", position["entry_price"]))
        )
        if mark <= 0:
            mark = CYCLE.dec(position.get("last_mark_price", position["entry_price"]))
        notional = CYCLE.dec(position["quantity"]) * mark
        if position["side"] == "long":
            long_notional += notional
        else:
            short_notional += notional
    return long_notional, short_notional


def _risk_match_is_achievable(profile: dict[str, Any]) -> bool:
    observations = int(profile.get("observations", 0))
    if observations < RISK_MATCH_LOOKBACK:
        # Existing alternative-path fallback: equal weights, 1x overlay.
        return True
    equal_vol = CYCLE.dec(profile.get("equal_exposure_volatility", "0"))
    alternative_vol = CYCLE.dec(profile.get("alternative_base_volatility", "0"))
    if equal_vol <= 0 or alternative_vol <= 0:
        return False
    # Allocation-only alternative: keep gross exposure and leverage identical
    # to the equal book, regardless of the volatility ratio.
    return alternative_vol <= equal_vol


def _try_common_pair(
    client: MEXCPublicClient,
    rankings: Any,
    history: dict[int, list[dict[str, Any]]],
    tickers: dict[int, dict[str, Any]],
    nav_by_slug: dict[str, Decimal],
    now_ms: int,
    cutoff_ms: int,
) -> dict[str, Any]:
    """Find one pair executable for both books, ensuring a like-for-like comparison."""
    attempted = 0
    fill_cache: dict[tuple[int, str, str], tuple[Any, dict[str, Any]] | Exception] = {}
    skipped_risk_pairs = 0
    skipped_leverage_pairs = 0

    def fill_for(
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

    for long_candidate in rankings.executable_longs[:10]:
        for short_candidate in rankings.executable_shorts[:10]:
            if attempted >= MAX_PAIRS_TO_CHECK:
                break
            attempted += 1
            if long_candidate.symbol == short_candidate.symbol:
                continue
            long_instrument = rankings.instruments_by_key[long_candidate.symbol]
            short_instrument = rankings.instruments_by_key[short_candidate.symbol]
            long_id = int(long_instrument["instrument_id"])
            short_id = int(short_instrument["instrument_id"])
            long_ticker = tickers.get(long_id)
            short_ticker = tickers.get(short_id)
            if long_ticker is None or short_ticker is None:
                continue

            profile = _risk_profile(long_id, short_id, history, cutoff_ms)
            if not _risk_match_is_achievable(profile):
                skipped_risk_pairs += 1
                continue
            long_weight = CYCLE.dec(profile.get("long_weight", "0.5"))
            short_weight = CYCLE.dec(profile.get("short_weight", "0.5"))
            # Keep the counterfactual at the same 2x per-leg leverage cap
            # as the equal-exposure account. Inverse-volatility weights change
            # allocation only; a volatility-matching multiplier must never
            # amplify gross notional or turn a shadow chart into triple-digit
            # modeled leverage.
            inverse_leverage = BASE_LEVERAGE
            if min(long_weight, short_weight) <= 0:
                skipped_risk_pairs += 1
                continue

            atr_by_id = {
                long_id: CYCLE._atr(history.get(long_id, [])),
                short_id: CYCLE._atr(history.get(short_id, [])),
            }
            if any(value is None for value in atr_by_id.values()):
                continue

            specs = {
                "equal": {
                    "leverage": BASE_LEVERAGE,
                    "long_fraction": Decimal("1"),
                    "short_fraction": Decimal("1"),
                },
                "inverse": {
                    "leverage": inverse_leverage,
                    "long_fraction": Decimal("2") * long_weight,
                    "short_fraction": Decimal("2") * short_weight,
                },
            }
            proposed_by_slug: dict[str, list[dict[str, Any]]] = {}
            fills_by_slug: dict[str, list[dict[str, Any]]] = {}
            pair_valid = True

            for config in ACCOUNTS:
                slug = config["slug"]
                spec = specs[slug]
                proposed: list[dict[str, Any]] = []
                fill_rows: list[dict[str, Any]] = []
                for instrument, ticker, side, fraction in (
                    (long_instrument, long_ticker, "long", spec["long_fraction"]),
                    (short_instrument, short_ticker, "short", spec["short_fraction"]),
                ):
                    max_leverage = CYCLE.dec(
                        instrument.get("max_leverage", spec["leverage"])
                    )
                    if spec["leverage"] > max_leverage:
                        skipped_leverage_pairs += 1
                        pair_valid = False
                        break
                    reference = (
                        CYCLE.dec(ticker.get("mark_price"))
                        or CYCLE.dec(ticker.get("mid_price"))
                    )
                    if reference <= 0:
                        pair_valid = False
                        break
                    quantity = size_mexc_notional(
                        instrument, nav_by_slug[slug], reference, fraction
                    )
                    if quantity <= 0:
                        pair_valid = False
                        break
                    order_side = "buy" if side == "long" else "sell"
                    try:
                        simulated, book = fill_for(instrument, order_side, quantity)
                    except Exception:
                        pair_valid = False
                        break
                    iid = int(instrument["instrument_id"])
                    mark = CYCLE.dec(ticker.get("mark_price")) or reference
                    proposed.append({
                        "instrument": instrument,
                        "ticker": ticker,
                        "side": side,
                        "atr": atr_by_id[iid],
                        "fill": simulated,
                        "target_quantity": str(quantity),
                        "current_quantity": "0",
                        "quantity_delta": str(quantity),
                        "final_quantity": str(quantity),
                        "mark_price": str(mark),
                        "mark_notional_usdt": str(quantity * mark),
                        "retained_position": False,
                        "leverage": str(spec["leverage"]),
                    })
                    fill_rows.append({
                        "instrument_id": iid,
                        "symbol": str(instrument["symbol"]),
                        "side": side,
                        "action": "OPEN",
                        "quantity_base": str(simulated.filled_quantity),
                        "entry_or_exit_price": str(simulated.average_price),
                        "notional_usdt": str(simulated.notional),
                        "mark_notional_usdt": str(quantity * mark),
                        "fee_usdt": str(simulated.fee),
                        "shortfall_bps": str(simulated.shortfall_bps),
                        "book_timestamp_ms": book["timestamp_ms"],
                        "target_leverage": str(spec["leverage"]),
                    })
                if not pair_valid or len(proposed) != 2:
                    pair_valid = False
                    break
                proposed_by_slug[slug] = proposed
                fills_by_slug[slug] = fill_rows

            if pair_valid and set(proposed_by_slug) == {"equal", "inverse"}:
                return {
                    "pair": (long_candidate.symbol, short_candidate.symbol),
                    "symbols": (
                        str(long_instrument["symbol"]),
                        str(short_instrument["symbol"]),
                    ),
                    "profile": profile,
                    "proposed_by_slug": proposed_by_slug,
                    "fills_by_slug": fills_by_slug,
                    "pairs_checked": attempted,
                    "skipped_risk_pairs": skipped_risk_pairs,
                    "skipped_leverage_pairs": skipped_leverage_pairs,
                }
        if attempted >= MAX_PAIRS_TO_CHECK:
            break

    return {
        "pair": None,
        "symbols": None,
        "profile": None,
        "proposed_by_slug": {},
        "fills_by_slug": {},
        "pairs_checked": attempted,
        "skipped_risk_pairs": skipped_risk_pairs,
        "skipped_leverage_pairs": skipped_leverage_pairs,
    }


def _monitor_account(
    client: MEXCPublicClient,
    store: MarketDataStore,
    state: dict[str, Any],
    instrument_by_id: dict[int, dict[str, Any]],
    position_tickers: dict[int, dict[str, Any]],
    missing_position_marks: list[str],
    history: dict[int, list[dict[str, Any]]],
    latest_bar_ms: int,
    server_ms: int,
) -> dict[str, Any]:
    """Apply confirmed funding, five-minute equity/risk marks and paired ATR stops."""
    report: dict[str, Any] = {
        "funding_events": [],
        "unresolved_funding_count": 0,
        "stop_exits": [],
        "trailing_stop_updates": [],
        "risk_status": "NO_OPEN_POSITIONS",
    }
    if missing_position_marks:
        report["risk_status"] = "BLOCKED_MISSING_POSITION_MARK"
        report["missing_position_marks"] = sorted(set(missing_position_marks))
        return report

    funding, unresolved = CYCLE._process_funding(client, store, state, server_ms)
    report["funding_events"] = funding
    report["unresolved_funding_count"] = unresolved

    nav = portfolio_nav(state, position_tickers)
    long_notional, short_notional = _position_notionals(state, position_tickers)
    snapshot = append_equity_snapshot(
        state, server_ms, nav, long_notional, short_notional
    )
    report["risk_snapshot"] = snapshot
    risk = state.setdefault("daily_risk", {})

    if risk.get("stop_triggered") or state.get("emergency_liquidation_pending"):
        try:
            exits = CYCLE._close_all(
                client, state, instrument_by_id, server_ms
            ) if state.get("positions") else []
            risk["flattened"] = True
            risk["flatten_error"] = None
            state["emergency_liquidation_pending"] = False
            report["stop_exits"] = exits
            report["risk_status"] = "EMERGENCY_BOOK_FLATTENED"
        except Exception as exc:
            state["emergency_liquidation_pending"] = True
            risk["flattened"] = False
            risk["flatten_attempts"] = int(risk.get("flatten_attempts", 0)) + 1
            risk["flatten_error"] = f"{type(exc).__name__}: {str(exc)[:180]}"
            report["risk_status"] = "EMERGENCY_FLATTEN_PENDING_RETRY"
    else:
        exits, trailing = CYCLE._process_stops(
            client,
            state,
            instrument_by_id,
            position_tickers,
            history,
            latest_bar_ms,
            server_ms,
        )
        report["stop_exits"] = exits
        report["trailing_stop_updates"] = trailing
        report["risk_status"] = "PAIR_STOP_FLATTENED" if exits else "WITHIN_DAILY_LIMIT"
    return report


def _daily_rebuild(
    client: MEXCPublicClient,
    rankings: Any,
    history: dict[int, list[dict[str, Any]]],
    tickers: dict[int, dict[str, Any]],
    states: dict[str, dict[str, Any]],
    instrument_by_id: dict[int, dict[str, Any]],
    latest_bar_ms: int,
    server_ms: int,
) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Flatten/reopen both books together so each uses precisely the same pair."""
    trials: dict[str, dict[str, Any]] = {}
    close_actions: dict[str, list[dict[str, Any]]] = {"equal": [], "inverse": []}
    nav_by_slug: dict[str, Decimal] = {}

    for config in ACCOUNTS:
        slug = config["slug"]
        trial = deepcopy(states[config["account_id"]])
        if trial.get("positions"):
            close_actions[slug] = CYCLE._close_all(
                client, trial, instrument_by_id, server_ms
            )
        nav_by_slug[slug] = portfolio_nav(trial, tickers)
        trials[slug] = trial

    selection = _try_common_pair(
        client, rankings, history, tickers, nav_by_slug, server_ms, latest_bar_ms
    )

    reports: dict[str, dict[str, Any]] = {}
    for config in ACCOUNTS:
        slug = config["slug"]
        trial = trials[slug]
        report: dict[str, Any] = {
            "status": "FLAT_NO_EXECUTABLE_PAIR",
            "pair": selection["symbols"],
            "risk_profile": selection["profile"],
            "pairs_checked": selection["pairs_checked"],
            "skipped_risk_pairs": selection["skipped_risk_pairs"],
            "skipped_leverage_pairs": selection["skipped_leverage_pairs"],
            "close_actions": close_actions[slug],
            "fills": [],
            "open_actions": [],
        }
        if selection["pair"] is not None:
            opened = CYCLE._apply_selected_pair(
                trial,
                selection["proposed_by_slug"][slug],
                server_ms,
            )
            CYCLE._validate_two_sided_portfolio(trial, tickers)
            if len(trial.get("positions", [])) != 2:
                raise RelativePaperError("BTC-relative rebuild did not open exactly two legs")
            report["fills"] = selection["fills_by_slug"][slug]
            report["open_actions"] = opened
            report["status"] = "PAIR_REBUILT"

        trial["last_decision_attempt_daily_bar_ms"] = int(latest_bar_ms)
        trial["last_processed_daily_bar_ms"] = int(latest_bar_ms)
        trial["pending_entry_signal"] = None
        trial["btc_relative_benchmark"] = "BTC_USDT"
        trial["btc_relative_pair"] = selection["symbols"]
        trial["btc_relative_sizing_mode"] = slug
        if selection["profile"] is not None:
            trial["btc_relative_risk_profile"] = {
                key: str(value) for key, value in selection["profile"].items()
            }
        post_nav = portfolio_nav(trial, tickers)
        risk_reset = reset_daily_risk_window(
            trial, int(server_ms), post_nav, reference="btc_relative_daily_full_refresh"
        )
        long_notional, short_notional = _position_notionals(trial, tickers)
        snapshot = append_equity_snapshot(
            trial, server_ms, post_nav, long_notional, short_notional
        )
        append_daily_equity(trial, latest_bar_ms, post_nav)
        report["risk_window_reset"] = risk_reset
        report["risk_snapshot"] = snapshot
        states[config["account_id"]] = trial
        reports[slug] = report
    return states, reports


def _write_outputs(
    states: dict[str, dict[str, Any]],
    events: list[dict[str, Any]],
    benchmark_symbol: str,
    benchmark_symbols_by_quote: dict[str, str],
    server_ms: int,
    cycle_status: str,
) -> None:
    root = Path(os.environ.get("BTC_RELATIVE_STATUS_DIR", str(Path.cwd().parent)))
    md: list[str] = [
        "# BTC-relative Trend-Quality Paper Simulations",
        "",
        f"- Updated (UTC): {datetime.fromtimestamp(server_ms / 1000, tz=UTC).isoformat()}",
        f"- BTC relative benchmarks by quote currency: {benchmark_symbols_by_quote}",
        "- Signal: Q calculated from each asset's synchronized daily close " +
        "divided by the BTC perpetual close in the same quote currency",
        "- Research universe: all active cross-margin perpetuals with a matching " +
        "BTC quote-currency benchmark and sufficient matched history",
        "- Execution universe: existing USDT quote-and-settlement contracts " +
        "that pass the turnover and simulated-fill gates",
        "- Decision cadence: completed UTC daily candle; five-minute snapshots " +
        "between decisions",
        "- Initial capital: 100 USDT per independent paper account",
        "- Paper-only: no exchange orders, private endpoints, API credentials or wallet access",
        "",
    ]
    latest_details: dict[str, dict[str, Any]] = {}
    for event in events:
        account_id = str(event.get("account_id", ""))
        if account_id in ACCOUNT_IDS:
            payload = event.get("payload", {})
            details = payload.get("details", {}) if isinstance(payload, dict) else {}
            if isinstance(details, dict):
                latest_details[account_id] = details

    for config in ACCOUNTS:
        account_id = config["account_id"]
        state = states.get(account_id)
        details = latest_details.get(account_id, {})
        md.extend([f"## {config['label']}", ""])
        if state is None:
            md.extend([
                "- Status: awaiting a verified state-branch recovery-probe checkout",
                "- Initial capital has not yet been initialized",
                "",
            ])
            continue
        positions = state.get("positions", [])
        account = account_report(state, {})
        md.extend([
            f"- Account: {account_id}",
            f"- Strategy: {config['strategy_id']}",
            f"- Initial capital: {account['initial_capital']} USDT",
            f"- NAV: {account['nav']} USDT",
            f"- ROI: {account['roi_pct']}%",
            f"- Realized gross P&L: {account['realized_gross_pnl']} USDT",
            f"- Unrealized P&L: {account['unrealized_pnl']} USDT",
            f"- Fees paid: {account['fees_paid']} USDT",
            f"- Confirmed funding: {account['confirmed_funding']} USDT",
            f"- Gross exposure / NAV: {account['gross_exposure']}x",
            f"- Net exposure / NAV: {account['net_exposure']}x",
            f"- Open positions: {len(positions)}; closed trades: {account['closed_trade_count']}",
            f"- Last status: {details.get('status', cycle_status)}",
        ])
        if positions:
            md.extend([
                "",
                "| Side | Contract | Quantity | Entry | Leverage |",
                "|---|---|---:|---:|---:|",
            ])
            md.extend(
                f"| {row['side']} | {row['symbol']} | {row['quantity']} | "
                f"{row['entry_price']} | {row.get('leverage', '2')}x |"
                for row in positions
            )
        profile = details.get("risk_profile") or state.get("btc_relative_risk_profile")
        if isinstance(profile, dict):
            md.extend([
                "",
                f"- Inverse-volatility weights (long / short): "
                f"{profile.get('long_weight', '—')} / {profile.get('short_weight', '—')}",
                "- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap "
                "as the equal book)",
                f"- Equal-exposure pair volatility: "
                f"{profile.get('equal_exposure_volatility', '—')}",
                f"- Inverse-volatility base pair volatility: "
                f"{profile.get('alternative_base_volatility', '—')}",
            ])
        md.extend(["", "### Daily NAV", ""])
        daily_rows = state.get("daily_equity", [])
        if daily_rows:
            md.extend([
                "| UTC daily bar | NAV (USDT) |",
                "|---|---:|",
                *[
                    f"| {datetime.fromtimestamp(row['timestamp_ms'] / 1000, tz=UTC).isoformat()} "
                    f"| {row['nav']} |"
                    for row in daily_rows[-30:]
                ],
            ])
        else:
            md.append("No daily NAV observation yet.")
        curve_filename = (
            "btc_relative_equal_exposure_equity_curve.svg"
            if config["slug"] == "equal"
            else "btc_relative_inverse_volatility_equity_curve.svg"
        )
        md.extend([
            "",
            f"![{config['label']} equity curve]({curve_filename})",
            "",
        ])

    md.extend([
        "## Strategy comparison",
        "",
        "Both books share the same BTC-relative Q signal, decision timestamps "
        "and selected long/short pair. "
        "The equal-exposure book targets 1x NAV notional on each leg at 2x "
        "position leverage. "
        "The inverse-volatility book reallocates the same total gross exposure "
        "toward the quieter leg using trailing 30-completed-day volatility. "
        "It keeps the equal book's 2x per-leg leverage ceiling and applies no "
        "volatility-matching leverage overlay. The chart is a sizing comparison, "
        "not a leveraged risk-matched alternative.",
        "",
        "Risk estimates use only completed daily candles at or before the "
        "decision bar. "
        "The 30-observation fallback is 50/50 sizing with no leverage overlay. "
        "The model does not assume liquidation capacity or nonlinear market "
        "impact beyond the existing "
        "public-depth simulated-fill gate.",
        "",
    ])
    (root / "BTC_RELATIVE_PAPER_STATUS.md").write_text(
        "\n".join(md), encoding="utf-8"
    )

    for config, filename, title in (
        (ACCOUNTS[0], "btc_relative_equal_exposure_equity_curve.svg",
         "BTC-relative Q — Equal Exposure"),
        (ACCOUNTS[1], "btc_relative_inverse_volatility_equity_curve.svg",
         "BTC-relative Q — Inverse Volatility, Unlevered"),
    ):
        state = states.get(config["account_id"])
        points = [] if state is None else list(state.get("daily_equity", []))
        svg = _equity_svg(
            points,
            INITIAL_CAPITAL,
            title,
            "Independent forward-paper NAV; daily UTC decision observations.",
            "#2563eb" if config["slug"] == "equal" else "#7253a6",
        )
        (root / filename).write_text(svg, encoding="utf-8")

    journal = [
        "# BTC-relative Paper Trade Journal",
        "",
        "Independent event-chain records for the two BTC-relative paper accounts.",
        "",
    ]
    relevant = [
        event for event in events
        if str(event.get("account_id", "")) in ACCOUNT_IDS
    ]
    if not relevant:
        journal.append("No BTC-relative financial events have been initialized.")
    for event in relevant[-500:]:
        account_id = str(event["account_id"])
        config = next(row for row in ACCOUNTS if row["account_id"] == account_id)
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
            f"- Status: {details.get('status', details.get('daily_decision_status', 'SNAPSHOT'))}",
        ])
        pair = details.get("selected_pair", details.get("pair"))
        if pair:
            journal.append(f"- Selected pair: {pair}")
        fills = details.get("fills", [])
        if isinstance(fills, list) and fills:
            journal.extend([
                "",
                "| Action | Side | Contract | Quantity | Price | Fee (USDT) |",
                "|---|---|---|---:|---:|---:|",
            ])
            journal.extend(
                f"| {row.get('action', 'OPEN')} | {row.get('side', '—')} | "
                f"{row.get('symbol', '—')} | {row.get('quantity_base', '—')} | "
                f"{row.get('entry_or_exit_price', row.get('exit_price', '—'))} | "
                f"{row.get('fee_usdt', row.get('exit_fee', '—'))} |"
                for row in fills if isinstance(row, dict)
            )
        journal.append("")
    (root / "BTC_RELATIVE_PAPER_TRADE_JOURNAL.md").write_text(
        "\n".join(journal), encoding="utf-8"
    )


def _run() -> int:
    market_data_dir = Path(os.environ.get("MARKET_DATA_DIR", "../market-data"))
    state_dir = Path(os.environ.get("PAPER_STATE_DIR", "../state"))
    writer_enabled = os.environ.get(
        "PAPER_STATE_WRITE_ENABLED", ""
    ).strip().lower() == "true"

    store = MarketDataStore(market_data_dir, provider="mexc")
    client = MEXCPublicClient()
    server_ms = client.server_time_ms()
    latest_bar_ms = _last_completed_daily_bar(server_ms)
    instruments = client.instruments()
    benchmarks = find_btc_benchmarks(instruments)
    benchmark = benchmarks["USDT"]
    benchmark_ids_by_quote = {
        quote: int(row["instrument_id"])
        for quote, row in benchmarks.items()
    }
    benchmark_symbols_by_quote = {
        quote: str(row["symbol"])
        for quote, row in benchmarks.items()
    }
    instrument_by_id = {
        int(row["instrument_id"]): row for row in instruments
    }
    for raw_id, row in store.manifest.get("instruments", {}).items():
        instrument_by_id.setdefault(int(raw_id), row)

    states, probes, previous_hash, events = _load_shared_event_chain(state_dir)
    probe_published = False
    if writer_enabled:
        for config in ACCOUNTS:
            account_id = config["account_id"]
            if account_id not in states and not probes[account_id]:
                previous_hash, event = _publish_account_event(
                    config,
                    "paper_state_recovery_probe",
                    {
                        "protocol": "PUBLISH_READBACK_THEN_FRESH_CHECKOUT",
                        "purpose": ("Verify shared state publisher before BTC-relative "
                                    "account initialization"),
                        "financial_state_created": False,
                        "account_initialized": False,
                        "orders_submitted": 0,
                    },
                    server_ms,
                    previous_hash,
                    probe=True,
                )
                events.append(event)
                probes[account_id] = True
                probe_published = True
        if probe_published:
            report = {
                "status": "RECOVERY_PROBES_PUBLISHED_AWAITING_FRESH_CHECKOUT",
                "provider": "mexc",
                "benchmark": str(benchmark["symbol"]),
                "benchmark_symbols_by_quote": benchmark_symbols_by_quote,
                "paper_accounts_initialized": 0,
                "orders_submitted": 0,
                "credentials_used": False,
                "private_endpoints_used": False,
                "wallet_used": False,
            }
            _write_outputs(
                states,
                events,
                str(benchmark["symbol"]),
                benchmark_symbols_by_quote,
                server_ms,
                report["status"],
            )
            print(_json_text(report))
            return 0

    if not writer_enabled:
        status = "BLOCKED_STATE_WRITE_GATE"
        _write_outputs(
            states, events, str(benchmark["symbol"]),
            benchmark_symbols_by_quote, server_ms, status,
        )
        print(_json_text({
            "status": status,
            "provider": "mexc",
            "benchmark": str(benchmark["symbol"]),
            "benchmark_symbols_by_quote": benchmark_symbols_by_quote,
            "paper_accounts_initialized": len(states),
            "orders_submitted": 0,
            "credentials_used": False,
            "private_endpoints_used": False,
            "wallet_used": False,
        }))
        return 0

    for config in ACCOUNTS:
        account_id = config["account_id"]
        if account_id not in states and probes[account_id]:
            state = initial_portfolio_state(
                INITIAL_CAPITAL,
                account_id=account_id,
                strategy_id=config["strategy_id"],
            )
            append_daily_equity(state, max(1, latest_bar_ms - 1), INITIAL_CAPITAL)
            states[account_id] = state

    if not all(config["account_id"] in states for config in ACCOUNTS):
        raise RelativePaperError(
            "Both BTC-relative recovery probes must be verified before initialization"
        )

    ticker_rows = client.tickers()
    ticker_by_id, missing_tickers = CYCLE._ticker_maps(instruments, ticker_rows)
    history = store.load_all_candles(
        start_timestamp_ms=max(0, server_ms - 365 * DAY_MS)
    )
    refresh_watermark = int(store.manifest.get("last_research_daily_bar_ms") or 0)
    market_data_ready = (
        refresh_watermark >= latest_bar_ms
        and not missing_tickers
        and all(
            history.get(instrument_id)
            and int(history[instrument_id][-1]["timestamp_ms"]) >= latest_bar_ms
            for instrument_id in benchmark_ids_by_quote.values()
        )
    )

    position_list = [
        position
        for state in states.values()
        for position in state.get("positions", [])
    ]
    position_tickers: dict[int, dict[str, Any]] = {}
    missing_position_marks: list[str] = []
    ticker_errors: list[str] = []
    if position_list:
        position_tickers, missing_position_marks, ticker_errors = (
            CYCLE._current_position_tickers(client, position_list, server_ms)
        )

    monitor_reports: dict[str, dict[str, Any]] = {}
    for config in ACCOUNTS:
        account_id = config["account_id"]
        state = states[account_id]
        state_positions = list(state.get("positions", []))
        state_missing = [
            str(row["symbol"]) for row in state_positions
            if int(row["instrument_id"]) not in position_tickers
        ]
        monitor_reports[config["slug"]] = _monitor_account(
            client,
            store,
            state,
            instrument_by_id,
            {
                int(row["instrument_id"]): position_tickers[int(row["instrument_id"])]
                for row in state_positions
                if int(row["instrument_id"]) in position_tickers
            },
            state_missing,
            history,
            latest_bar_ms,
            server_ms,
        )

    account_due = any(
        state.get("last_decision_attempt_daily_bar_ms") is None
        or latest_bar_ms > int(state.get("last_decision_attempt_daily_bar_ms") or 0)
        for state in states.values()
    )
    decision_reports: dict[str, dict[str, Any]] = {}
    rankings = None
    cycle_status = "FIVE_MINUTE_PORTFOLIO_SNAPSHOT"
    if account_due and market_data_ready:
        if any(
            state.get("daily_risk", {}).get("stop_triggered")
            or state.get("emergency_liquidation_pending")
            for state in states.values()
        ):
            cycle_status = "DAILY_DECISION_BLOCKED_BY_RISK_STOP"
        else:
            nav_reference = max(
                portfolio_nav(state, ticker_by_id)
                for state in states.values()
            )
            rankable_instruments = [
                instrument
                for instrument in instruments
                if store.manifest.get("instruments", {}).get(
                    str(instrument["instrument_id"]), {}
                ).get("history_status") != "NO_TRADES_IN_WINDOW"
            ]
            rankings = rank_btc_relative_universe(
                rankable_instruments,
                history,
                ticker_by_id,
                nav_reference,
                benchmark_instrument_ids_by_quote=benchmark_ids_by_quote,
                cutoff_ms=latest_bar_ms,
            )
            if rankings.executable_longs and rankings.executable_shorts:
                states, decision_reports = _daily_rebuild(
                    client,
                    rankings,
                    history,
                    ticker_by_id,
                    states,
                    instrument_by_id,
                    latest_bar_ms,
                    server_ms,
                )
                cycle_status = (
                    "PAIR_REBUILT"
                    if all(row["status"] == "PAIR_REBUILT"
                           for row in decision_reports.values())
                    else "FLAT_NO_EXECUTABLE_PAIR"
                )
            if not decision_reports:
                # A daily bar with no two-sided executable ranking still flattens
                # each prior book instead of carrying a stale relative signal.
                for config in ACCOUNTS:
                    slug = config["slug"]
                    state = deepcopy(states[config["account_id"]])
                    closes = (
                        CYCLE._close_all(client, state, instrument_by_id, server_ms)
                        if state.get("positions") else []
                    )
                    state["last_decision_attempt_daily_bar_ms"] = latest_bar_ms
                    state["last_processed_daily_bar_ms"] = latest_bar_ms
                    state["pending_entry_signal"] = None
                    nav = portfolio_nav(state, ticker_by_id)
                    append_daily_equity(state, latest_bar_ms, nav)
                    states[config["account_id"]] = state
                    decision_reports[slug] = {
                        "status": "FLAT_NO_EXECUTABLE_PAIR",
                        "pair": None,
                        "risk_profile": None,
                        "close_actions": closes,
                        "fills": [],
                        "open_actions": [],
                        "pairs_checked": 0,
                    }
                cycle_status = "FLAT_NO_EXECUTABLE_PAIR"
    elif account_due and not market_data_ready:
        cycle_status = "DAILY_DECISION_BLOCKED_INCOMPLETE_BTC_OR_UNIVERSE_HISTORY"

    # Persist per-account events on one global hash chain, advancing the parent
    # after each remote read-back. The accounts therefore remain independent.
    for config in ACCOUNTS:
        slug = config["slug"]
        account_id = config["account_id"]
        state = states[account_id]
        state["btc_relative_benchmark"] = str(benchmark["symbol"])
        state["btc_relative_benchmarks_by_quote"] = benchmark_symbols_by_quote
        decision = decision_reports.get(slug, {})
        details = {
            "provider": "mexc",
            "benchmark_symbol": str(benchmark["symbol"]),
            "benchmark_symbols_by_quote": benchmark_symbols_by_quote,
            "benchmark_instrument_id_by_quote": benchmark_ids_by_quote,
            "daily_bar_timestamp_ms": latest_bar_ms,
            "market_data_ready": market_data_ready,
            "decision_status": decision.get("status", cycle_status),
            "status": decision.get("status", cycle_status),
            "selected_pair": decision.get("pair"),
            "risk_profile": (
                None if decision.get("risk_profile") is None
                else {
                    key: str(value)
                    for key, value in decision["risk_profile"].items()
                }
            ),
            "pairs_checked": decision.get("pairs_checked", 0),
            "skipped_risk_pairs": decision.get("skipped_risk_pairs", 0),
            "skipped_leverage_pairs": decision.get("skipped_leverage_pairs", 0),
            "fills": (
                decision.get("fills", [])
                + decision.get("close_actions", [])
            ),
            "open_actions": decision.get("open_actions", []),
            "monitoring": monitor_reports.get(slug, {}),
            "research_long_top": (
                []
                if rankings is None
                else [
                    {
                        "symbol": rankings.instruments_by_key[row.symbol]["symbol"],
                        "q": str(row.q),
                    }
                    for row in rankings.research_longs[:20]
                ]
            ),
            "research_short_top": (
                []
                if rankings is None
                else [
                    {
                        "symbol": rankings.instruments_by_key[row.symbol]["symbol"],
                        "q": str(row.q),
                    }
                    for row in rankings.research_shorts[:20]
                ]
            ),
            "paper_only": True,
            "orders_submitted": 0,
        }
        event_type = (
            "btc_relative_daily_decision"
            if slug in decision_reports else "btc_relative_portfolio_snapshot"
        )
        previous_hash, event = _publish_account_event(
            config,
            event_type,
            details,
            server_ms,
            previous_hash,
            state=state,
        )
        events.append(event)

    store.save_manifest(server_ms)
    store.prune_snapshots(server_ms)
    _write_outputs(
        states,
        events,
        str(benchmark["symbol"]),
        benchmark_symbols_by_quote,
        server_ms,
        cycle_status,
    )
    report = {
        "status": cycle_status,
        "run_utc": datetime.fromtimestamp(server_ms / 1000, tz=UTC).isoformat(),
        "provider": "mexc",
        "benchmark_symbol": str(benchmark["symbol"]),
        "benchmark_symbols_by_quote": benchmark_symbols_by_quote,
        "benchmark_instrument_id_by_quote": benchmark_ids_by_quote,
        "active_cross_margin_perpetual_count": len(instruments),
        "usdt_execution_eligible_count": sum(
            bool(row.get("usdt_account_eligible")) for row in instruments
        ),
        "research_long_top": (
            []
            if rankings is None
            else [
                {
                    "symbol": rankings.instruments_by_key[row.symbol]["symbol"],
                    "q": str(row.q),
                }
                for row in rankings.research_longs[:20]
            ]
        ),
        "research_short_top": (
            []
            if rankings is None
            else [
                {
                    "symbol": rankings.instruments_by_key[row.symbol]["symbol"],
                    "q": str(row.q),
                }
                for row in rankings.research_shorts[:20]
            ]
        ),
        "market_data_refresh_watermark_ms": refresh_watermark,
        "latest_completed_daily_bar_ms": latest_bar_ms,
        "market_data_ready": market_data_ready,
        "missing_ticker_count": len(missing_tickers),
        "missing_position_marks": missing_position_marks,
        "position_ticker_errors": ticker_errors,
        "account_reports": {
            config["slug"]: account_report(
                states[config["account_id"]], position_tickers
            )
            for config in ACCOUNTS
        },
        "decision_reports": decision_reports,
        "monitor_reports": monitor_reports,
        "paper_account_ids": sorted(ACCOUNT_IDS),
        "state_write_mode": "SHARED_HASH_CHAIN_REMOTE_READBACK_VERIFIED",
        "orders_submitted": 0,
        "credentials_used": False,
        "private_endpoints_used": False,
        "wallet_used": False,
    }
    report_dir = market_data_dir / "data" / "reports" / "mexc"
    report_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "btc_relative_latest_cycle.json").write_text(
        _json_text(report) + "\n",
        encoding="utf-8",
    )
    (report_dir / "btc_relative_latest_cycle.md").write_text(
        "# BTC-relative MEXC Paper Cycle\n\n"
        + f"- Status: {cycle_status}\n"
        + f"- Primary benchmark: {benchmark['symbol']}\n"
        + f"- Quote-currency BTC benchmarks: {benchmark_symbols_by_quote}\n"
        + f"- Active cross-margin perpetuals: {len(instruments)}\n"
        + f"- Market-data ready: {market_data_ready}\n"
        + "- Orders submitted: 0\n",
        encoding="utf-8",
    )
    print(_json_text(report))
    return 0 if market_data_ready or not account_due else 1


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
        }, indent=2, default=str))
        raise SystemExit(1) from exc
