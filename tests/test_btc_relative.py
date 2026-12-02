from __future__ import annotations

import importlib.util
import json
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any

from trend_quality.btc_relative import (
    find_btc_benchmarks,
    find_btc_usdt_benchmark,
    rank_btc_relative_universe,
    relative_close_series,
    size_mexc_notional,
)
from trend_quality.indicators import QObservation


def instrument(
    instrument_id: int,
    symbol: str,
    base: str,
    *,
    quote: str = "USDT",
    settlement: str | None = None,
) -> dict[str, Any]:
    settlement_asset = settlement or quote
    return {
        "instrument_id": instrument_id,
        "symbol": symbol,
        "base_asset": base,
        "quote_asset": quote,
        "settlement_asset": settlement_asset,
        "settlement": None,
        "usdt_account_eligible": quote == "USDT" and settlement_asset == "USDT",
        "contract_size": "0.1",
        "quantity_step_contracts": "1",
        "min_contracts": "1",
        "max_contracts": "1000",
    }


def candles(instrument_id: int, closes: list[float]) -> list[dict[str, Any]]:
    return [
        {
            "instrument_id": instrument_id,
            "timestamp_ms": 1_800_000_000_000 + i * 86_400_000,
            "close": str(close),
            "volume": "1000",
            "turnover_usdt": "200000",
        }
        for i, close in enumerate(closes)
    ]


def fake_q(closes: list[float]) -> list[QObservation]:
    direction = "bullish" if closes[-1] > closes[0] else "bearish"
    q = 3.5 if direction == "bullish" else -3.2
    return [
        QObservation(
            index=len(closes) - 1,
            direction=direction,
            cycle_start_index=1,
            cycle_age=len(closes) - 1,
            fast_ema=1.1,
            slow_ema=1.0,
            cpc=0.1,
            trend=0.1,
            noise=0.01,
            q=q,
            b=90.0,
        )
    ]


def test_relative_closes_use_exact_timestamp_intersection_and_cutoff() -> None:
    asset = [
        {"timestamp_ms": 1, "close": "200"},
        {"timestamp_ms": 2, "close": "300"},
        {"timestamp_ms": 3, "close": "999"},
    ]
    benchmark = [
        {"timestamp_ms": 1, "close": "100"},
        {"timestamp_ms": 2, "close": "100"},
        {"timestamp_ms": 4, "close": "100"},
    ]

    result = relative_close_series(asset, benchmark, cutoff_ms=2)

    assert result == [(1, 2.0), (2, 3.0)]


def test_btc_benchmark_resolution_requires_one_usdt_settled_btc_perpetual() -> None:
    benchmark = instrument(1, "BTC_USDT", "BTC")
    assert find_btc_usdt_benchmark([benchmark]) == benchmark

    with_invalid = [
        benchmark,
        instrument(2, "BTC_USDC", "BTC", settlement="USDC"),
    ]
    assert find_btc_usdt_benchmark(with_invalid) == benchmark


def test_btc_relative_ranker_covers_each_quote_currency_with_its_btc_benchmark(
    monkeypatch,
) -> None:
    import trend_quality.btc_relative as relative

    monkeypatch.setattr(relative, "compute_q_series", fake_q)
    btc_usdt = instrument(1, "BTC_USDT", "BTC")
    btc_usdc = instrument(10, "BTC_USDC", "BTC", quote="USDC")
    btc_usd1 = instrument(20, "BTC_USD1", "BTC", quote="USD1")
    btc_usd = instrument(
        30, "BTC_USD", "BTC", quote="USD", settlement="BTC"
    )
    up_usdc = instrument(11, "UP_USDC", "UP", quote="USDC")
    down_usd1 = instrument(21, "DOWN_USD1", "DOWN", quote="USD1")
    up_usd = instrument(31, "UP_USD", "UP", quote="USD", settlement="UP")
    instruments = [
        btc_usdt, btc_usdc, btc_usd1, btc_usd,
        up_usdc, down_usd1, up_usd,
    ]
    benchmark_rows = [100.0 + index for index in range(40)]
    histories = {
        1: candles(1, benchmark_rows),
        10: candles(10, benchmark_rows),
        20: candles(20, benchmark_rows),
        30: candles(30, benchmark_rows),
        11: candles(11, [200.0 + 5.0 * index for index in range(40)]),
        21: candles(21, [300.0 + 0.5 * index for index in range(40)]),
        31: candles(31, [400.0 + 10.0 * index for index in range(40)]),
    }
    benchmark_map = find_btc_benchmarks(instruments)

    assert set(benchmark_map) == {"USDT", "USDC", "USD1", "USD"}
    assert {
        quote: row["symbol"] for quote, row in benchmark_map.items()
    } == {
        "USDT": "BTC_USDT",
        "USDC": "BTC_USDC",
        "USD1": "BTC_USD1",
        "USD": "BTC_USD",
    }

    tickers = {
        int(row["instrument_id"]): {"last_price": "100"}
        for row in instruments
    }
    ranked = rank_btc_relative_universe(
        instruments,
        histories,
        tickers,
        Decimal("100"),
        benchmark_instrument_ids_by_quote={
            quote: int(row["instrument_id"])
            for quote, row in benchmark_map.items()
        },
        cutoff_ms=1_800_000_000_000 + 39 * 86_400_000,
    )

    assert [row.symbol for row in ranked.research_longs] == ["mexc:11", "mexc:31"]
    assert [row.symbol for row in ranked.research_shorts] == ["mexc:21"]
    assert ranked.executable_longs == []
    assert ranked.executable_shorts == []
    assert sum("NO_BTC_BENCHMARK_FOR_QUOTE" in row for row in ranked.excluded) == 0
    assert sum("BTC_BENCHMARK_NOT_A_CANDIDATE" in row for row in ranked.excluded) == 4


def test_btc_relative_ranker_ranks_ratio_trend_not_dollar_trend(monkeypatch) -> None:
    import trend_quality.btc_relative as relative

    monkeypatch.setattr(relative, "compute_q_series", fake_q)
    benchmark = instrument(1, "BTC_USDT", "BTC")
    outperformer = instrument(2, "UP_USDT", "UP")
    underperformer = instrument(3, "DOWN_USDT", "DOWN")
    research_only = instrument(4, "ALT_USDT", "ALT", settlement="USDC")

    # Every asset's dollar price rises. Only the asset/BTC ratios distinguish
    # the outperformer from the underperformer.
    btc_prices = [100.0 + i for i in range(40)]
    up_prices = [200.0 + 5.0 * i for i in range(40)]
    down_prices = [300.0 + 0.5 * i for i in range(40)]
    alt_prices = [400.0 + 10.0 * i for i in range(40)]
    histories = {
        1: candles(1, btc_prices),
        2: candles(2, up_prices),
        3: candles(3, down_prices),
        4: candles(4, alt_prices),
    }
    tickers = {
        iid: {"last_price": str(prices[-1])}
        for iid, prices in (
            (1, btc_prices),
            (2, up_prices),
            (3, down_prices),
            (4, alt_prices),
        )
    }
    instruments = [benchmark, outperformer, underperformer, research_only]
    ranked = rank_btc_relative_universe(
        instruments,
        histories,
        tickers,
        Decimal("100"),
        benchmark_instrument_id=1,
        cutoff_ms=1_800_000_000_000 + 39 * 86_400_000,
    )

    assert [row.symbol for row in ranked.research_longs] == ["mexc:2", "mexc:4"]
    assert [row.symbol for row in ranked.research_shorts] == ["mexc:3"]
    assert [row.symbol for row in ranked.executable_longs] == ["mexc:2"]
    assert [row.symbol for row in ranked.executable_shorts] == ["mexc:3"]
    assert any("BTC_BENCHMARK_NOT_A_CANDIDATE" in reason for reason in ranked.excluded)
    assert any("NON_USDT_SETTLEMENT_RESEARCH_ONLY" in reason for reason in ranked.excluded)


def test_relative_ranker_excludes_assets_without_matched_benchmark_bars(monkeypatch) -> None:
    import trend_quality.btc_relative as relative

    monkeypatch.setattr(relative, "compute_q_series", fake_q)
    benchmark = instrument(1, "BTC_USDT", "BTC")
    alt = instrument(2, "ALT_USDT", "ALT")
    history = {
        1: candles(1, [100.0 + i for i in range(40)]),
        2: candles(2, [200.0 + i for i in range(10)]),
    }
    result = rank_btc_relative_universe(
        [benchmark, alt],
        history,
        {2: {"last_price": "210"}},
        Decimal("100"),
        benchmark_instrument_id=1,
        cutoff_ms=1_800_000_000_000 + 39 * 86_400_000,
    )

    assert result.research_longs == []
    assert result.research_shorts == []
    assert any("INSUFFICIENT_MATCHED_BTC_HISTORY" in reason for reason in result.excluded)


def test_notional_sizer_supports_risk_matched_exposure_above_one_nav() -> None:
    rules = instrument(7, "ALT_USDT", "ALT")
    quantity = size_mexc_notional(
        rules,
        Decimal("100"),
        Decimal("10"),
        Decimal("2.5"),
    )

    assert quantity == Decimal("25.0")
    assert quantity * Decimal("10") == Decimal("250.0")


def test_notional_sizer_respects_maximum_and_minimum_contract_size() -> None:
    rules = {
        **instrument(8, "SMALL_USDT", "SMALL"),
        "contract_size": "1",
        "quantity_step_contracts": "1",
        "min_contracts": "10",
        "max_contracts": "20",
    }

    below_minimum = size_mexc_notional(
        rules, Decimal("1"), Decimal("100"), Decimal("0.5")
    )
    above_maximum = size_mexc_notional(
        rules, Decimal("100"), Decimal("1"), Decimal("5")
    )

    assert below_minimum == Decimal("0")
    assert above_maximum == Decimal("0")

def test_forward_paper_runner_imports_and_enforces_increase_only_risk_matching() -> None:
    script_path = (
        Path(__file__).resolve().parents[1]
        / "scripts"
        / "btc_relative_paper_cycle.py"
    )
    spec = importlib.util.spec_from_file_location(
        "btc_relative_paper_cycle_test_module", script_path
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    assert module._risk_match_is_achievable({
        "observations": 30,
        "equal_exposure_volatility": "0.02",
        "alternative_base_volatility": "0.01",
    })
    assert not module._risk_match_is_achievable({
        "observations": 30,
        "equal_exposure_volatility": "0.02",
        "alternative_base_volatility": "0.03",
    })
    assert module._risk_match_is_achievable({
        "observations": 29,
        "equal_exposure_volatility": "0",
        "alternative_base_volatility": "0",
    })

def test_btc_relative_json_serializer_handles_decimal_metrics() -> None:
    script_path = (
        Path(__file__).resolve().parents[1]
        / "scripts"
        / "btc_relative_paper_cycle.py"
    )
    spec = importlib.util.spec_from_file_location(
        "btc_relative_json_serializer_test_module", script_path
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    rendered = module._json_text({
        "nav": Decimal("99.923786560"),
        "fees_paid": Decimal("0.076033440"),
    })

    assert json.loads(rendered) == {
        "nav": "99.923786560",
        "fees_paid": "0.076033440",
    }
