# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-06T17:48:27.960000+00:00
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
- NAV: 83.83006745600000000000000002 USDT
- ROI: -16.16993254399999999999999998%
- Realized gross P&L: -12.34340999999999999999999997 USDT
- Unrealized P&L: -3.51580000000000000000000001 USDT
- Fees paid: 0.310722544 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 2.197722196713008451953976678x
- Net exposure / NAV: -0.04073478769168748025204976878x
- Open positions: 2; closed trades: 12
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | DODO_USDT | 2510 | 0.03472 | 2x |
| short | CYS_USDT | 2700 | 0.03223933333333333333333333333 | 2x |

- Inverse-volatility weights (long / short): 0.6264618462813622549677621230 / 0.3735381537186377450322378770
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.1496146026735652616098010778
- Inverse-volatility base pair volatility: 0.1370770404220058188057251650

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

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Unlevered

- Account: mexc-btc-relative-inverse-volatility-100usdt-v2
- Strategy: btc-relative-q-inverse-volatility-unlevered-v2
- Initial capital: 100 USDT
- NAV: 114.9050475540000000000000000 USDT
- ROI: 14.9050475540000000000000000%
- Realized gross P&L: 16.48154000000000000000000001 USDT
- Unrealized P&L: -1.2899000000000000000000000 USDT
- Fees paid: 0.286592446 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 2.126984890591014427874330071x
- Net exposure / NAV: 0.4999458354777924345246818556x
- Open positions: 2; closed trades: 6
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | DODO_USDT | 4190 | 0.03471 | 2x |
| short | CYS_USDT | 2690 | 0.03223 | 2x |

- Inverse-volatility weights (long / short): 0.6264618462813622549677621230 / 0.3735381537186377450322378770
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.1496146026735652616098010778
- Inverse-volatility base pair volatility: 0.1370770404220058188057251650

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-30T23:59:59.999000+00:00 | 100 |
| 2026-12-01T00:00:00+00:00 | 99.923786560 |
| 2026-12-02T00:00:00+00:00 | 99.729118468 |
| 2026-12-03T00:00:00+00:00 | 100.5579595340000000000000000 |
| 2026-12-05T00:00:00+00:00 | 116.0154475540000000000000000 |

![BTC-relative Q — Inverse Volatility, Unlevered equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book reallocates the same total gross exposure toward the quieter leg using trailing 30-completed-day volatility. It keeps the equal book's 2x per-leg leverage ceiling and applies no volatility-matching leverage overlay. The chart is a sizing comparison, not a leveraged risk-matched alternative.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with no leverage overlay. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
