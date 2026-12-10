# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-10T06:11:54.206000+00:00
- Latest completed daily bar: 2026-12-09T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-06T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: FIVE_MINUTE_WEEKLY_PORTFOLIO_SNAPSHOT
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 99.99467800 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 99.95401496 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 78.75573808 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 96.12987072 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 104.5487130000000000000000000 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 104.5863610000000000000000000 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 84.9899240 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 88.8106286 | 2026-12-06 | WITHIN_DAILY_LIMIT |

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 99.99467800 USDT
- ROI: -0.00532200%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 0.01458000 USDT
- Fees paid: 0.01990200 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.992547965811616556014429460%
- Gross exposure / NAV: 1.994913569300158154416978072x
- Net exposure / NAV: -0.004757653202303426588363032681x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 0.75 | 132.68 | 132.67 | 2x |
| short | SNDKSTOCK_USDT | 1.104 | 90.58 | 90.56 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.93281800 |
| 2026-12-08T16:53:12.515000+00:00 | 103.74773800 |
| 2026-12-09T15:04:39.496000+00:00 | 100.79759800 |
| 2026-12-10T06:11:54.206000+00:00 | 99.99467800 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 99.95401496 USDT
- ROI: -0.0459850400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.00910000 USDT
- Fees paid: 0.03688504 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -1.503550238637526187306323410%
- Gross exposure / NAV: 1.989924067378353562837212117x
- Net exposure / NAV: 1.699998745102935082738971549x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 1.39 | 132.68 | 132.67 | 2x |
| short | SNDKSTOCK_USDT | 0.160 | 90.59 | 90.56 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.00911496 |
| 2026-12-08T16:53:12.515000+00:00 | 101.45891496 |
| 2026-12-09T15:04:39.496000+00:00 | 101.47981496 |
| 2026-12-10T06:11:54.206000+00:00 | 99.95401496 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 78.75573808 USDT
- ROI: -21.2442619200%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -21.20524000 USDT
- Fees paid: 0.03902192 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -21.34548876579181024341947581%
- Gross exposure / NAV: 2.774236967699560412779512865x
- Net exposure / NAV: -0.2998217091942464340117069981x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.28 | 348.41 | 347.99 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006736 | 0.008157 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.12869808 |
| 2026-12-08T16:53:12.515000+00:00 | 95.13909808 |
| 2026-12-09T15:04:39.496000+00:00 | 80.36237808 |
| 2026-12-10T06:11:54.206000+00:00 | 78.75573808 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 96.12987072 USDT
- ROI: -3.8701292800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -3.79766000 USDT
- Fees paid: 0.07246928 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -4.495123430394268170824576060%
- Gross exposure / NAV: 2.095382720181816967703085246x
- Net exposure / NAV: 1.669415851680862429022103651x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.52 | 348.41 | 347.99 | 2x |
| short | ESPORTS_USDT | 2510 | 0.006731 | 0.008157 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.90081072 |
| 2026-12-08T16:53:12.515000+00:00 | 100.65441072 |
| 2026-12-09T15:04:39.496000+00:00 | 98.71283072 |
| 2026-12-10T06:11:54.206000+00:00 | 96.12987072 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 104.5487130000000000000000000 USDT
- ROI: 4.5487130000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 4.5687000000000000000000000 USDT
- Fees paid: 0.0199870 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.20528700000000000000000000%
- Gross exposure / NAV: 1.909836996271776200630991986x
- Net exposure / NAV: 0.04421862180168588015043284177x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 7.9 | 12.65 | 12.93 | 2x |
| short | CYS_USDT | 2700 | 0.03699285185185185185185185185 | 0.03612 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.98771300000000000000000000 |
| 2026-12-08T16:53:12.515000+00:00 | 96.79471300000000000000000000 |
| 2026-12-09T15:04:39.496000+00:00 | 104.4547130000000000000000000 |
| 2026-12-10T06:11:54.206000+00:00 | 104.5487130000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 104.5863610000000000000000000 USDT
- ROI: 4.5863610000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 4.6023000000000000000000000 USDT
- Fees paid: 0.0159390 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.781138999999999999999999990%
- Gross exposure / NAV: 1.901289977954199974507192195x
- Net exposure / NAV: -0.3435534008110292698681809954x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 6.3 | 12.65 | 12.93 | 2x |
| short | CYS_USDT | 3250 | 0.03699332307692307692307692308 | 0.03612 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.99486100000000000000000001 |
| 2026-12-08T16:53:12.515000+00:00 | 97.33886100000000000000000001 |
| 2026-12-09T15:04:39.496000+00:00 | 102.9648610000000000000000000 |
| 2026-12-10T06:11:54.206000+00:00 | 104.5863610000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 84.9899240 USDT
- ROI: -15.01007600%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -14.9908400 USDT
- Fees paid: 0.0192360 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -15.63807932571928692057744766%
- Gross exposure / NAV: 2.624192015985330213967481604x
- Net exposure / NAV: -0.2243781274589679595430630106x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 20 | 4.809 | 5.099 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006756 | 0.008157 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.9304840 |
| 2026-12-08T16:53:12.515000+00:00 | 94.1344840 |
| 2026-12-09T15:04:39.496000+00:00 | 84.5073640 |
| 2026-12-10T06:11:54.206000+00:00 | 84.9899240 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 88.8106286 USDT
- ROI: -11.189371400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -11.1672500 USDT
- Fees paid: 0.0221214 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.17678921099844672185744529%
- Gross exposure / NAV: 2.491579594562176086207771758x
- Net exposure / NAV: 0.1494781673012502469777586959x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 23 | 4.809 | 5.099 | 2x |
| short | ESPORTS_USDT | 12750 | 0.006758 | 0.008157 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.8031286 |
| 2026-12-08T16:53:12.515000+00:00 | 94.8641286 |
| 2026-12-09T15:04:39.496000+00:00 | 88.1866286 |
| 2026-12-10T06:11:54.206000+00:00 | 88.8106286 |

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
