# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-25T03:05:33.201000+00:00
- Latest completed daily bar: 2026-12-24T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-20T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: FIVE_MINUTE_WEEKLY_PORTFOLIO_SNAPSHOT
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 84.29800864 | 2026-12-20 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 93.44707288 | 2026-12-20 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 86.50960392 | 2026-12-20 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 95.80349144 | 2026-12-20 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 83.35673444000000000000000000 | 2026-12-20 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 78.12612000000000000000000001 | 2026-12-20 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 80.55121920 | 2026-12-20 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 82.00195200000000000000000001 | 2026-12-20 | WITHIN_DAILY_LIMIT |

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 84.29800864 USDT
- ROI: -15.7019913600%
- Realized gross P&L: -13.01757 USDT
- Unrealized P&L: -2.58660000 USDT
- Fees paid: 0.09782136 USDT
- Confirmed funding: 0.000 USDT
- Lifetime maximum drawdown: -20.85691044536534273945545046%
- Gross exposure / NAV: 2.103495952760385396453891844x
- Net exposure / NAV: -0.05960425496475879741493262396x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | MCDSTOCK_USDT | 0.30 | 282.21 | 287.16 | 2x |
| short | UAI_USDT | 3132 | 0.02781 | 0.02911 | 2x |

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
| 2026-12-25T03:05:33.201000+00:00 | 84.29800864 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 93.44707288 USDT
- ROI: -6.5529271200%
- Realized gross P&L: -8.07772 USDT
- Unrealized P&L: 1.70300000 USDT
- Fees paid: 0.17820712 USDT
- Confirmed funding: 0.000 USDT
- Lifetime maximum drawdown: -10.35319396684087134642130412%
- Gross exposure / NAV: 1.975680717544590038741510980x
- Net exposure / NAV: 1.466045064631670247775448566x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | MCDSTOCK_USDT | 0.56 | 282.22 | 287.16 | 2x |
| short | UAI_USDT | 818 | 0.02781 | 0.02911 | 2x |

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
| 2026-12-25T03:05:33.201000+00:00 | 93.44707288 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 86.50960392 USDT
- ROI: -13.4903960800%
- Realized gross P&L: -4.192400 USDT
- Unrealized P&L: -9.11239000 USDT
- Fees paid: 0.18560608 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -23.05325090870291679318317568%
- Gross exposure / NAV: 2.353805482548555402055527062x
- Net exposure / NAV: -0.1159961385244543609511418972x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.28 | 338.71 | 345.7 | 2x |
| short | ESPORTS_USDT | 14210 | 0.006739 | 0.007518 | 2x |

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
| 2026-12-25T03:05:33.201000+00:00 | 86.50960392 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 95.80349144 USDT
- ROI: -4.1965085600%
- Realized gross P&L: -5.291070 USDT
- Unrealized P&L: 1.44120000 USDT
- Fees paid: 0.34663856 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.99140811263198660550461370%
- Gross exposure / NAV: 2.008244137119936262732096520x
- Net exposure / NAV: 1.600183852339150198303044226x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.50 | 338.72 | 345.7 | 2x |
| short | ESPORTS_USDT | 2600 | 0.00673 | 0.007518 | 2x |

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
| 2026-12-25T03:05:33.201000+00:00 | 95.80349144 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 83.35673444000000000000000000 USDT
- ROI: -16.64326556000000000000000000%
- Realized gross P&L: -19.52760000000000000000000000 USDT
- Unrealized P&L: 2.97670000000000000000000000 USDT
- Fees paid: 0.09236556 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -34.68079393624447018407224622%
- Gross exposure / NAV: 1.847364835421208710200524021x
- Net exposure / NAV: -0.006872870006830368341862313482x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | MARSTOCK_USDT | 0.19 | 404.32 | 403.73 | 2x |
| short | SNDKSTOCK_USDT | 0.880 | 91.33 | 87.82 | 2x |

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
| 2026-12-25T03:05:33.201000+00:00 | 83.35673444000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 78.12612000000000000000000001 USDT
- ROI: -21.87387999999999999999999999%
- Realized gross P&L: -22.29100000000000000000000000 USDT
- Unrealized P&L: 0.50490000000000000000000001 USDT
- Fees paid: 0.08778000 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -40.71679713703750428853564778%
- Gross exposure / NAV: 1.930147049411899631006889885x
- Net exposure / NAV: 1.480515095335593268934896549x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | MARSTOCK_USDT | 0.33 | 404.3272727272727272727272727 | 403.73 | 2x |
| short | SNDKSTOCK_USDT | 0.200 | 91.33 | 87.82 | 2x |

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
| 2026-12-25T03:05:33.201000+00:00 | 78.12612000000000000000000001 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 80.55121920 USDT
- ROI: -19.448780800%
- Realized gross P&L: -6.125720 USDT
- Unrealized P&L: -13.23435000 USDT
- Fees paid: 0.08871080 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -19.64707246119400309091114555%
- Gross exposure / NAV: 2.414435708503838511732917383x
- Net exposure / NAV: -0.1857916012772156774506027588x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | STX_USDT | 480 | 0.1915 | 0.187 | 2x |
| short | ESPORTS_USDT | 13930 | 0.006723 | 0.007518 | 2x |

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
| 2026-12-25T03:05:33.201000+00:00 | 80.55121920 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 82.00195200000000000000000001 USDT
- ROI: -17.99804799999999999999999999%
- Realized gross P&L: -7.23377999999999999999999999 USDT
- Unrealized P&L: -10.65525000000000000000000000 USDT
- Fees paid: 0.10901800 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -21.14417765230996687344092432%
- Gross exposure / NAV: 2.303287853440366882973712625x
- Net exposure / NAV: 0.4788410402718218219976031789x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | STX_USDT | 610 | 0.1915 | 0.187 | 2x |
| short | ESPORTS_USDT | 9950 | 0.006723 | 0.007518 | 2x |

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
| 2026-12-25T03:05:33.201000+00:00 | 82.00195200000000000000000001 |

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
