"""Weekly signal utilities derived only from complete stored UTC daily candles.

Weekly bars are Monday through Sunday UTC. Their timestamp is the Sunday daily-bar
open timestamp, which uniquely identifies the completed week's final close.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import UTC, datetime, timedelta
from decimal import Decimal, InvalidOperation
from typing import Any

DAY_MS = 86_400_000


def latest_completed_week_bar_ms(server_ms: int) -> int:
    """Return the Sunday 00:00 UTC daily-bar timestamp for the latest closed week."""
    if isinstance(server_ms, bool) or not isinstance(server_ms, int) or server_ms <= 0:
        raise ValueError("server_ms must be a positive integer")
    now = datetime.fromtimestamp(server_ms / 1000, tz=UTC)
    today = now.replace(hour=0, minute=0, second=0, microsecond=0)
    monday = today - timedelta(days=today.weekday())
    sunday_bar = monday - timedelta(days=1)
    return int(sunday_bar.timestamp() * 1000)


def history_through(
    histories: dict[int, list[dict[str, Any]]],
    cutoff_ms: int,
) -> dict[int, list[dict[str, Any]]]:
    """Return sorted history prefixes that cannot contain observations after cutoff."""
    if cutoff_ms <= 0:
        raise ValueError("cutoff_ms must be positive")
    return {
        int(instrument_id): sorted(
            (
                dict(row) for row in rows
                if 0 < int(row.get("timestamp_ms", 0)) <= cutoff_ms
            ),
            key=lambda row: int(row["timestamp_ms"]),
        )
        for instrument_id, rows in histories.items()
    }


def _decimal_total(rows: list[dict[str, Any]], field: str) -> str | None:
    values: list[Decimal] = []
    for row in rows:
        raw = row.get(field)
        if raw is None:
            return None
        try:
            value = Decimal(str(raw))
        except (InvalidOperation, TypeError, ValueError):
            return None
        if not value.is_finite() or value < 0:
            return None
        values.append(value)
    return str(sum(values, Decimal("0")))


def aggregate_daily_to_weekly(
    histories: dict[int, list[dict[str, Any]]],
    *,
    cutoff_ms: int,
) -> tuple[dict[int, list[dict[str, Any]]], dict[str, int]]:
    """Aggregate only complete Monday-Sunday UTC weeks; reject partial/missing weeks.

    A valid week requires exactly one completed daily candle at each UTC midnight
    from Monday through Sunday. The weekly timestamp is Sunday's daily timestamp.
    """
    if cutoff_ms <= 0:
        raise ValueError("cutoff_ms must be positive")

    result: dict[int, list[dict[str, Any]]] = {}
    diagnostics = {
        "instruments_seen": 0,
        "complete_week_bars": 0,
        "incomplete_weeks": 0,
        "invalid_ohlc_weeks": 0,
    }

    for raw_id, raw_rows in histories.items():
        instrument_id = int(raw_id)
        diagnostics["instruments_seen"] += 1
        by_stamp: dict[int, dict[str, Any]] = {}
        for raw in raw_rows:
            stamp = int(raw.get("timestamp_ms", 0))
            if stamp <= 0 or stamp > cutoff_ms or stamp % DAY_MS != 0:
                continue
            by_stamp[stamp] = dict(raw)

        grouped: dict[int, dict[int, dict[str, Any]]] = defaultdict(dict)
        for stamp, row in by_stamp.items():
            dt = datetime.fromtimestamp(stamp / 1000, tz=UTC)
            day = dt.replace(hour=0, minute=0, second=0, microsecond=0)
            monday = day - timedelta(days=day.weekday())
            monday_ms = int(monday.timestamp() * 1000)
            grouped[monday_ms][stamp] = row

        weekly: list[dict[str, Any]] = []
        for monday_ms, day_rows in sorted(grouped.items()):
            expected = [monday_ms + index * DAY_MS for index in range(7)]
            if any(stamp not in day_rows for stamp in expected):
                diagnostics["incomplete_weeks"] += 1
                continue
            rows = [day_rows[stamp] for stamp in expected]
            try:
                opens = [Decimal(str(row["open"])) for row in rows]
                highs = [Decimal(str(row["high"])) for row in rows]
                lows = [Decimal(str(row["low"])) for row in rows]
                closes = [Decimal(str(row["close"])) for row in rows]
            except (KeyError, InvalidOperation, TypeError, ValueError):
                diagnostics["invalid_ohlc_weeks"] += 1
                continue
            if (
                any(not value.is_finite() or value <= 0
                    for value in opens + highs + lows + closes)
                or any(high < max(open_price, low, close)
                       for high, open_price, low, close
                       in zip(highs, opens, lows, closes, strict=True))
                or any(low > min(open_price, high, close)
                       for low, open_price, high, close
                       in zip(lows, opens, highs, closes, strict=True))
            ):
                diagnostics["invalid_ohlc_weeks"] += 1
                continue

            sunday_ms = expected[-1]
            weekly.append({
                "instrument_id": instrument_id,
                "symbol": str(rows[-1].get("symbol", rows[0].get("symbol", ""))),
                "category": str(rows[-1].get("category", "unclassified")),
                "quote_asset": str(rows[-1].get("quote_asset", "")),
                "settlement_asset": str(rows[-1].get("settlement_asset", "")),
                "timestamp_ms": sunday_ms,
                "open": str(opens[0]),
                "high": str(max(highs)),
                "low": str(min(lows)),
                "close": str(closes[-1]),
                "volume": _decimal_total(rows, "volume"),
                "volume_contracts": _decimal_total(rows, "volume_contracts"),
                "turnover_quote": _decimal_total(rows, "turnover_quote"),
                "turnover_quote_asset": str(rows[-1].get("turnover_quote_asset", "")),
                "turnover_usdt": _decimal_total(rows, "turnover_usdt"),
            })
            diagnostics["complete_week_bars"] += 1
        if weekly:
            result[instrument_id] = weekly

    return result, diagnostics


def update_daily_equity_from_snapshot(state: dict[str, Any]) -> None:
    """Maintain one daily NAV point per UTC date, sourced from five-minute snapshots."""
    curve = state.get("equity_curve", [])
    if not curve:
        return
    snapshot = curve[-1]
    stamp = int(snapshot["timestamp_ms"])
    if stamp <= 0:
        raise ValueError("Snapshot timestamp must be positive")
    day = datetime.fromtimestamp(stamp / 1000, tz=UTC).date()
    daily = state.setdefault("daily_equity", [])
    point = {"timestamp_ms": stamp, "nav": str(snapshot["nav"])}
    if daily:
        prior_stamp = int(daily[-1]["timestamp_ms"])
        prior_day = datetime.fromtimestamp(prior_stamp / 1000, tz=UTC).date()
        if day < prior_day or stamp < prior_stamp:
            raise ValueError("Daily equity snapshots cannot move backwards")
        if day == prior_day:
            daily[-1] = point
            return
    daily.append(point)


def notional_fractions(
    sizing_mode: str,
    long_weight: Decimal,
    short_weight: Decimal,
) -> tuple[Decimal, Decimal]:
    """Return NAV notional fractions with identical 2x gross exposure."""
    if sizing_mode == "equal":
        return Decimal("1"), Decimal("1")
    if sizing_mode != "inverse":
        raise ValueError("sizing_mode must be equal or inverse")
    if (
        not long_weight.is_finite()
        or not short_weight.is_finite()
        or long_weight <= 0
        or short_weight <= 0
    ):
        raise ValueError("inverse-volatility weights must be finite and positive")
    total = long_weight + short_weight
    long_fraction = Decimal("2") * long_weight / total
    return long_fraction, Decimal("2") - long_fraction
