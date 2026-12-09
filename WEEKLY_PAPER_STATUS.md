# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-09T02:45:19.777000+00:00
- Latest completed daily bar: 2026-12-08T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-06T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: FIVE_MINUTE_WEEKLY_PORTFOLIO_SNAPSHOT
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 104.03327800 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 101.02621496 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 87.29069808 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 99.85631072 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 98.88371300000000000000000000 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 99.14736100000000000000000001 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 87.5524840 | 2026-12-06 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 89.6686286 | 2026-12-06 | WITHIN_DAILY_LIMIT |

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 104.03327800 USDT
- ROI: 4.03327800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 4.05318000 USDT
- Fees paid: 0.01990200 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.452920328635974881445475780%
- Gross exposure / NAV: 1.884129230264185273485278432x
- Net exposure / NAV: 0.03424731074993138253319288853x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 0.75 | 132.68 | 133.05 | 2x |
| short | SNDKSTOCK_USDT | 1.104 | 90.58 | 87.16 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.93281800 |
| 2026-12-08T16:53:12.515000+00:00 | 103.74773800 |
| 2026-12-09T02:45:19.777000+00:00 | 104.03327800 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 101.02621496 USDT
- ROI: 1.0262149600%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 1.06310000 USDT
- Fees paid: 0.03688504 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -0.6943367114864826916972448700%
- Gross exposure / NAV: 1.968648435247682370461046124x
- Net exposure / NAV: 1.692569597581209826610334685x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 1.39 | 132.68 | 133.05 | 2x |
| short | SNDKSTOCK_USDT | 0.160 | 90.59 | 87.16 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.00911496 |
| 2026-12-08T16:53:12.515000+00:00 | 101.45891496 |
| 2026-12-09T02:45:19.777000+00:00 | 101.02621496 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 87.29069808 USDT
- ROI: -12.7093019200%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -12.67028000 USDT
- Fees paid: 0.03902192 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.82149897698939500682260344%
- Gross exposure / NAV: 2.436192225259839507517889700x
- Net exposure / NAV: -0.1727299738877285880905856997x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.28 | 348.41 | 352.82 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006736 | 0.007673 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.12869808 |
| 2026-12-08T16:53:12.515000+00:00 | 95.13909808 |
| 2026-12-09T02:45:19.777000+00:00 | 87.29069808 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 99.85631072 USDT
- ROI: -0.1436892800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.07122000 USDT
- Fees paid: 0.07246928 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -1.2503492800%
- Gross exposure / NAV: 2.030173441600987679669806251x
- Net exposure / NAV: 1.644434576202616591120942226x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.52 | 348.41 | 352.82 | 2x |
| short | ESPORTS_USDT | 2510 | 0.006731 | 0.007673 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.90081072 |
| 2026-12-08T16:53:12.515000+00:00 | 100.65441072 |
| 2026-12-09T02:45:19.777000+00:00 | 99.85631072 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 98.88371300000000000000000000 USDT
- ROI: -1.11628700000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -1.09630000000000000000000000 USDT
- Fees paid: 0.0199870 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.20528700000000000000000000%
- Gross exposure / NAV: 2.007833180778719342790050774x
- Net exposure / NAV: -0.01053763019598586472981652701x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 7.9 | 12.65 | 12.5 | 2x |
| short | CYS_USDT | 2700 | 0.03699285185185185185185185185 | 0.03696 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.98771300000000000000000000 |
| 2026-12-08T16:53:12.515000+00:00 | 96.79471300000000000000000000 |
| 2026-12-09T02:45:19.777000+00:00 | 98.88371300000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 99.14736100000000000000000001 USDT
- ROI: -0.8526389999999999999999999900%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.83669999999999999999999999 USDT
- Fees paid: 0.0159390 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -3.781138999999999999999999990%
- Gross exposure / NAV: 2.005802252265695705203893425x
- Net exposure / NAV: -0.4172577018968765088966916628x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 6.3 | 12.65 | 12.5 | 2x |
| short | CYS_USDT | 3250 | 0.03699332307692307692307692308 | 0.03696 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.99486100000000000000000001 |
| 2026-12-08T16:53:12.515000+00:00 | 97.33886100000000000000000001 |
| 2026-12-09T02:45:19.777000+00:00 | 99.14736100000000000000000001 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 87.5524840 USDT
- ROI: -12.44751600%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -12.4282800 USDT
- Fees paid: 0.0192360 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.59820019892903838067018937%
- Gross exposure / NAV: 2.412579407798412664111277528x
- Net exposure / NAV: -0.1885419949935401033281934068x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 20 | 4.809 | 4.868 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006756 | 0.007673 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.9304840 |
| 2026-12-08T16:53:12.515000+00:00 | 94.1344840 |
| 2026-12-09T02:45:19.777000+00:00 | 87.5524840 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 89.6686286 USDT
- ROI: -10.331371400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -10.3092500 USDT
- Fees paid: 0.0221214 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -10.45058727946307272376586863%
- Gross exposure / NAV: 2.339667208872646904739212215x
- Net exposure / NAV: 0.1576164397812592396444881058x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 23 | 4.809 | 4.868 | 2x |
| short | ESPORTS_USDT | 12750 | 0.006758 | 0.007673 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.8031286 |
| 2026-12-08T16:53:12.515000+00:00 | 94.8641286 |
| 2026-12-09T02:45:19.777000+00:00 | 89.6686286 |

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
