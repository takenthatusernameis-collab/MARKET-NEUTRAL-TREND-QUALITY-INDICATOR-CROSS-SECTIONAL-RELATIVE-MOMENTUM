from __future__ import annotations

import importlib.util
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any

from trend_quality.btc_relative import rank_btc_relative_universe
from trend_quality.indicators import QObservation
from trend_quality.mexc_paper import rank_mexc_universe


def fake_q(closes: list[float]) -> list[QObservation]:
    return [
        QObservation(
            index=len(closes) - 1,
            direction="bullish",
            cycle_start_index=1,
            cycle_age=len(closes) - 1,
            fast_ema=2.0,
            slow_ema=1.0,
            cpc=1.0,
            trend=1.0,
            noise=0.1,
            q=3.0,
            b=90.0,
        )
    ]


def _weekly_rows(instrument_id: int, close_start: int) -> list[dict[str, Any]]:
    base = 1_800_000_000_000
    return [
        {
            "instrument_id": instrument_id,
            "timestamp_ms": base + index * 7 * 86_400_000,
            "close": str(close_start + index),
        }
        for index in range(35)
    ]


def _daily_execution_rows(instrument_id: int) -> list[dict[str, Any]]:
    base = 1_800_000_000_000
    return [
        {
            "instrument_id": instrument_id,
            "timestamp_ms": base + index * 86_400_000,
            "close": "1",
            "volume": "1000",
            "turnover_usdt": "1000000",
        }
        for index in range(35)
    ]


def _instrument(
    instrument_id: int, symbol: str, base: str
) -> dict[str, Any]:
    return {
        "instrument_id": instrument_id,
        "symbol": symbol,
        "base_asset": base,
        "quote_asset": "USDT",
        "settlement_asset": "USDT",
        "settlement": None,
        "usdt_account_eligible": True,
        "contract_size": "0.1",
        "quantity_step_contracts": "1",
        "min_contracts": "1",
        "max_contracts": "100000",
    }


def test_usd_weekly_signal_keeps_execution_turnover_gate_daily(monkeypatch) -> None:
    import trend_quality.mexc_paper as paper

    monkeypatch.setattr(paper, "compute_q_series", fake_q)
    instrument = _instrument(10, "UP_USDT", "UP")
    weekly = {10: _weekly_rows(10, 100)}
    daily_execution = {10: _daily_execution_rows(10)}
    ranked = rank_mexc_universe(
        [instrument],
        weekly,
        {10: {"last_price": "100"}},
        Decimal("100"),
        execution_histories=daily_execution,
    )
    assert [row.symbol for row in ranked.executable_longs] == ["mexc:10"]
    assert not ranked.executable_shorts


def test_btc_weekly_signal_uses_daily_execution_turnover_history(monkeypatch) -> None:
    import trend_quality.btc_relative as relative

    monkeypatch.setattr(relative, "compute_q_series", fake_q)
    benchmark = _instrument(1, "BTC_USDT", "BTC")
    candidate = _instrument(2, "UP_USDT", "UP")
    weekly = {
        1: _weekly_rows(1, 100),
        2: _weekly_rows(2, 200),
    }
    daily_execution = {2: _daily_execution_rows(2)}
    ranked = rank_btc_relative_universe(
        [benchmark, candidate],
        weekly,
        {
            1: {"last_price": "100"},
            2: {"last_price": "200"},
        },
        Decimal("100"),
        benchmark_instrument_ids_by_quote={"USDT": 1},
        cutoff_ms=weekly[1][-1]["timestamp_ms"],
        execution_histories=daily_execution,
    )
    assert [row.symbol for row in ranked.executable_longs] == ["mexc:2"]
    assert not ranked.executable_shorts

def _load_weekly_cycle_module():
    path = Path(__file__).resolve().parents[1] / "scripts" / "weekly_portfolio_cycle.py"
    spec = importlib.util.spec_from_file_location("weekly_portfolio_cycle_test_module", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_weekly_coverage_allows_insufficient_history_and_requires_current_bars(
) -> None:
    cycle = _load_weekly_cycle_module()
    latest_bar = 1_800_000_000_000
    instruments = [
        {"instrument_id": 1, "symbol": "AVAILABLE_FRESH_USDT"},
        {"instrument_id": 2, "symbol": "AVAILABLE_STALE_USDT"},
        {"instrument_id": 3, "symbol": "INSUFFICIENT_USDT"},
        {"instrument_id": 4, "symbol": "NO_TRADES_THIS_BAR_USDT"},
    ]
    manifest = {
        "1": {
            "bootstrap_complete": True,
            "history_status": "AVAILABLE",
            "last_checked_daily_bar_ms": latest_bar,
            "last_candle_timestamp_ms": latest_bar,
        },
        "2": {
            "bootstrap_complete": True,
            "history_status": "AVAILABLE",
            "last_checked_daily_bar_ms": latest_bar,
            "last_candle_timestamp_ms": latest_bar - 86_400_000,
        },
        "3": {
            "bootstrap_complete": True,
            "history_status": "INSUFFICIENT_HISTORY",
            "last_checked_daily_bar_ms": latest_bar,
            "last_candle_timestamp_ms": latest_bar - 86_400_000,
        },
        "4": {
            "bootstrap_complete": True,
            "history_status": "NO_TRADES_IN_WINDOW",
            "last_checked_daily_bar_ms": latest_bar,
            "last_candle_timestamp_ms": latest_bar - 86_400_000,
            "last_no_trade_daily_bar_ms": latest_bar,
        },
    }
    history = {
        1: [{"timestamp_ms": latest_bar}],
        2: [{"timestamp_ms": latest_bar - 86_400_000}],
        3: [{"timestamp_ms": latest_bar - 86_400_000}],
        4: [{"timestamp_ms": latest_bar - 86_400_000}],
    }

    assert cycle._daily_history_coverage_failures(
        instruments, manifest, history, latest_bar
    ) == ["AVAILABLE_STALE_USDT"]


def test_weekly_coverage_fails_closed_for_new_unmanifested_active_contract() -> None:
    cycle = _load_weekly_cycle_module()
    latest_bar = 1_800_000_000_000

    assert cycle._daily_history_coverage_failures(
        [{"instrument_id": 99, "symbol": "NEW_ACTIVE_USDT"}],
        {},
        {},
        latest_bar,
    ) == ["NEW_ACTIVE_USDT"]

