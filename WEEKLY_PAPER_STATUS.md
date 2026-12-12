# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-12T13:03:04.312000+00:00
- Latest completed daily bar: 2026-12-11T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-06T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: FIVE_MINUTE_WEEKLY_PORTFOLIO_SNAPSHOT
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 104.23121800 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 99.29951496 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 84.21909808 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 93.65091072 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 99.56971300000000000000000000 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 99.71636100000000000000000001 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 88.3092840 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 90.4526286 | 2026-12-06 | WITHIN_DAILY_LIMIT |

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 104.23121800 USDT
- ROI: 4.23121800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 4.25112000 USDT
- Fees paid: 0.01990200 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -4.837362497289805411148928750%
- Gross exposure / NAV: 1.858936350527919572042226351x
- Net exposure / NAV: 0.03608132066536917951011567379x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 0.75 | 132.68 | 131.68 | 2x |
| short | SNDKSTOCK_USDT | 1.104 | 90.58 | 86.05 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.93281800 |
| 2026-12-08T16:53:12.515000+00:00 | 103.74773800 |
| 2026-12-09T15:04:39.496000+00:00 | 100.79759800 |
| 2026-12-10T21:24:47.820000+00:00 | 105.99167800 |
| 2026-12-11T12:56:22.023000+00:00 | 103.64411800 |
| 2026-12-12T13:03:04.312000+00:00 | 104.23121800 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 99.29951496 USDT
- ROI: -0.7004850400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.66360000 USDT
- Fees paid: 0.03688504 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -2.148506085529819338172746700%
- Gross exposure / NAV: 1.981915018208060741568802523x
- Net exposure / NAV: 1.704612555944351815190377039x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 1.39 | 132.68 | 131.68 | 2x |
| short | SNDKSTOCK_USDT | 0.160 | 90.59 | 86.05 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.00911496 |
| 2026-12-08T16:53:12.515000+00:00 | 101.45891496 |
| 2026-12-09T15:04:39.496000+00:00 | 101.47981496 |
| 2026-12-10T21:24:47.820000+00:00 | 100.69501496 |
| 2026-12-11T12:56:22.023000+00:00 | 100.38041496 |
| 2026-12-12T13:03:04.312000+00:00 | 99.29951496 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 84.21909808 USDT
- ROI: -15.7809019200%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -15.74188000 USDT
- Fees paid: 0.03902192 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -23.05325090870291679318317568%
- Gross exposure / NAV: 2.481524081408210682657075541x
- Net exposure / NAV: -0.2155012391935128640836187877x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.28 | 348.41 | 340.79 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006736 | 0.007653 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.12869808 |
| 2026-12-08T16:53:12.515000+00:00 | 95.13909808 |
| 2026-12-09T15:04:39.496000+00:00 | 80.36237808 |
| 2026-12-10T21:24:47.820000+00:00 | 81.14357808 |
| 2026-12-11T12:56:22.023000+00:00 | 77.04577808 |
| 2026-12-12T13:03:04.312000+00:00 | 84.21909808 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 93.65091072 USDT
- ROI: -6.3490892800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -6.27662000 USDT
- Fees paid: 0.07246928 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -8.019777714913435439761918860%
- Gross exposure / NAV: 2.097361664610622592779415952x
- Net exposure / NAV: 1.687135435045558946167181491x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.52 | 348.41 | 340.79 | 2x |
| short | ESPORTS_USDT | 2510 | 0.006731 | 0.007653 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.90081072 |
| 2026-12-08T16:53:12.515000+00:00 | 100.65441072 |
| 2026-12-09T15:04:39.496000+00:00 | 98.71283072 |
| 2026-12-10T21:24:47.820000+00:00 | 93.90113072 |
| 2026-12-11T12:56:22.023000+00:00 | 92.67868072 |
| 2026-12-12T13:03:04.312000+00:00 | 93.65091072 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 99.56971300000000000000000000 USDT
- ROI: -0.43028700000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.41030000000000000000000000 USDT
- Fees paid: 0.0199870 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -9.268382336511569657424999820%
- Gross exposure / NAV: 1.999804900512267219249692926x
- Net exposure / NAV: -0.003575384414334909250968715758x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 7.9 | 12.65 | 12.58 | 2x |
| short | CYS_USDT | 2700 | 0.03699285185185185185185185185 | 0.03694 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.98771300000000000000000000 |
| 2026-12-08T16:53:12.515000+00:00 | 96.79471300000000000000000000 |
| 2026-12-09T15:04:39.496000+00:00 | 104.4547130000000000000000000 |
| 2026-12-10T21:24:47.820000+00:00 | 105.8437130000000000000000000 |
| 2026-12-11T12:56:22.023000+00:00 | 96.61071300000000000000000000 |
| 2026-12-12T13:03:04.312000+00:00 | 99.56971300000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 99.71636100000000000000000001 USDT
- ROI: -0.2836389999999999999999999900%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.26769999999999999999999999 USDT
- Fees paid: 0.0159390 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -10.72290992641167441959568015%
- Gross exposure / NAV: 1.998759260779682884737440428x
- Net exposure / NAV: -0.4091705673053993616955195547x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 6.3 | 12.65 | 12.58 | 2x |
| short | CYS_USDT | 3250 | 0.03699332307692307692307692308 | 0.03694 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.99486100000000000000000001 |
| 2026-12-08T16:53:12.515000+00:00 | 97.33886100000000000000000001 |
| 2026-12-09T15:04:39.496000+00:00 | 102.9648610000000000000000000 |
| 2026-12-10T21:24:47.820000+00:00 | 107.4288610000000000000000000 |
| 2026-12-11T12:56:22.023000+00:00 | 96.76436100000000000000000001 |
| 2026-12-12T13:03:04.312000+00:00 | 99.71636100000000000000000001 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 88.3092840 USDT
- ROI: -11.69071600%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -11.6714800 USDT
- Fees paid: 0.0192360 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -17.78857179068997884886540209%
- Gross exposure / NAV: 2.393751941188878849929300752x
- Net exposure / NAV: -0.1783563322741921449617913333x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 20 | 4.809 | 4.891 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006756 | 0.007653 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.9304840 |
| 2026-12-08T16:53:12.515000+00:00 | 94.1344840 |
| 2026-12-09T15:04:39.496000+00:00 | 84.5073640 |
| 2026-12-10T21:24:47.820000+00:00 | 83.0973640 |
| 2026-12-11T12:56:22.023000+00:00 | 82.3531640 |
| 2026-12-12T13:03:04.312000+00:00 | 88.3092840 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 90.4526286 USDT
- ROI: -9.547371400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -9.5252500 USDT
- Fees paid: 0.0221214 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -14.62752657865121374026457813%
- Gross exposure / NAV: 2.322417305625985976044923917x
- Net exposure / NAV: 0.1649178164403284129655464761x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 23 | 4.809 | 4.891 | 2x |
| short | ESPORTS_USDT | 12750 | 0.006758 | 0.007653 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.8031286 |
| 2026-12-08T16:53:12.515000+00:00 | 94.8641286 |
| 2026-12-09T15:04:39.496000+00:00 | 88.1866286 |
| 2026-12-10T21:24:47.820000+00:00 | 85.4861286 |
| 2026-12-11T12:56:22.023000+00:00 | 85.7308786 |
| 2026-12-12T13:03:04.312000+00:00 | 90.4526286 |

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
