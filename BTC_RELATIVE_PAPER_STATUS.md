# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-06T01:47:43.911000+00:00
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
- NAV: 87.00776189600000000000000003 USDT
- ROI: -12.99223810399999999999999997%
- Realized gross P&L: -17.59800999999999999999999997 USDT
- Unrealized P&L: 4.88520000000000000000000000 USDT
- Fees paid: 0.279428104 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.512313351506278124435069654x
- Net exposure / NAV: 0.05816722427648916340078800087x
- Open positions: 2; closed trades: 10
- Last status: DAILY_DECISION_BLOCKED_INCOMPLETE_BTC_OR_UNIVERSE_HISTORY

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | BITO_USDT | 5.9 | 13.92 | 2x |
| short | CYS_USDT | 1980 | 0.04139 | 2x |

- Inverse-volatility weights (long / short): 0.3825158862036429523811859353 / 0.6174841137963570476188140647
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.2079740564104354744492272372
- Inverse-volatility base pair volatility: 0.1907257209881001939367818789

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.86610532 |
| 2026-11-30T00:00:00+00:00 | 91.93369600000000000000000003 |
| 2026-12-01T00:00:00+00:00 | 77.83772220000000000000000003 |
| 2026-12-02T00:00:00+00:00 | 77.56539619600000000000000003 |
| 2026-12-03T00:00:00+00:00 | 81.88616189600000000000000003 |

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Unlevered

- Account: mexc-btc-relative-inverse-volatility-100usdt-v2
- Strategy: btc-relative-q-inverse-volatility-unlevered-v2
- Initial capital: 100 USDT
- NAV: 116.2629595340000000000000000 USDT
- ROI: 16.2629595340000000000000000%
- Realized gross P&L: 0.9597400000000000000000000016 USDT
- Unrealized P&L: 15.5478000000000000000000000 USDT
- Fees paid: 0.244580466 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.372234120303328764908025776x
- Net exposure / NAV: -0.2766143243635141850284700323x
- Open positions: 2; closed trades: 4
- Last status: DAILY_DECISION_BLOCKED_INCOMPLETE_BTC_OR_UNIVERSE_HISTORY

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | BITO_USDT | 5.5 | 13.92 | 2x |
| short | CYS_USDT | 3000 | 0.0414226 | 2x |

- Inverse-volatility weights (long / short): 0.3825158862036429523811859353 / 0.6174841137963570476188140647
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.2079740564104354744492272372
- Inverse-volatility base pair volatility: 0.1907257209881001939367818789

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-30T23:59:59.999000+00:00 | 100 |
| 2026-12-01T00:00:00+00:00 | 99.923786560 |
| 2026-12-02T00:00:00+00:00 | 99.729118468 |
| 2026-12-03T00:00:00+00:00 | 100.5579595340000000000000000 |

![BTC-relative Q — Inverse Volatility, Unlevered equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book reallocates the same total gross exposure toward the quieter leg using trailing 30-completed-day volatility. It keeps the equal book's 2x per-leg leverage ceiling and applies no volatility-matching leverage overlay. The chart is a sizing comparison, not a leveraged risk-matched alternative.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with no leverage overlay. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
