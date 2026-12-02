# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-02T19:57:05.965000+00:00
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
- NAV: 77.72652220000000000000000003 USDT
- ROI: -22.27347779999999999999999997%
- Realized gross P&L: -21.95142999999999999999999997 USDT
- Unrealized P&L: -0.11815000000000000000000000 USDT
- Fees paid: 0.203897800 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.904238036267110893583760524x
- Net exposure / NAV: -0.1022585312584589047778082627x
- Open positions: 2; closed trades: 6
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | USDC_USDT | 70 | 1.00044 | 2x |
| short | ANTHROPIC_USDT | 0.695 | 112.03 | 2x |

- Inverse-volatility weights (long / short): 0.9981363058858932748201672801 / 0.0018636941141067251798327199
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.1752274888961791904673285411
- Inverse-volatility base pair volatility: 0.0009696429763756666500672435941

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.86610532 |
| 2026-11-30T00:00:00+00:00 | 91.93369600000000000000000003 |
| 2026-12-01T00:00:00+00:00 | 77.83772220000000000000000003 |

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Unlevered

- Account: mexc-btc-relative-inverse-volatility-100usdt-v2
- Strategy: btc-relative-q-inverse-volatility-unlevered-v2
- Initial capital: 100 USDT
- NAV: 99.923306560 USDT
- ROI: -0.0766934400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.000660000 USDT
- Fees paid: 0.076033440 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.905663518907475193142767833x
- Net exposure / NAV: 1.898926351942371111222762963x
- Open positions: 2; closed trades: 0
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | USDC_USDT | 190 | 1.00044 | 2x |
| short | ANTHROPIC_USDT | 0.003 | 111.98 | 2x |

- Inverse-volatility weights (long / short): 0.9981363058858932748201672801 / 0.0018636941141067251798327199
- Applied leverage overlay: 1.000x (disabled; same 2x per-leg cap as the equal book)
- Equal-exposure pair volatility: 0.1752274888961791904673285411
- Inverse-volatility base pair volatility: 0.0009696429763756666500672435941

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-30T23:59:59.999000+00:00 | 100 |
| 2026-12-01T00:00:00+00:00 | 99.923786560 |

![BTC-relative Q — Inverse Volatility, Unlevered equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book reallocates the same total gross exposure toward the quieter leg using trailing 30-completed-day volatility. It keeps the equal book's 2x per-leg leverage ceiling and applies no volatility-matching leverage overlay. The chart is a sizing comparison, not a leveraged risk-matched alternative.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with no leverage overlay. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
