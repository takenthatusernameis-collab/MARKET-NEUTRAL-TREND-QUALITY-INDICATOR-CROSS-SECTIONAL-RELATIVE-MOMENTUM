from __future__ import annotations

from datetime import UTC, datetime
from trend_quality.weekly_simulations import (
    aggregate_daily_to_weekly,
    latest_completed_week_bar_ms,
    update_daily_equity_from_snapshot,
)


def midnight(value: str) -> int:
    return int(datetime.fromisoformat(value).replace(tzinfo=UTC).timestamp() * 1000)


def candle(instrument_id: int, stamp: int, close: int) -> dict[str, object]:
    return {
        "instrument_id": instrument_id,
        "symbol": "TEST_USDT",
        "timestamp_ms": stamp,
        "open": str(close - 1),
        "high": str(close + 1),
        "low": str(close - 2),
        "close": str(close),
        "volume": "10",
        "volume_contracts": "100",
        "turnover_quote": "1000",
        "turnover_usdt": "1000",
    }


def test_week_cutoff_is_latest_completed_sunday_even_when_delayed() -> None:
    monday = midnight("2026-12-07T00:01:00")
    tuesday = midnight("2026-12-08T11:00:00")
    sunday_before_close = midnight("2026-12-06T23:59:00")
    expected = midnight("2026-12-06T00:00:00")
    assert latest_completed_week_bar_ms(monday) == expected
    assert latest_completed_week_bar_ms(tuesday) == expected
    assert latest_completed_week_bar_ms(sunday_before_close) == midnight("2026-11-29T00:00:00")


def test_weekly_aggregation_uses_complete_monday_to_sunday_ohlcv() -> None:
    monday = midnight("2026-11-30T00:00:00")
    rows = [candle(7, monday + i * 86_400_000, 100 + i) for i in range(7)]
    result, diagnostics = aggregate_daily_to_weekly({7: rows}, cutoff_ms=rows[-1]["timestamp_ms"])
    weekly = result[7][0]
    assert weekly["timestamp_ms"] == rows[-1]["timestamp_ms"]
    assert weekly["open"] == "99"
    assert weekly["high"] == "107"
    assert weekly["low"] == "98"
    assert weekly["close"] == "106"
    assert weekly["volume"] == "70"
    assert weekly["turnover_usdt"] == "7000"
    assert diagnostics["complete_week_bars"] == 1


def test_partial_or_gapped_weeks_are_never_emitted() -> None:
    monday = midnight("2026-11-30T00:00:00")
    full = [candle(7, monday + i * 86_400_000, 100 + i) for i in range(7)]
    gap = [row for i, row in enumerate(full) if i != 3]
    partial, _ = aggregate_daily_to_weekly({7: full[:6]}, cutoff_ms=full[-1]["timestamp_ms"])
    missing, diagnostics = aggregate_daily_to_weekly({7: gap}, cutoff_ms=full[-1]["timestamp_ms"])
    assert partial == {}
    assert missing == {}
    assert diagnostics["incomplete_weeks"] == 1


def test_cutoff_excludes_a_week_before_its_sunday_bar_is_available() -> None:
    monday = midnight("2026-11-30T00:00:00")
    rows = [candle(7, monday + i * 86_400_000, 100 + i) for i in range(7)]
    result, _ = aggregate_daily_to_weekly({7: rows}, cutoff_ms=rows[-1]["timestamp_ms"] - 1)
    assert result == {}


def test_daily_equity_is_derived_from_latest_snapshot_per_utc_day() -> None:
    state = {"equity_curve": [], "daily_equity": []}
    state["equity_curve"].append({"timestamp_ms": midnight("2026-12-07T10:00:00"), "nav": "101"})
    update_daily_equity_from_snapshot(state)
    state["equity_curve"].append({"timestamp_ms": midnight("2026-12-07T10:05:00"), "nav": "102"})
    update_daily_equity_from_snapshot(state)
    assert len(state["daily_equity"]) == 1
    assert state["daily_equity"][0]["nav"] == "102"
    state["equity_curve"].append({"timestamp_ms": midnight("2026-12-08T00:00:00"), "nav": "103"})
    update_daily_equity_from_snapshot(state)
    assert len(state["daily_equity"]) == 2



def test_equal_and_inverse_sizing_keep_two_nav_gross_exposure() -> None:
    from decimal import Decimal
    from trend_quality.weekly_simulations import notional_fractions

    assert notional_fractions("equal", Decimal("0.6"), Decimal("0.4")) == (
        Decimal("1"), Decimal("1")
    )
    long, short = notional_fractions("inverse", Decimal("0.6"), Decimal("0.4"))
    assert long == Decimal("1.2")
    assert short == Decimal("0.8")
    assert long + short == Decimal("2")


def test_inverse_volatility_weights_preserve_exact_equal_gross_target() -> None:
    from decimal import Decimal
    from trend_quality.weekly_simulations import notional_fractions

    for long_weight, short_weight in (
        (Decimal("0.3333333333333333333333333333"), Decimal("0.6666666666666666666666666667")),
        (Decimal("0.91"), Decimal("0.09")),
        (Decimal("0.5"), Decimal("0.5")),
    ):
        long_fraction, short_fraction = notional_fractions(
            "inverse", long_weight, short_weight
        )
        assert long_fraction + short_fraction == Decimal("2")
