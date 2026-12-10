# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-10T12:12:24.441000+00:00
- Latest completed daily bar: 2026-12-09T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-06T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: FIVE_MINUTE_WEEKLY_PORTFOLIO_SNAPSHOT
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 99.11477800 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 99.45491496 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 79.97541808 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 96.59139072 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 105.4987130000000000000000000 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 106.2433610000000000000000000 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 84.6184040 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 88.0726286 | 2026-12-06 | WITHIN_DAILY_LIMIT |

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 99.11477800 USDT
- ROI: -0.88522200%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.86532000 USDT
- Fees paid: 0.01990200 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -4.837362497289805411148928750%
- Gross exposure / NAV: 2.017112322039403649776625641x
- Net exposure / NAV: -0.01367747602683426279782415494x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 0.75 | 132.68 | 132.38 | 2x |
| short | SNDKSTOCK_USDT | 1.104 | 90.58 | 91.16 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.93281800 |
| 2026-12-08T16:53:12.515000+00:00 | 103.74773800 |
| 2026-12-09T15:04:39.496000+00:00 | 100.79759800 |
| 2026-12-10T12:12:24.441000+00:00 | 99.11477800 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 99.45491496 USDT
- ROI: -0.5450850400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.50820000 USDT
- Fees paid: 0.03688504 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -1.995372183914750803956333900%
- Gross exposure / NAV: 1.996822380069128762542958792x
- Net exposure / NAV: 1.703511586814391862610064817x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 1.39 | 132.68 | 132.38 | 2x |
| short | SNDKSTOCK_USDT | 0.160 | 90.59 | 91.16 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.00911496 |
| 2026-12-08T16:53:12.515000+00:00 | 101.45891496 |
| 2026-12-09T15:04:39.496000+00:00 | 101.47981496 |
| 2026-12-10T12:12:24.441000+00:00 | 99.45491496 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 79.97541808 USDT
- ROI: -20.0245819200%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -19.98556000 USDT
- Fees paid: 0.03902192 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -21.34548876579181024341947581%
- Gross exposure / NAV: 2.720458426142434490415607966x
- Net exposure / NAV: -0.2799985362702338998513429215x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.28 | 348.41 | 348.53 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006736 | 0.008085 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.12869808 |
| 2026-12-08T16:53:12.515000+00:00 | 95.13909808 |
| 2026-12-09T15:04:39.496000+00:00 | 80.36237808 |
| 2026-12-10T12:12:24.441000+00:00 | 79.97541808 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 96.59139072 USDT
- ROI: -3.4086092800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -3.33614000 USDT
- Fees paid: 0.07246928 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -4.495123430394268170824576060%
- Gross exposure / NAV: 2.086406961301488547404983466x
- Net exposure / NAV: 1.666217338836551746876018062x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.52 | 348.41 | 348.53 | 2x |
| short | ESPORTS_USDT | 2510 | 0.006731 | 0.008085 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.90081072 |
| 2026-12-08T16:53:12.515000+00:00 | 100.65441072 |
| 2026-12-09T15:04:39.496000+00:00 | 98.71283072 |
| 2026-12-10T12:12:24.441000+00:00 | 96.59139072 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 105.4987130000000000000000000 USDT
- ROI: 5.4987130000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 5.5187000000000000000000000 USDT
- Fees paid: 0.0199870 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.20528700000000000000000000%
- Gross exposure / NAV: 1.859671975334902900663821368x
- Net exposure / NAV: 0.05282528896821708147283275389x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 7.9 | 12.65 | 12.77 | 2x |
| short | CYS_USDT | 2700 | 0.03699285185185185185185185185 | 0.0353 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.98771300000000000000000000 |
| 2026-12-08T16:53:12.515000+00:00 | 96.79471300000000000000000000 |
| 2026-12-09T15:04:39.496000+00:00 | 104.4547130000000000000000000 |
| 2026-12-10T12:12:24.441000+00:00 | 105.4987130000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 106.2433610000000000000000000 USDT
- ROI: 6.2433610000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 6.2593000000000000000000000 USDT
- Fees paid: 0.0159390 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.781138999999999999999999990%
- Gross exposure / NAV: 1.837065376725045436015526655x
- Net exposure / NAV: -0.3225989810318594872012755696x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 6.3 | 12.65 | 12.77 | 2x |
| short | CYS_USDT | 3250 | 0.03699332307692307692307692308 | 0.0353 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.99486100000000000000000001 |
| 2026-12-08T16:53:12.515000+00:00 | 97.33886100000000000000000001 |
| 2026-12-09T15:04:39.496000+00:00 | 102.9648610000000000000000000 |
| 2026-12-10T12:12:24.441000+00:00 | 106.2433610000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 84.6184040 USDT
- ROI: -15.38159600%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -15.3623600 USDT
- Fees paid: 0.0192360 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -15.63807932571928692057744766%
- Gross exposure / NAV: 2.606069005981252021723312106x
- Net exposure / NAV: -0.2297538015488923662516726267x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 20 | 4.809 | 5.027 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006756 | 0.008085 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.9304840 |
| 2026-12-08T16:53:12.515000+00:00 | 94.1344840 |
| 2026-12-09T15:04:39.496000+00:00 | 84.5073640 |
| 2026-12-10T12:12:24.441000+00:00 | 84.6184040 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 88.0726286 USDT
- ROI: -11.927371400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -11.9052500 USDT
- Fees paid: 0.0221214 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.17678921099844672185744529%
- Gross exposure / NAV: 2.483231776733867121118263070x
- Net exposure / NAV: 0.1423512639430861724047600414x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 23 | 4.809 | 5.027 | 2x |
| short | ESPORTS_USDT | 12750 | 0.006758 | 0.008085 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.8031286 |
| 2026-12-08T16:53:12.515000+00:00 | 94.8641286 |
| 2026-12-09T15:04:39.496000+00:00 | 88.1866286 |
| 2026-12-10T12:12:24.441000+00:00 | 88.0726286 |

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
