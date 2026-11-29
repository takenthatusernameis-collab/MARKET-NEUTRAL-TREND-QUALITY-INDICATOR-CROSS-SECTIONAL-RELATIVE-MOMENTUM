"""Bitcoin-relative Q ranking and notional sizing for forward-paper simulations."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from decimal import Decimal
from statistics import median
from typing import Any

from .mexc_paper import (
    DEFAULT_MAX_TURNOVER_SHARE,
    DEFAULT_Q_THRESHOLD,
    MIN_HISTORY_FOR_RANKING,
    MEXCRankings,
    base_quantity_rules,
)
from .indicators import compute_q_series
from .portfolio import floor_to_step
from .ranking import Candidate, rank_candidates

ZERO = Decimal("0")
ONE = Decimal("1")


def find_btc_usdt_benchmark(
    instruments: Sequence[dict[str, Any]],
) -> dict[str, Any]:
    """Resolve the single active BTC_USDT perpetual used as the relative benchmark."""
    matches = [
        row for row in instruments
        if str(row.get("base_asset", "")).upper() == "BTC"
        and str(row.get("quote_asset", "")).upper() == "USDT"
        and str(row.get("settlement_asset", "")).upper() == "USDT"
        and row.get("settlement") is None
    ]
    if len(matches) != 1:
        raise ValueError(
            "Expected exactly one active BTC_USDT perpetual benchmark; "
            f"found {len(matches)}"
        )
    return matches[0]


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
    benchmark_instrument_id: int,
    cutoff_ms: int,
    threshold: float = DEFAULT_Q_THRESHOLD,
    minimum_history: int = MIN_HISTORY_FOR_RANKING,
    max_turnover_share: Decimal = DEFAULT_MAX_TURNOVER_SHARE,
) -> MEXCRankings:
    """Rank the full USDT-quoted perpetual universe by Q(asset close / BTC close).

    Research includes every current USDT-quoted perpetual with sufficient matched
    history. Only USDT-settled contracts enter the executable paper shortlist.
    BTC_USDT is the denominator and is never a candidate against itself.
    """
    if not nav.is_finite() or nav <= ZERO:
        raise ValueError("nav must be finite and positive")
    if minimum_history < 1 or max_turnover_share <= ZERO:
        raise ValueError("Invalid history or turnover policy")

    benchmark_rows = histories.get(int(benchmark_instrument_id), ())
    observations: list[tuple[str, Any]] = []
    eligible_for_execution: set[str] = set()
    instruments_by_key: dict[str, dict[str, Any]] = {}
    excluded: list[str] = []

    for instrument in instruments:
        instrument_id = int(instrument["instrument_id"])
        symbol = str(instrument["symbol"])
        if instrument_id == int(benchmark_instrument_id):
            excluded.append(f"{symbol}:BTC_BENCHMARK_NOT_A_CANDIDATE")
            continue
        if str(instrument.get("quote_asset", "")).upper() != "USDT":
            excluded.append(f"{symbol}:NON_USDT_QUOTE_NOT_COMPARABLE")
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

        if not instrument.get(
            "usdt_account_eligible",
            str(instrument.get("settlement_asset", "")).upper() == "USDT",
        ):
            excluded.append(f"{symbol}:NON_USDT_SETTLEMENT_RESEARCH_ONLY")
            continue

        turnover_values: list[Decimal] = []
        eligible_rows = sorted(
            (
                row for row in rows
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
    if quantity > maximum:
        quantity = floor_to_step(maximum, step)
    if quantity < minimum:
        return ZERO
    return quantity
