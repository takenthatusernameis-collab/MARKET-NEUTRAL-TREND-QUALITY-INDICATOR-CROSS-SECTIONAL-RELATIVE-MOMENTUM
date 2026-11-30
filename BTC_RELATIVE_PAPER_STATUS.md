# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2026-11-30T04:59:00.105000+00:00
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
- NAV: 99.86610532 USDT
- ROI: -0.1338946800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.11409000 USDT
- Fees paid: 0.01980468 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.992090903740872949865428876x
- Net exposure / NAV: -0.01053570675083977531447002864x
- Open positions: 2; closed trades: 0
- Last status: PAIR_REBUILT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | EBAYSTOCK_USDT | 0.87 | 113.82 | 2x |
| short | UAI_USDT | 3579 | 0.02793 | 2x |

- Inverse-volatility weights (long / short): 0.9158202272503332863483552625 / 0.0841797727496667136516447375
- Volatility-matching leverage multiplier: 4.171020084456505188919686729x
- Equal-exposure pair volatility: 0.1967543566687922185145736048
- Inverse-volatility base pair volatility: 0.04717175958993969339306929621

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.86610532 |

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Risk Matched

- Account: mexc-btc-relative-inverse-volatility-100usdt-v1
- Strategy: btc-relative-q-inverse-volatility-risk-matched-v1
- Initial capital: 100 USDT
- NAV: 99.14340859999999999999999987 USDT
- ROI: -0.8565914000000000000000001300%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.70383000000000000000000013 USDT
- Fees paid: 0.15276140 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 8.405415264288179819550807749x
- Net exposure / NAV: 6.989018128230866575228885170x
- Open positions: 2; closed trades: 0
- Last status: PAIR_REBUILT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | EBAYSTOCK_USDT | 6.71 | 113.8311475409836065573770492 | 8.342040168913010377839373458x |
| short | UAI_USDT | 2513 | 0.02793 | 8.342040168913010377839373458x |

- Inverse-volatility weights (long / short): 0.9158202272503332863483552625 / 0.0841797727496667136516447375
- Volatility-matching leverage multiplier: 4.171020084456505188919686729x
- Equal-exposure pair volatility: 0.1967543566687922185145736048
- Inverse-volatility base pair volatility: 0.04717175958993969339306929621

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.14340859999999999999999987 |

![BTC-relative Q — Inverse Volatility, Risk Matched equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book allocates total gross exposure using the quieter leg's larger weight, then applies the existing multiplier max(1, equal-pair volatility / inverse-volatility base-pair volatility). This matches the equal book's trailing 30-day pair volatility when the inverse-weighted base volatility is lower; otherwise that candidate pair is rejected because an increase-only overlay cannot reduce excess risk.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with a 1x overlay and is not a measured risk match. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
