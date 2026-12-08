# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-08T16:53:49.037000+00:00
- BTC relative benchmarks by quote currency: {'USD': 'BTC_USD', 'USD1': 'BTC_USD1', 'USDC': 'BTC_USDC', 'USDT': 'BTC_USDT'}
- Signal: Q calculated from each asset's synchronized daily close divided by the BTC perpetual close in the same quote currency
- Research universe: all active cross-margin perpetuals with a matching BTC quote-currency benchmark and sufficient matched history
- Execution universe: existing USDT quote-and-settlement contracts that pass the turnover and simulated-fill gates
- Decision cadence: completed UTC daily candle; five-minute snapshots between decisions
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## BTC-relative Q — Equal Exposure

- Account: mexc-btc-relative-equal-exposure-100usdt-v1
- Strategy: btc-relative-q-equal-exposure-v1
- Initial capital: 100 USDT
- NAV: 74.47593041600000000000000003 USDT
- ROI: -25.52406958399999999999999997%
- Realized gross P&L: -24.44390999999999999999999997 USDT
- Unrealized P&L: -0.70430000000000000000000000 USDT
- Fees paid: 0.375859584 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 2.006477786384208171206044701x
- Net exposure / NAV: -0.008208020988599447751006663970x
- Open positions: 2; closed trades: 16
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | DODO_USDT | 2150 | 0.0349 | 2x |
| short | CYS_USDT | 2020 | 0.0371 | 2x |

- Inverse-volatility weights (long / short): 0.6252768729889572987036081176 / 0.3747231270110427012963918824
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.1521506581621485566734431628
- Inverse-volatility base pair volatility: 0.1394701835115919504589068497

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.86610532 |
| 2026-11-30T00:00:00+00:00 | 91.93369600000000000000000003 |
| 2026-12-01T00:00:00+00:00 | 77.83772220000000000000000003 |
| 2026-12-02T00:00:00+00:00 | 77.56539619600000000000000003 |
| 2026-12-03T00:00:00+00:00 | 81.88616189600000000000000003 |
| 2026-12-05T00:00:00+00:00 | 87.21666745600000000000000002 |
| 2026-12-06T00:00:00+00:00 | 81.41568943600000000000000002 |
| 2026-12-07T00:00:00+00:00 | 74.95413041600000000000000003 |

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Unlevered

- Account: mexc-btc-relative-inverse-volatility-100usdt-v2
- Strategy: btc-relative-q-inverse-volatility-unlevered-v2
- Initial capital: 100 USDT
- NAV: 103.2680427740000000000000000 USDT
- ROI: 3.2680427740000000000000000%
- Realized gross P&L: 4.714140000000000000000000021 USDT
- Unrealized P&L: -1.0472000000000000000000000 USDT
- Fees paid: 0.398897226 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 2.008708545527178541469429709x
- Net exposure / NAV: 0.4981928447369878299190704094x
- Open positions: 2; closed trades: 10
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | DODO_USDT | 3740 | 0.03489 | 2x |
| short | CYS_USDT | 2100 | 0.03714 | 2x |

- Inverse-volatility weights (long / short): 0.6252768729889572987036081176 / 0.3747231270110427012963918824
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.1521506581621485566734431628
- Inverse-volatility base pair volatility: 0.1394701835115919504589068497

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-30T23:59:59.999000+00:00 | 100 |
| 2026-12-01T00:00:00+00:00 | 99.923786560 |
| 2026-12-02T00:00:00+00:00 | 99.729118468 |
| 2026-12-03T00:00:00+00:00 | 100.5579595340000000000000000 |
| 2026-12-05T00:00:00+00:00 | 116.0154475540000000000000000 |
| 2026-12-06T00:00:00+00:00 | 113.3514390940000000000000000 |
| 2026-12-07T00:00:00+00:00 | 104.1564427740000000000000000 |

![BTC-relative Q — Inverse Volatility, Unlevered equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book reallocates the same total gross exposure toward the quieter leg using trailing 30-completed-day volatility. It keeps the equal book's 2x per-leg leverage ceiling and applies no volatility-matching leverage overlay. The chart is a sizing comparison, not a leveraged risk-matched alternative.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with no leverage overlay. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
