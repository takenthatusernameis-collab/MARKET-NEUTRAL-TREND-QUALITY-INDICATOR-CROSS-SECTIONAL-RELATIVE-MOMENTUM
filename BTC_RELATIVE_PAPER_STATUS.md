# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2027-01-01T20:25:08.930000+00:00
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
- NAV: 83.80706301780000000000000007 USDT
- ROI: -16.19293698219999999999999993%
- Realized gross P&L: -14.96387499999999999999999993 USDT
- Unrealized P&L: -0.00320000000000000000000000 USDT
- Fees paid: 1.2384576334 USDT
- Confirmed funding: 0.012595651200 USDT
- Gross exposure / NAV: 1.942357411635174926400820014x
- Net exposure / NAV: -0.05745661316131878151759745697x
- Open positions: 2; closed trades: 54
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | APPSTOCK_USDT | 0.16 | 493.67 | 2x |
| short | SNDKSTOCK_USDT | 0.993 | 84.39 | 2x |

- Inverse-volatility weights (long / short): 0.6855714931158786031604203441 / 0.3144285068841213968395796559
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.07270135038993998732047790550
- Inverse-volatility base pair volatility: 0.05842114129023285552952172158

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
| 2026-12-08T00:00:00+00:00 | 75.88867935600000000000000003 |
| 2026-12-09T00:00:00+00:00 | 81.91268399600000000000000003 |
| 2026-12-10T00:00:00+00:00 | 71.15521659600000000000000002 |
| 2026-12-16T00:00:00+00:00 | 71.69708514400000000000000002 |
| 2026-12-17T00:00:00+00:00 | 74.32993555980000000000000001 |
| 2026-12-18T00:00:00+00:00 | 73.63248414620000000000000001 |
| 2026-12-19T00:00:00+00:00 | 74.48874116520000000000000002 |
| 2026-12-20T00:00:00+00:00 | 79.33612855540000000000000003 |
| 2026-12-21T00:00:00+00:00 | 84.14283294340000000000000003 |
| 2026-12-22T00:00:00+00:00 | 88.13245705000000000000000007 |
| 2026-12-23T00:00:00+00:00 | 86.63589505480000000000000007 |
| 2026-12-24T00:00:00+00:00 | 82.59816183320000000000000007 |
| 2026-12-25T00:00:00+00:00 | 87.12499122660000000000000007 |
| 2026-12-26T00:00:00+00:00 | 86.41317143780000000000000007 |
| 2026-12-27T00:00:00+00:00 | 87.23391043780000000000000007 |
| 2026-12-28T00:00:00+00:00 | 88.18463861780000000000000007 |
| 2026-12-29T00:00:00+00:00 | 88.59534125780000000000000007 |
| 2026-12-30T00:00:00+00:00 | 89.27918189780000000000000007 |
| 2026-12-31T00:00:00+00:00 | 83.80706301780000000000000007 |

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Unlevered

- Account: mexc-btc-relative-inverse-volatility-100usdt-v2
- Strategy: btc-relative-q-inverse-volatility-unlevered-v2
- Initial capital: 100 USDT
- NAV: 106.0719279228549999999999998 USDT
- ROI: 6.071927922854999999999999800%
- Realized gross P&L: 7.77886899999999999999999989 USDT
- Unrealized P&L: -0.0058000000000000000000000 USDT
- Fees paid: 1.7147285166 USDT
- Confirmed funding: 0.013587439455 USDT
- Gross exposure / NAV: 1.978153919787379410526010096x
- Net exposure / NAV: 0.7211182213604212528959565786x
- Open positions: 2; closed trades: 48
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | APPSTOCK_USDT | 0.29 | 493.67 | 2x |
| short | SNDKSTOCK_USDT | 0.790 | 84.39 | 2x |

- Inverse-volatility weights (long / short): 0.6855714931158786031604203441 / 0.3144285068841213968395796559
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.07270135038993998732047790550
- Inverse-volatility base pair volatility: 0.05842114129023285552952172158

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
| 2026-12-08T00:00:00+00:00 | 105.5714686140000000000000000 |
| 2026-12-09T00:00:00+00:00 | 114.8758904940000000000000000 |
| 2026-12-10T00:00:00+00:00 | 98.83596161400000000000000001 |
| 2026-12-16T00:00:00+00:00 | 101.4721446338000000000000000 |
| 2026-12-17T00:00:00+00:00 | 102.6729783922000000000000000 |
| 2026-12-18T00:00:00+00:00 | 106.0076169436000000000000000 |
| 2026-12-19T00:00:00+00:00 | 106.4431917500000000000000000 |
| 2026-12-20T00:00:00+00:00 | 107.7115476040000000000000000 |
| 2026-12-21T00:00:00+00:00 | 112.2499173800000000000000000 |
| 2026-12-22T00:00:00+00:00 | 115.7092584867999999999999999 |
| 2026-12-23T00:00:00+00:00 | 114.4344023177999999999999999 |
| 2026-12-24T00:00:00+00:00 | 113.9299389057999999999999998 |
| 2026-12-25T00:00:00+00:00 | 115.0200408143999999999999998 |
| 2026-12-26T00:00:00+00:00 | 111.3340452628549999999999998 |
| 2026-12-27T00:00:00+00:00 | 111.6211886628549999999999998 |
| 2026-12-28T00:00:00+00:00 | 114.4300440028549999999999998 |
| 2026-12-29T00:00:00+00:00 | 113.6307141428549999999999998 |
| 2026-12-30T00:00:00+00:00 | 114.3178535028549999999999998 |
| 2026-12-31T00:00:00+00:00 | 106.0719279228549999999999998 |

![BTC-relative Q — Inverse Volatility, Unlevered equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book reallocates the same total gross exposure toward the quieter leg using trailing 30-completed-day volatility. It keeps the equal book's 2x per-leg leverage ceiling and applies no volatility-matching leverage overlay. The chart is a sizing comparison, not a leveraged risk-matched alternative.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with no leverage overlay. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
