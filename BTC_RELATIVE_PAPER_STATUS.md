# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-01T13:15:46.483000+00:00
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
- NAV: 90.32972600000000000000000003 USDT
- ROI: -9.670273999999999999999999970%
- Realized gross P&L: -7.65852 USDT
- Unrealized P&L: -1.95449999999999999999999997 USDT
- Fees paid: 0.05725400 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 2.048952965937259679056261058x
- Net exposure / NAV: -0.02096939826873824459514025316x
- Open positions: 2; closed trades: 2
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | EBAYSTOCK_USDT | 0.84 | 109.5433333333333333333333333 | 2x |
| short | ANTHROPIC_USDT | 0.901 | 102.06 | 2x |

- Inverse-volatility weights (long / short): 0.9017685689302444311503737895 / 0.0982314310697555688496262105
- Volatility-matching leverage multiplier: 3.747514814876852555072800831x
- Equal-exposure pair volatility: 0.1742527233045732331343159612
- Inverse-volatility base pair volatility: 0.04649820798915223731860644793

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.86610532 |
| 2026-11-30T00:00:00+00:00 | 91.93369600000000000000000003 |

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Risk Matched

- Account: mexc-btc-relative-inverse-volatility-100usdt-v1
- Strategy: btc-relative-q-inverse-volatility-risk-matched-v1
- Initial capital: 100 USDT
- NAV: 64.60672163999999999999999964 USDT
- ROI: -35.39327836000000000000000036%
- Realized gross P&L: -32.01941000000000000000000043 USDT
- Unrealized P&L: -2.98283999999999999999999993 USDT
- Fees paid: 0.39102836 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 7.818445932214925493315899550x
- Net exposure / NAV: 6.257389784497351876466456196x
- Open positions: 2; closed trades: 2
- Last status: FIVE_MINUTE_PORTFOLIO_SNAPSHOT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | EBAYSTOCK_USDT | 4.17 | 109.5583453237410071942446043 | 7.495029629753705110145601662x |
| short | ANTHROPIC_USDT | 0.486 | 102.07 | 7.495029629753705110145601662x |

- Inverse-volatility weights (long / short): 0.9017685689302444311503737895 / 0.0982314310697555688496262105
- Volatility-matching leverage multiplier: 3.747514814876852555072800831x
- Equal-exposure pair volatility: 0.1742527233045732331343159612
- Inverse-volatility base pair volatility: 0.04649820798915223731860644793

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.14340859999999999999999987 |
| 2026-11-30T00:00:00+00:00 | 67.10734163999999999999999964 |

![BTC-relative Q — Inverse Volatility, Risk Matched equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book allocates total gross exposure using the quieter leg's larger weight, then applies the existing multiplier max(1, equal-pair volatility / inverse-volatility base-pair volatility). This matches the equal book's trailing 30-day pair volatility when the inverse-weighted base volatility is lower; otherwise that candidate pair is rejected because an increase-only overlay cannot reduce excess risk.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with a 1x overlay and is not a measured risk match. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
