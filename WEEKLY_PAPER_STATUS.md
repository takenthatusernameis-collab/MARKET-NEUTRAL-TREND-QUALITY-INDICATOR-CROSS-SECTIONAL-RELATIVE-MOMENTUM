# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-09T08:42:52.893000+00:00
- Latest completed daily bar: 2026-12-08T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-06T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: FIVE_MINUTE_WEEKLY_PORTFOLIO_SNAPSHOT
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 104.15303800 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 100.88981496 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 82.37333808 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 99.09077072 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 100.6327130000000000000000000 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 100.2898610000000000000000000 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 84.7959240 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 87.9401286 | 2026-12-06 | WITHIN_DAILY_LIMIT |

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 104.15303800 USDT
- ROI: 4.15303800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 4.17294000 USDT
- Fees paid: 0.01990200 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.452920328635974881445475780%
- Gross exposure / NAV: 1.879084698422335025887579007x
- Net exposure / NAV: 0.03535777804196167566422786439x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 0.75 | 132.68 | 132.93 | 2x |
| short | SNDKSTOCK_USDT | 1.104 | 90.58 | 86.97 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.93281800 |
| 2026-12-08T16:53:12.515000+00:00 | 103.74773800 |
| 2026-12-09T08:42:52.893000+00:00 | 104.15303800 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 100.88981496 USDT
- ROI: 0.8898149600%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 0.92670000 USDT
- Fees paid: 0.03688504 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -0.6943367114864826916972448700%
- Gross exposure / NAV: 1.969355381202495170083321164x
- Net exposure / NAV: 1.693505930878555355019158418x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 1.39 | 132.68 | 132.93 | 2x |
| short | SNDKSTOCK_USDT | 0.160 | 90.59 | 86.97 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.00911496 |
| 2026-12-08T16:53:12.515000+00:00 | 101.45891496 |
| 2026-12-09T08:42:52.893000+00:00 | 100.88981496 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 82.37333808 USDT
- ROI: -17.6266619200%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -17.58764000 USDT
- Fees paid: 0.03902192 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -17.73253856333372990561908243%
- Gross exposure / NAV: 2.642270971083123064811943821x
- Net exposure / NAV: -0.2427372796350806814359464890x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.28 | 348.41 | 352.96 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006736 | 0.008007 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.12869808 |
| 2026-12-08T16:53:12.515000+00:00 | 95.13909808 |
| 2026-12-09T08:42:52.893000+00:00 | 82.37333808 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 99.09077072 USDT
- ROI: -0.9092292800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.83676000 USDT
- Fees paid: 0.07246928 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -1.553473900264268518485446060%
- Gross exposure / NAV: 2.055052842160394491278208518x
- Net exposure / NAV: 1.649413248200841120675461429x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.52 | 348.41 | 352.96 | 2x |
| short | ESPORTS_USDT | 2510 | 0.006731 | 0.008007 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.90081072 |
| 2026-12-08T16:53:12.515000+00:00 | 100.65441072 |
| 2026-12-09T08:42:52.893000+00:00 | 99.09077072 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 100.6327130000000000000000000 USDT
- ROI: 0.6327130000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 0.6527000000000000000000000 USDT
- Fees paid: 0.0199870 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.20528700000000000000000000%
- Gross exposure / NAV: 2.002658916688452988443231179x
- Net exposure / NAV: 0.007025548441688141707955344501x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 7.9 | 12.65 | 12.8 | 2x |
| short | CYS_USDT | 2700 | 0.03699285185185185185185185185 | 0.03719 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.98771300000000000000000000 |
| 2026-12-08T16:53:12.515000+00:00 | 96.79471300000000000000000000 |
| 2026-12-09T08:42:52.893000+00:00 | 100.6327130000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 100.2898610000000000000000000 USDT
- ROI: 0.2898610000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 0.3058000000000000000000000 USDT
- Fees paid: 0.0159390 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.781138999999999999999999990%
- Gross exposure / NAV: 2.009250965060166949478571917x
- Net exposure / NAV: -0.4011123317839676734620262361x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 6.3 | 12.65 | 12.8 | 2x |
| short | CYS_USDT | 3250 | 0.03699332307692307692307692308 | 0.03719 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.99486100000000000000000001 |
| 2026-12-08T16:53:12.515000+00:00 | 97.33886100000000000000000001 |
| 2026-12-09T08:42:52.893000+00:00 | 100.2898610000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 84.7959240 USDT
- ROI: -15.20407600%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -15.1848400 USDT
- Fees paid: 0.0192360 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -15.35001595848693019287028392%
- Gross exposure / NAV: 2.575405393306404680489123510x
- Net exposure / NAV: -0.2271793158359828710634723433x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 20 | 4.809 | 4.978 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006756 | 0.008007 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.9304840 |
| 2026-12-08T16:53:12.515000+00:00 | 94.1344840 |
| 2026-12-09T08:42:52.893000+00:00 | 84.7959240 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 87.9401286 USDT
- ROI: -12.059871400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -12.0377500 USDT
- Fees paid: 0.0221214 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.17678921099844672185744529%
- Gross exposure / NAV: 2.462848911503638624426573786x
- Net exposure / NAV: 0.1410590386605370508862321586x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 23 | 4.809 | 4.978 | 2x |
| short | ESPORTS_USDT | 12750 | 0.006758 | 0.008007 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.8031286 |
| 2026-12-08T16:53:12.515000+00:00 | 94.8641286 |
| 2026-12-09T08:42:52.893000+00:00 | 87.9401286 |

![BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_weekly_q_inverse_equity_curve.svg)


## Weekly signal semantics

- Daily-Q accounts use daily observations through the completed Sunday cutoff and make decisions weekly.
- Weekly-Q accounts use only complete Monday-Sunday UTC bars derived from stored daily OHLCV.
- The weekly signal history is never mixed with the daily turnover, ATR or volatility histories.
- Weekly decisions are idempotent by the Sunday bar timestamp.
- A delayed invocation reuses the same completed-week cutoff; it never includes later daily observations.
- Five-minute invocations monitor positions, funding, emergency drawdown and daily equity; they do not create new signals.
- The 30-observation inverse-volatility estimator remains daily for both signal timeframes.

No exchange orders were submitted. All entries, exits, fees and slippage are simulated.
