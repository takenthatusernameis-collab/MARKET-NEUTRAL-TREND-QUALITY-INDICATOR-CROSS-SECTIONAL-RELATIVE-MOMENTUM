# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-30T08:39:36.738000+00:00
- Latest completed daily bar: 2026-12-29T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-27T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: FIVE_MINUTE_WEEKLY_PORTFOLIO_SNAPSHOT
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 88.94347152 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 96.19919696 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 110.71612452 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 98.75979160 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 84.71874120000000000000000000 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 79.81290708000000000000000000 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 98.57698000 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 90.81287760000000000000000001 | 2026-12-27 | WITHIN_DAILY_LIMIT |

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 88.94347152 USDT
- ROI: -11.0565284800%
- Realized gross P&L: -10.78713 USDT
- Unrealized P&L: -0.13664000 USDT
- Fees paid: 0.13275848 USDT
- Confirmed funding: 0.000 USDT
- Lifetime maximum drawdown: -25.73721812386062988832010000%
- Gross exposure / NAV: 2.018476195407219697871311511x
- Net exposure / NAV: -0.009474332242704439022777643883x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | WENSTOCK_USDT | 9.1 | 9.706 | 9.818 | 2x |
| short | SNDKSTOCK_USDT | 1.032 | 86.27 | 87.39 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.93281800 |
| 2026-12-08T16:53:12.515000+00:00 | 103.74773800 |
| 2026-12-09T15:04:39.496000+00:00 | 100.79759800 |
| 2026-12-10T21:24:47.820000+00:00 | 105.99167800 |
| 2026-12-11T12:56:22.023000+00:00 | 103.64411800 |
| 2026-12-12T19:33:52.916000+00:00 | 103.76627800 |
| 2026-12-13T23:49:20.677000+00:00 | 103.38635800 |
| 2026-12-14T11:42:02.723000+00:00 | 104.84253942 |
| 2026-12-15T17:45:02.473000+00:00 | 92.33015942 |
| 2026-12-16T22:38:46.769000+00:00 | 86.90154124 |
| 2026-12-17T23:33:23.454000+00:00 | 86.90154124 |
| 2026-12-18T23:33:31.397000+00:00 | 86.90154124 |
| 2026-12-19T21:46:17.486000+00:00 | 86.90154124 |
| 2026-12-20T22:54:00.739000+00:00 | 86.90154124 |
| 2026-12-21T23:51:08.025000+00:00 | 89.09128864 |
| 2026-12-22T23:54:45.146000+00:00 | 89.10856864 |
| 2026-12-23T23:41:39.517000+00:00 | 87.88888864 |
| 2026-12-24T22:12:03.047000+00:00 | 84.32596864 |
| 2026-12-25T21:41:52.614000+00:00 | 81.61012864 |
| 2026-12-26T22:46:00.199000+00:00 | 84.97564864 |
| 2026-12-27T23:44:45.575000+00:00 | 87.89836864 |
| 2026-12-28T22:27:49.663000+00:00 | 87.10705152 |
| 2026-12-29T20:38:40.945000+00:00 | 89.48011152 |
| 2026-12-30T08:39:36.738000+00:00 | 88.94347152 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 96.19919696 USDT
- ROI: -3.8008030400%
- Realized gross P&L: -4.77466 USDT
- Unrealized P&L: 1.21420000 USDT
- Fees paid: 0.24034304 USDT
- Confirmed funding: 0.000 USDT
- Lifetime maximum drawdown: -10.35319396684087134642130412%
- Gross exposure / NAV: 1.989586254858067580276399846x
- Net exposure / NAV: 1.153832916569493991335289001x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | WENSTOCK_USDT | 15.4 | 9.706 | 9.818 | 2x |
| short | SNDKSTOCK_USDT | 0.460 | 86.28 | 87.39 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.00911496 |
| 2026-12-08T16:53:12.515000+00:00 | 101.45891496 |
| 2026-12-09T15:04:39.496000+00:00 | 101.47981496 |
| 2026-12-10T21:24:47.820000+00:00 | 100.69501496 |
| 2026-12-11T12:56:22.023000+00:00 | 100.38041496 |
| 2026-12-12T19:33:52.916000+00:00 | 99.11681496 |
| 2026-12-13T23:49:20.677000+00:00 | 99.31801496 |
| 2026-12-14T11:42:02.723000+00:00 | 100.32818272 |
| 2026-12-15T17:45:02.473000+00:00 | 96.55830272 |
| 2026-12-16T22:38:46.769000+00:00 | 91.77568152 |
| 2026-12-17T23:33:23.454000+00:00 | 91.77568152 |
| 2026-12-18T23:33:31.397000+00:00 | 91.77568152 |
| 2026-12-19T21:46:17.486000+00:00 | 91.77568152 |
| 2026-12-20T22:54:00.739000+00:00 | 91.77568152 |
| 2026-12-21T23:51:08.025000+00:00 | 92.13659288 |
| 2026-12-22T23:54:45.146000+00:00 | 93.22481288 |
| 2026-12-23T23:41:39.517000+00:00 | 93.41199288 |
| 2026-12-24T22:12:03.047000+00:00 | 93.34841288 |
| 2026-12-25T21:41:52.614000+00:00 | 92.65355288 |
| 2026-12-26T22:46:00.199000+00:00 | 93.35433288 |
| 2026-12-27T23:44:45.575000+00:00 | 93.98281288 |
| 2026-12-28T22:27:49.663000+00:00 | 93.16859696 |
| 2026-12-29T20:38:40.945000+00:00 | 96.43839696 |
| 2026-12-30T08:39:36.738000+00:00 | 96.19919696 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 110.71612452 USDT
- ROI: 10.7161245200%
- Realized gross P&L: 2.425960 USDT
- Unrealized P&L: 8.55472000 USDT
- Fees paid: 0.26455548 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -23.05325090870291679318317568%
- Gross exposure / NAV: 1.736939229346500612140465482x
- Net exposure / NAV: 0.06043220921078533430588327099x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.29 | 346.23 | 343.1 | 2x |
| short | ESPORTS_USDT | 15930 | 0.00642 | 0.005826 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 100.12869808 |
| 2026-12-08T16:53:12.515000+00:00 | 95.13909808 |
| 2026-12-09T15:04:39.496000+00:00 | 80.36237808 |
| 2026-12-10T21:24:47.820000+00:00 | 81.14357808 |
| 2026-12-11T12:56:22.023000+00:00 | 77.04577808 |
| 2026-12-12T19:33:52.916000+00:00 | 83.92453808 |
| 2026-12-13T23:49:20.677000+00:00 | 86.68197808 |
| 2026-12-14T11:42:02.723000+00:00 | 89.54051424 |
| 2026-12-15T17:45:02.473000+00:00 | 90.51567424 |
| 2026-12-16T22:38:46.769000+00:00 | 91.38615424 |
| 2026-12-17T23:33:23.454000+00:00 | 86.82647424 |
| 2026-12-18T23:33:31.397000+00:00 | 90.21975424 |
| 2026-12-19T21:46:17.486000+00:00 | 92.28507424 |
| 2026-12-20T22:54:00.739000+00:00 | 96.97227424 |
| 2026-12-21T23:51:08.025000+00:00 | 98.60742392 |
| 2026-12-22T23:54:45.146000+00:00 | 93.19460392 |
| 2026-12-23T23:41:39.517000+00:00 | 96.37064392 |
| 2026-12-24T22:12:03.047000+00:00 | 88.92768392 |
| 2026-12-25T21:41:52.614000+00:00 | 96.65659392 |
| 2026-12-26T22:46:00.199000+00:00 | 95.35564392 |
| 2026-12-27T23:44:45.575000+00:00 | 98.70682392 |
| 2026-12-28T22:27:49.663000+00:00 | 107.28720452 |
| 2026-12-29T20:38:40.945000+00:00 | 109.90246452 |
| 2026-12-30T08:39:36.738000+00:00 | 110.71612452 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 98.75979160 USDT
- ROI: -1.240208400%
- Realized gross P&L: -0.737670 USDT
- Unrealized P&L: -0.01464000 USDT
- Fees paid: 0.48789840 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.99140811263198660550461370%
- Gross exposure / NAV: 1.966981874433197973657935503x
- Net exposure / NAV: 1.646067466995343477415762388x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.52 | 346.23 | 343.1 | 2x |
| short | ESPORTS_USDT | 2720 | 0.006419 | 0.005826 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.90081072 |
| 2026-12-08T16:53:12.515000+00:00 | 100.65441072 |
| 2026-12-09T15:04:39.496000+00:00 | 98.71283072 |
| 2026-12-10T21:24:47.820000+00:00 | 93.90113072 |
| 2026-12-11T12:56:22.023000+00:00 | 92.67868072 |
| 2026-12-12T19:33:52.916000+00:00 | 93.45457072 |
| 2026-12-13T23:49:20.677000+00:00 | 93.66573072 |
| 2026-12-14T11:42:02.723000+00:00 | 94.04634544 |
| 2026-12-15T17:45:02.473000+00:00 | 89.48416544 |
| 2026-12-16T22:38:46.769000+00:00 | 88.91152544 |
| 2026-12-17T23:33:23.454000+00:00 | 89.08626544 |
| 2026-12-18T23:33:31.397000+00:00 | 93.47317544 |
| 2026-12-19T21:46:17.486000+00:00 | 94.83106544 |
| 2026-12-20T22:54:00.739000+00:00 | 94.98796544 |
| 2026-12-21T23:51:08.025000+00:00 | 96.86369144 |
| 2026-12-22T23:54:45.146000+00:00 | 95.44249144 |
| 2026-12-23T23:41:39.517000+00:00 | 96.46789144 |
| 2026-12-24T22:12:03.047000+00:00 | 96.29529144 |
| 2026-12-25T21:41:52.614000+00:00 | 97.54789144 |
| 2026-12-26T22:46:00.199000+00:00 | 96.93289144 |
| 2026-12-27T23:44:45.575000+00:00 | 97.49669144 |
| 2026-12-28T22:27:49.663000+00:00 | 98.65891160 |
| 2026-12-29T20:38:40.945000+00:00 | 98.90315160 |
| 2026-12-30T08:39:36.738000+00:00 | 98.75979160 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 84.71874120000000000000000000 USDT
- ROI: -15.28125880000000000000000000%
- Realized gross P&L: -14.86200000000000000000000000 USDT
- Unrealized P&L: -0.29490000000000000000000000 USDT
- Fees paid: 0.12435880 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -34.68079393624447018407224622%
- Gross exposure / NAV: 1.984701585721861504712725831x
- Net exposure / NAV: -0.03297286952606420455170785753x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | CMCSASTOCK_USDT | 3.0 | 27.477 | 27.558 | 2x |
| short | SNDKSTOCK_USDT | 0.978 | 86.84 | 87.39 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.98771300000000000000000000 |
| 2026-12-08T16:53:12.515000+00:00 | 96.79471300000000000000000000 |
| 2026-12-09T15:04:39.496000+00:00 | 104.4547130000000000000000000 |
| 2026-12-10T21:24:47.820000+00:00 | 105.8437130000000000000000000 |
| 2026-12-11T12:56:22.023000+00:00 | 96.61071300000000000000000000 |
| 2026-12-12T19:33:52.916000+00:00 | 100.2097130000000000000000000 |
| 2026-12-13T23:49:20.677000+00:00 | 98.75771300000000000000000000 |
| 2026-12-14T11:42:58.343000+00:00 | 95.27827300000000000000000000 |
| 2026-12-15T17:45:02.473000+00:00 | 99.75727300000000000000000000 |
| 2026-12-16T22:38:46.769000+00:00 | 93.15527300000000000000000000 |
| 2026-12-17T23:33:23.454000+00:00 | 96.50627300000000000000000000 |
| 2026-12-18T23:33:31.397000+00:00 | 95.57127300000000000000000000 |
| 2026-12-19T21:46:17.486000+00:00 | 97.73827300000000000000000000 |
| 2026-12-20T22:54:00.739000+00:00 | 80.39539860000000000000000000 |
| 2026-12-21T23:51:08.025000+00:00 | 79.56783444000000000000000000 |
| 2026-12-22T23:54:45.146000+00:00 | 83.61353444000000000000000000 |
| 2026-12-23T23:41:39.517000+00:00 | 82.89623444000000000000000000 |
| 2026-12-24T22:12:03.047000+00:00 | 83.65423444000000000000000000 |
| 2026-12-25T21:41:52.614000+00:00 | 83.36073444000000000000000000 |
| 2026-12-26T22:46:00.199000+00:00 | 83.52063444000000000000000000 |
| 2026-12-27T23:44:45.575000+00:00 | 83.47323444000000000000000000 |
| 2026-12-28T22:27:49.663000+00:00 | 84.17633444000000000000000000 |
| 2026-12-29T20:39:41.826000+00:00 | 84.93930120000000000000000000 |
| 2026-12-30T08:39:36.738000+00:00 | 84.71874120000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 79.81290708000000000000000000 USDT
- ROI: -20.18709292000000000000000000%
- Realized gross P&L: -20.15520000000000000000000000 USDT
- Unrealized P&L: 0.10700000000000000000000000 USDT
- Fees paid: 0.13889292 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -40.71679713703750428853564778%
- Gross exposure / NAV: 1.990065339191251019897069009x
- Net exposure / NAV: 1.048420651012327466270759975x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | CMCSASTOCK_USDT | 4.4 | 27.477 | 27.558 | 2x |
| short | SNDKSTOCK_USDT | 0.430 | 86.81 | 87.39 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.99486100000000000000000001 |
| 2026-12-08T16:53:12.515000+00:00 | 97.33886100000000000000000001 |
| 2026-12-09T15:04:39.496000+00:00 | 102.9648610000000000000000000 |
| 2026-12-10T21:24:47.820000+00:00 | 107.4288610000000000000000000 |
| 2026-12-11T12:56:22.023000+00:00 | 96.76436100000000000000000001 |
| 2026-12-12T19:33:52.916000+00:00 | 100.3583610000000000000000000 |
| 2026-12-13T23:49:20.677000+00:00 | 98.70686100000000000000000001 |
| 2026-12-14T11:42:58.343000+00:00 | 94.92486960000000000000000001 |
| 2026-12-15T17:45:02.473000+00:00 | 101.8624696000000000000000000 |
| 2026-12-16T22:38:46.769000+00:00 | 94.70966960000000000000000001 |
| 2026-12-17T23:33:23.454000+00:00 | 97.94166960000000000000000001 |
| 2026-12-18T23:33:31.397000+00:00 | 96.31846960000000000000000001 |
| 2026-12-19T21:46:17.486000+00:00 | 97.59206960000000000000000001 |
| 2026-12-20T22:54:00.739000+00:00 | 77.64790560000000000000000000 |
| 2026-12-21T23:51:08.025000+00:00 | 76.65982000000000000000000001 |
| 2026-12-22T23:54:45.146000+00:00 | 77.24372000000000000000000001 |
| 2026-12-23T23:41:39.517000+00:00 | 76.80822000000000000000000001 |
| 2026-12-24T22:12:03.047000+00:00 | 78.23102000000000000000000001 |
| 2026-12-25T21:41:52.614000+00:00 | 78.17292000000000000000000001 |
| 2026-12-26T22:46:00.199000+00:00 | 78.13182000000000000000000001 |
| 2026-12-27T23:44:45.575000+00:00 | 78.19562000000000000000000001 |
| 2026-12-28T22:27:49.663000+00:00 | 79.05812000000000000000000001 |
| 2026-12-29T20:39:41.826000+00:00 | 79.61410708000000000000000000 |
| 2026-12-30T08:39:36.738000+00:00 | 79.81290708000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 98.57698000 USDT
- ROI: -1.42302000%
- Realized gross P&L: -9.756790 USDT
- Unrealized P&L: 8.43930000 USDT
- Fees paid: 0.10553000 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -20.07731071323794924598195727%
- Gross exposure / NAV: 1.744670003077797676496074438x
- Net exposure / NAV: 0.08393136003963602861438847082x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | QNT_USDT | 0.78 | 115.43 | 115.55 | 2x |
| short | ESPORTS_USDT | 14050 | 0.00642 | 0.005826 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.9304840 |
| 2026-12-08T16:53:12.515000+00:00 | 94.1344840 |
| 2026-12-09T15:04:39.496000+00:00 | 84.5073640 |
| 2026-12-10T21:24:47.820000+00:00 | 83.0973640 |
| 2026-12-11T12:56:22.023000+00:00 | 82.3531640 |
| 2026-12-12T19:33:52.916000+00:00 | 87.2815240 |
| 2026-12-13T23:49:20.677000+00:00 | 85.3701640 |
| 2026-12-14T11:42:02.723000+00:00 | 86.0645808 |
| 2026-12-15T17:45:02.473000+00:00 | 87.5299408 |
| 2026-12-16T22:38:46.769000+00:00 | 88.8102208 |
| 2026-12-17T23:33:23.454000+00:00 | 85.4807408 |
| 2026-12-18T23:33:31.397000+00:00 | 87.7729208 |
| 2026-12-19T21:46:17.486000+00:00 | 94.9151408 |
| 2026-12-20T22:54:00.739000+00:00 | 93.3013408 |
| 2026-12-21T23:51:08.025000+00:00 | 92.34807920 |
| 2026-12-22T23:54:45.146000+00:00 | 89.17741920 |
| 2026-12-23T23:41:39.517000+00:00 | 86.97913920 |
| 2026-12-24T22:12:03.047000+00:00 | 80.49145920 |
| 2026-12-25T21:41:52.614000+00:00 | 90.71088920 |
| 2026-12-26T22:46:00.199000+00:00 | 86.83413920 |
| 2026-12-27T23:44:45.575000+00:00 | 87.26947920 |
| 2026-12-28T22:27:49.663000+00:00 | 95.21908000 |
| 2026-12-29T20:38:40.945000+00:00 | 95.73248000 |
| 2026-12-30T08:39:36.738000+00:00 | 98.57698000 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 90.81287760000000000000000001 USDT
- ROI: -9.187122399999999999999999990%
- Realized gross P&L: -14.17187999999999999999999999 USDT
- Unrealized P&L: 5.11515000000000000000000000 USDT
- Fees paid: 0.13039240 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -21.14417765230996687344092432%
- Gross exposure / NAV: 1.827221032802070353070719124x
- Net exposure / NAV: 0.7430201727249308087116490623x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | QNT_USDT | 1.01 | 115.43 | 115.55 | 2x |
| short | ESPORTS_USDT | 8450 | 0.006417 | 0.005826 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:27:30.098000+00:00 | 99.8031286 |
| 2026-12-08T16:53:12.515000+00:00 | 94.8641286 |
| 2026-12-09T15:04:39.496000+00:00 | 88.1866286 |
| 2026-12-10T21:24:47.820000+00:00 | 85.4861286 |
| 2026-12-11T12:56:22.023000+00:00 | 85.7308786 |
| 2026-12-12T19:33:52.916000+00:00 | 89.3311286 |
| 2026-12-13T23:49:20.677000+00:00 | 86.2871286 |
| 2026-12-14T11:42:02.723000+00:00 | 86.20873180000000000000000001 |
| 2026-12-15T17:45:02.473000+00:00 | 86.17211180000000000000000001 |
| 2026-12-16T22:38:46.769000+00:00 | 87.15435180000000000000000001 |
| 2026-12-17T23:33:23.454000+00:00 | 85.53101180000000000000000001 |
| 2026-12-18T23:33:31.397000+00:00 | 87.85520180000000000000000001 |
| 2026-12-19T21:46:17.486000+00:00 | 96.31321180000000000000000001 |
| 2026-12-20T22:54:00.739000+00:00 | 91.56531180000000000000000001 |
| 2026-12-21T23:51:08.025000+00:00 | 90.00085200000000000000000001 |
| 2026-12-22T23:54:45.146000+00:00 | 88.77795200000000000000000001 |
| 2026-12-23T23:41:39.517000+00:00 | 84.40275200000000000000000001 |
| 2026-12-24T22:12:03.047000+00:00 | 80.62355200000000000000000001 |
| 2026-12-25T21:41:52.614000+00:00 | 89.33900200000000000000000001 |
| 2026-12-26T22:46:00.199000+00:00 | 84.99375200000000000000000001 |
| 2026-12-27T23:44:45.575000+00:00 | 83.70185200000000000000000001 |
| 2026-12-28T22:27:49.663000+00:00 | 88.74467760000000000000000001 |
| 2026-12-29T20:38:40.945000+00:00 | 87.73367760000000000000000001 |
| 2026-12-30T08:39:36.738000+00:00 | 90.81287760000000000000000001 |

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
