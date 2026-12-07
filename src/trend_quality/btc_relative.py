"""Bitcoin-relative Q ranking and notional sizing for forward-paper simulations."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from decimal import Decimal
from statistics import median
from typing import Any

from .indicators import compute_q_series
from .mexc_paper import (
    DEFAULT_MAX_TURNOVER_SHARE,
    DEFAULT_Q_THRESHOLD,
    MIN_HISTORY_FOR_RANKING,
    MEXCRankings,
    base_quantity_rules,
)
from .portfolio import floor_to_step
from .ranking import rank_candidates

ZERO = Decimal("0")


def find_btc_benchmarks(
    instruments: Sequence[dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    """Resolve one active BTC perpetual per quote currency in the research universe.

    Dividing prices quoted in different currencies would be dimensionally invalid.
    Each contract is therefore compared with the BTC perpetual carrying the same
    quote asset (for example, ALT_USDC / BTC_USDC and ALT_USDT / BTC_USDT).
    This preserves the full active cross-margin perpetual research universe.
    """
    quote_assets = sorted({
        str(row.get("quote_asset", "")).upper()
        for row in instruments
        if str(row.get("quote_asset", "")).strip()
    })
    benchmarks: dict[str, dict[str, Any]] = {}
    for quote_asset in quote_assets:
        matches = [
            row for row in instruments
            if str(row.get("base_asset", "")).upper() == "BTC"
            and str(row.get("quote_asset", "")).upper() == quote_asset
            and row.get("settlement") is None
        ]
        if len(matches) > 1:
            preferred = [
                row for row in matches
                if str(row.get("settlement_asset", "")).upper() == quote_asset
            ]
            if len(preferred) == 1:
                matches = preferred
        if len(matches) == 1:
            benchmarks[quote_asset] = matches[0]
    if "USDT" not in benchmarks:
        raise ValueError("The active BTC_USDT perpetual benchmark is unavailable")
    return benchmarks


def find_btc_usdt_benchmark(
    instruments: Sequence[dict[str, Any]],
) -> dict[str, Any]:
    """Compatibility helper returning the BTC_USDT benchmark."""
    return find_btc_benchmarks(instruments)["USDT"]


def relative_close_series(
    asset_history: Sequence[dict[str, Any]],
    benchmark_history: Sequence[dict[str, Any]],
    *,
    cutoff_ms: int,
) -> list[tuple[int, float]]:
    """Build asset/BTC closes from exact timestamp intersections, without look-ahead."""
    def close_map(rows: Sequence[dict[str, Any]]) -> dict[int, float]:
        result: dict[int, float] = {}
        for row in rows:
            stamp = int(row.get("timestamp_ms", 0))
            close = float(row.get("close", 0))
            if stamp > 0 and stamp <= cutoff_ms and close > 0:
                result[stamp] = close
        return result

    asset = close_map(asset_history)
    benchmark = close_map(benchmark_history)
    common = sorted(set(asset) & set(benchmark))
    return [
        (stamp, asset[stamp] / benchmark[stamp])
        for stamp in common
    ]


def rank_btc_relative_universe(
    instruments: Sequence[dict[str, Any]],
    histories: Mapping[int, Sequence[dict[str, Any]]],
    tickers: Mapping[int, dict[str, Any]],
    nav: Decimal,
    *,
    benchmark_instrument_ids_by_quote: Mapping[str, int] | None = None,
    benchmark_instrument_id: int | None = None,
    cutoff_ms: int,
    threshold: float = DEFAULT_Q_THRESHOLD,
    minimum_history: int = MIN_HISTORY_FOR_RANKING,
    max_turnover_share: Decimal = DEFAULT_MAX_TURNOVER_SHARE,
    execution_histories: Mapping[int, Sequence[dict[str, Any]]] | None = None,
) -> MEXCRankings:
    """Rank the full perpetual universe by Q(asset close / same-quote BTC close).

    Research includes every active cross-margin perpetual that has a matching
    BTC benchmark in its quote currency and sufficient matched history. The BTC
    benchmark contracts are denominators, never candidates. Only USDT quote-and-
    settlement contracts enter the existing single-currency execution shortlist.
    """
    if not nav.is_finite() or nav <= ZERO:
        raise ValueError("nav must be finite and positive")
    if minimum_history < 1 or max_turnover_share <= ZERO:
        raise ValueError("Invalid history or turnover policy")

    benchmark_ids = {
        str(quote).upper(): int(instrument_id)
        for quote, instrument_id in (benchmark_instrument_ids_by_quote or {}).items()
    }
    if not benchmark_ids and benchmark_instrument_id is not None:
        benchmark_ids["USDT"] = int(benchmark_instrument_id)
    if not benchmark_ids:
        raise ValueError("At least one BTC benchmark instrument is required")

    observations: list[tuple[str, Any]] = []
    eligible_for_execution: set[str] = set()
    instruments_by_key: dict[str, dict[str, Any]] = {}
    excluded: list[str] = []

    for instrument in instruments:
        instrument_id = int(instrument["instrument_id"])
        symbol = str(instrument["symbol"])
        quote_asset = str(instrument.get("quote_asset", "")).upper()
        benchmark_id = benchmark_ids.get(quote_asset)
        if benchmark_id is None:
            excluded.append(f"{symbol}:NO_BTC_BENCHMARK_FOR_QUOTE:{quote_asset or 'UNKNOWN'}")
            continue
        if instrument_id == benchmark_id:
            excluded.append(f"{symbol}:BTC_BENCHMARK_NOT_A_CANDIDATE")
            continue

        benchmark_rows = histories.get(benchmark_id, ())
        if not benchmark_rows:
            excluded.append(f"{symbol}:MISSING_BTC_BENCHMARK_HISTORY:{quote_asset}")
            continue

        rows = histories.get(instrument_id, ())
        relative = relative_close_series(
            rows, benchmark_rows, cutoff_ms=cutoff_ms
        )
        if len(relative) < minimum_history:
            excluded.append(
                f"{symbol}:INSUFFICIENT_MATCHED_BTC_HISTORY:{len(relative)}"
            )
            continue

        ticker = tickers.get(instrument_id)
        if ticker is None or Decimal(str(ticker.get("last_price", "0"))) <= ZERO:
            excluded.append(f"{symbol}:MISSING_OR_INVALID_TICKER")
            continue

        key = f"mexc:{instrument_id}"
        points = compute_q_series([value for _, value in relative])
        point = points[-1]
        if point.q is None:
            excluded.append(f"{symbol}:NO_VALID_BTC_RELATIVE_Q")
            continue

        observations.append((key, point))
        instruments_by_key[key] = instrument

        usdt_account_eligible = instrument.get(
            "usdt_account_eligible",
            quote_asset == "USDT"
            and str(instrument.get("settlement_asset", "")).upper() == "USDT",
        )
        if not usdt_account_eligible:
            excluded.append(f"{symbol}:NON_USDT_SETTLEMENT_RESEARCH_ONLY")
            continue

        turnover_values: list[Decimal] = []
        execution_rows = (execution_histories or {}).get(instrument_id, rows)
        eligible_rows = sorted(
            (
                row for row in execution_rows
                if 0 < int(row.get("timestamp_ms", 0)) <= cutoff_ms
            ),
            key=lambda row: int(row["timestamp_ms"]),
        )
        for row in eligible_rows[-30:]:
            value = row.get("turnover_usdt")
            if value is None:
                close = Decimal(str(row.get("close", "0")))
                volume = Decimal(str(row.get("volume", "0")))
                value = close * volume
            turnover = Decimal(str(value))
            if turnover.is_finite() and turnover > ZERO:
                turnover_values.append(turnover)
        if not turnover_values:
            excluded.append(f"{symbol}:NO_TURNOVER_HISTORY")
            continue
        median_turnover = Decimal(str(median(turnover_values)))
        if nav <= median_turnover * max_turnover_share:
            eligible_for_execution.add(key)
        else:
            excluded.append(f"{symbol}:TURNOVER_CAP")

    research_longs, research_shorts = rank_candidates(
        observations, threshold=threshold
    )
    executable_longs, executable_shorts = rank_candidates(
        observations,
        threshold=threshold,
        execution_eligible=eligible_for_execution,
    )
    return MEXCRankings(
        research_longs=research_longs,
        research_shorts=research_shorts,
        executable_longs=executable_longs,
        executable_shorts=executable_shorts,
        instruments_by_key=instruments_by_key,
        excluded=excluded,
    )


def size_mexc_notional(
    instrument: Mapping[str, Any],
    nav: Decimal,
    reference_price: Decimal,
    notional_fraction: Decimal,
) -> Decimal:
    """Size a leg to an arbitrary NAV notional fraction, rounding down to venue lots.

    Unlike the existing 1x-per-leg helper, this permits fractions above 1.0 so
    the inherited inverse-volatility leverage overlay can be modelled explicitly.
    """
    for value, name in (
        (nav, "nav"),
        (reference_price, "reference_price"),
        (notional_fraction, "notional_fraction"),
    ):
        if not isinstance(value, Decimal) or not value.is_finite():
            raise ValueError(f"{name} must be a finite Decimal")
    if nav <= ZERO or reference_price <= ZERO or notional_fraction <= ZERO:
        raise ValueError("NAV, price and target notional fraction must be positive")

    step, minimum, maximum, _ = base_quantity_rules(instrument, reference_price)
    quantity = floor_to_step(nav * notional_fraction / reference_price, step)
    if quantity > maximum or quantity < minimum:
        return ZERO
    return quantity
