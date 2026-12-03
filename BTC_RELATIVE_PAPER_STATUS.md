# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-03T22:58:13.557000+00:00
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
- NAV: 83.33678619600000000000000003 USDT
- ROI: -16.66321380399999999999999997%
- Realized gross P&L: -22.18422999999999999999999997 USDT
- Unrealized P&L: 5.76845000000000000000000000 USDT
- Fees paid: 0.247433804 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.787731646497677475664290854x
- Net exposure / NAV: 0.06929556878301100451041924168x
- Open positions: 2; closed trades: 8
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | TLT_USDT | 0.967 | 80.26 | 2x |
| short | UAI_USDT | 2699 | 0.02875324194145979992589848092 | 2x |

- Inverse-volatility weights (long / short): 0.9647603573713862995653593495 / 0.0352396426286137004346406505
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.1713383342343364177503346710
- Inverse-volatility base pair volatility: 0.01724714180449470416983015250

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.86610532 |
| 2026-11-30T00:00:00+00:00 | 91.93369600000000000000000003 |
| 2026-12-01T00:00:00+00:00 | 77.83772220000000000000000003 |
| 2026-12-02T00:00:00+00:00 | 77.56539619600000000000000003 |

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Unlevered

- Account: mexc-btc-relative-inverse-volatility-100usdt-v2
- Strategy: btc-relative-q-inverse-volatility-unlevered-v2
- Initial capital: 100 USDT
- NAV: 99.788158468 USDT
- ROI: -0.21184153200%
- Realized gross P&L: 0.00845 USDT
- Unrealized P&L: -0.029680000 USDT
- Fees paid: 0.190611532 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.990229532732456878111831476x
- Net exposure / NAV: 1.860488286889627542134351355x
- Open positions: 2; closed trades: 2
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | TLT_USDT | 2.401 | 80.26 | 2x |
| short | UAI_USDT | 244 | 0.02877 | 2x |

- Inverse-volatility weights (long / short): 0.9647603573713862995653593495 / 0.0352396426286137004346406505
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.1713383342343364177503346710
- Inverse-volatility base pair volatility: 0.01724714180449470416983015250

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-30T23:59:59.999000+00:00 | 100 |
| 2026-12-01T00:00:00+00:00 | 99.923786560 |
| 2026-12-02T00:00:00+00:00 | 99.729118468 |

![BTC-relative Q — Inverse Volatility, Unlevered equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book reallocates the same total gross exposure toward the quieter leg using trailing 30-completed-day volatility. It keeps the equal book's 2x per-leg leverage ceiling and applies no volatility-matching leverage overlay. The chart is a sizing comparison, not a leveraged risk-matched alternative.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with no leverage overlay. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
