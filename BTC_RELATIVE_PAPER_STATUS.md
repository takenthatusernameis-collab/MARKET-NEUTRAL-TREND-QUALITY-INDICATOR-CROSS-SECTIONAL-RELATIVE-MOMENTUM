# BTC-relative paper generation transition — 2026-12-02

**Inverse-volatility v1 is archived.** Its historical report below shows the former volatility-matching overlay (about 108x per leg); those positions and results are retained in the immutable event chain and are not carried forward.

**Current inverse-volatility generation:** `mexc-btc-relative-inverse-volatility-100usdt-v2`, unlevered inverse-volatility allocation with the same 2x-per-leg ceiling as the equal-exposure book. The v2 account has not yet been initialized; the next successful paper cycle must create its fresh 100 USDT paper state. No live orders are used.

# BTC-relative Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-02T03:05:33.506000+00:00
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
- NAV: 87.07594948000000000000000003 USDT
- ROI: -12.92405051999999999999999997%
- Realized gross P&L: -12.79842999999999999999999997 USDT
- Unrealized P&L: -0.00080000000000000000000000 USDT
- Fees paid: 0.124820520 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 1.907950484515348405018620762x
- Net exposure / NAV: -0.06970236944007193844956509796x
- Open positions: 2; closed trades: 4
- Last status: PAIR_REBUILT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | USDC_USDT | 80 | 1.00043 | 2x |
| short | 1000RATS_USDT | 8100 | 0.01063 | 2x |

- Inverse-volatility weights (long / short): 0.9939146556472666237718951226 / 0.0060853443527333762281048774
- Volatility-matching leverage multiplier: 54.12082660591952886936890380x
- Equal-exposure pair volatility: 0.05347934749112054452669647355
- Inverse-volatility base pair volatility: 0.0009881472779514268946452991460

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.86610532 |
| 2026-11-30T00:00:00+00:00 | 91.93369600000000000000000003 |
| 2026-12-01T00:00:00+00:00 | 87.07594948000000000000000003 |

![BTC-relative Q — Equal Exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

## BTC-relative Q — Inverse Volatility, Risk Matched

- Account: mexc-btc-relative-inverse-volatility-100usdt-v1
- Strategy: btc-relative-q-inverse-volatility-risk-matched-v1
- Initial capital: 100 USDT
- NAV: 60.24478589999999999999999975 USDT
- ROI: -39.75521410000000000000000025%
- Realized gross P&L: -36.48803000000000000000000025 USDT
- Unrealized P&L: -0.06770000000000000000000000 USDT
- Fees paid: 3.199484100 USDT
- Confirmed funding: 0 USDT
- Gross exposure / NAV: 113.1102102563866859057092280x
- Net exposure / NAV: 111.7339251760873134748745124x
- Open positions: 2; closed trades: 4
- Last status: PAIR_REBUILT

| Side | Contract | Quantity | Entry | Leverage |
|---|---|---:|---:|---:|
| long | USDC_USDT | 6770 | 1.00043 | 108.2416532118390577387378076x |
| short | 1000RATS_USDT | 3900 | 0.01063 | 108.2416532118390577387378076x |

- Inverse-volatility weights (long / short): 0.9939146556472666237718951226 / 0.0060853443527333762281048774
- Volatility-matching leverage multiplier: 54.12082660591952886936890380x
- Equal-exposure pair volatility: 0.05347934749112054452669647355
- Inverse-volatility base pair volatility: 0.0009881472779514268946452991460

### Daily NAV

| UTC daily bar | NAV (USDT) |
|---|---:|
| 2026-11-28T23:59:59.999000+00:00 | 100 |
| 2026-11-29T00:00:00+00:00 | 99.14340859999999999999999987 |
| 2026-11-30T00:00:00+00:00 | 67.10734163999999999999999964 |
| 2026-12-01T00:00:00+00:00 | 60.24478589999999999999999975 |

![BTC-relative Q — Inverse Volatility, Risk Matched equity curve](btc_relative_inverse_volatility_equity_curve.svg)

## Strategy comparison

Both books share the same BTC-relative Q signal, decision timestamps and selected long/short pair. The equal-exposure book targets 1x NAV notional on each leg at 2x position leverage. The inverse-volatility book allocates total gross exposure using the quieter leg's larger weight, then applies the existing multiplier max(1, equal-pair volatility / inverse-volatility base-pair volatility). This matches the equal book's trailing 30-day pair volatility when the inverse-weighted base volatility is lower; otherwise that candidate pair is rejected because an increase-only overlay cannot reduce excess risk.

Risk estimates use only completed daily candles at or before the decision bar. The 30-observation fallback is 50/50 sizing with a 1x overlay and is not a measured risk match. The model does not assume liquidation capacity or nonlinear market impact beyond the existing public-depth simulated-fill gate.
