# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-11T12:56:58.060000+00:00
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
- NAV: 71.64101659600000000000000002 USDT
- ROI: -28.35898340399999999999999998%
- Realized gross P&L: -28.28920999999999999999999997 USDT
- Unrealized P&L: 0.39819999999999999999999999 USDT
- Fees paid: 0.467973404 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.969075910738490325149210142x
- Net exposure / NAV: 0.002504152069919351315844915093x
- Open positions: 2; closed trades: 22
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | BITO_USDT | 5.7 | 12.45 | 2x |
| short | CYS_USDT | 1880 | 0.03786372340425531914893617021 | 2x |

- Inverse-volatility weights (long / short): 0.3906160400208267461387024815 / 0.6093839599791732538612975185
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.2078799702472397773062042411
- Inverse-volatility base pair volatility: 0.1922803141674803199427970769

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

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Unlevered

- Account: mexc-btc-relative-inverse-volatility-100usdt-v2
- Strategy: btc-relative-q-inverse-volatility-unlevered-v2
- Initial capital: 100 USDT
- NAV: 99.82976161400000000000000001 USDT
- ROI: -0.1702383859999999999999999900%
- Realized gross P&L: -0.46565999999999999999999998 USDT
- Unrealized P&L: 0.84480000000000000000000001 USDT
- Fees paid: 0.549378386 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.963067895100703610901843017x
- Net exposure / NAV: -0.4240879604991741115508339793x
- Open positions: 2; closed trades: 16
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | BITO_USDT | 6.2 | 12.45 | 2x |
| short | CYS_USDT | 3180 | 0.03785264150943396226415094340 | 2x |

- Inverse-volatility weights (long / short): 0.3906160400208267461387024815 / 0.6093839599791732538612975185
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.2078799702472397773062042411
- Inverse-volatility base pair volatility: 0.1922803141674803199427970769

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

![BTC-relative Q — Inverse Volatility, Unlevered equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book reallocates the same total gross exposure toward the quieter leg using trailing 30-completed-day volatility. It keeps the equal book's 2x per-leg leverage ceiling and applies no volatility-matching leverage overlay. The chart is a sizing comparison, not a leveraged risk-matched alternative.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with no leverage overlay. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
