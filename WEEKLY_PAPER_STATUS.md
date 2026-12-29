# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-29T20:38:40.945000+00:00
- Latest completed daily bar: 2026-12-28T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-27T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: WEEKLY_DECISION_OR_RETRY
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 89.48011152 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 96.43839696 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 109.90246452 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 98.90315160 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 84.93930120000000000000000000 | 2026-12-27 | PAIR_REBUILT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 79.61410708000000000000000000 | 2026-12-27 | PAIR_REBUILT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 95.73248000 | 2026-12-27 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 87.73367760000000000000000001 | 2026-12-27 | WITHIN_DAILY_LIMIT |

## Btc Daily

- Decision status: PAIR_REBUILT
- Selected pair: ['CMCSASTOCK_USDT', 'SNDKSTOCK_USDT']
- Candidate pairs checked: 11
- Research candidates: 246 long / 86 short
- Executable candidates: 232 long / 81 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| BITO_USDT | 318.86684165586144 | 99.68736990842086 | long |
| CMCSASTOCK_USDT | 37.10504173383573 | 97.37567535817173 | long |
| AMCSTOCK_USDT | 35.547974266359326 | 97.26387024158423 | long |
| JST_USDT | 32.471003669923356 | 97.01233936734742 | long |
| LMTSTOCK_USDT | 31.170242279368427 | 96.89153724328236 | long |
| XLI_USDT | 30.286526279004587 | 96.80373592426888 | long |
| VSTOCK_USDT | 29.881830615702484 | 96.76184999379043 | long |
| GESTOCK_USDT | 29.845597872511124 | 96.75804630491155 | long |
| TSTOCK_USDT | 29.52566865172149 | 96.72406848344792 | long |
| DISSTOCK_USDT | 28.63938487735024 | 96.62611081796041 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| SNDKSTOCK_USDC | -330.5450250721158 | 99.698381841265 | short |
| SNDKSTOCK_USDT | -330.0816875712424 | 99.69795973696527 | short |
| H_USDT | -274.2792965021959 | 99.63673257934528 | short |
| US_USDT | -203.2857021803422 | 99.51048948148255 | short |
| RVN_USDT | -150.9946329719908 | 99.34208203247263 | short |
| WLFI_USD1 | -148.45761948845885 | 99.33091400530623 | short |
| WLFI_USDT | -141.82785126843396 | 99.29985644178 | short |
| WLFI_USDC | -141.52768244087363 | 99.29838191228932 | short |
| AKE_USDT | -93.43869560633127 | 98.94111201602307 | short |
| HEMI_USDT | -82.7419859221678 | 98.80585588102791 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| BITO_USDT | 318.86684165586144 | 99.68736990842086 | long |
| CMCSASTOCK_USDT | 37.10504173383573 | 97.37567535817173 | long |
| AMCSTOCK_USDT | 35.547974266359326 | 97.26387024158423 | long |
| JST_USDT | 32.471003669923356 | 97.01233936734742 | long |
| LMTSTOCK_USDT | 31.170242279368427 | 96.89153724328236 | long |
| XLI_USDT | 30.286526279004587 | 96.80373592426888 | long |
| VSTOCK_USDT | 29.881830615702484 | 96.76184999379043 | long |
| GESTOCK_USDT | 29.845597872511124 | 96.75804630491155 | long |
| TSTOCK_USDT | 29.52566865172149 | 96.72406848344792 | long |
| DISSTOCK_USDT | 28.63938487735024 | 96.62611081796041 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| SNDKSTOCK_USDT | -330.0816875712424 | 99.69795973696527 | short |
| H_USDT | -274.2792965021959 | 99.63673257934528 | short |
| US_USDT | -203.2857021803422 | 99.51048948148255 | short |
| RVN_USDT | -150.9946329719908 | 99.34208203247263 | short |
| WLFI_USDT | -141.82785126843396 | 99.29985644178 | short |
| AKE_USDT | -93.43869560633127 | 98.94111201602307 | short |
| HEMI_USDT | -82.7419859221678 | 98.80585588102791 | short |
| MSTU_USDT | -80.94457376557145 | 98.77966294283155 | short |
| DOS_USDT | -68.72527337526795 | 98.56579981462689 | short |
| NES_USDT | -46.77905357424584 | 97.90703263210088 | short |
- Inverse-volatility weights (long / short): 0.7654938091117968789510607948 / 0.2345061908882031210489392052
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 89.48011152 USDT
- ROI: -10.5198884800%
- Realized gross P&L: -10.78713 USDT
- Unrealized P&L: 0.40000000 USDT
- Fees paid: 0.13275848 USDT
- Confirmed funding: 0.000 USDT
- Lifetime maximum drawdown: -25.73721812386062988832010000%
- Gross exposure / NAV: 2.000373456843452087821000963x
- Net exposure / NAV: -0.003420201369905489809340371730x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | WENSTOCK_USDT | 9.1 | 9.706 | 9.818 | 2x |
| short | SNDKSTOCK_USDT | 1.032 | 86.27 | 86.87 | 2x |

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

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 96.43839696 USDT
- ROI: -3.5616030400%
- Realized gross P&L: -4.77466 USDT
- Unrealized P&L: 1.45340000 USDT
- Fees paid: 0.24034304 USDT
- Confirmed funding: 0.000 USDT
- Lifetime maximum drawdown: -10.35319396684087134642130412%
- Gross exposure / NAV: 1.982171064905681111603578857x
- Net exposure / NAV: 1.153451358654769576335769901x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | WENSTOCK_USDT | 15.4 | 9.706 | 9.818 | 2x |
| short | SNDKSTOCK_USDT | 0.460 | 86.28 | 86.87 | 2x |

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

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 109.90246452 USDT
- ROI: 9.9024645200%
- Realized gross P&L: 2.425960 USDT
- Unrealized P&L: 7.74106000 USDT
- Fees paid: 0.26455548 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -23.05325090870291679318317568%
- Gross exposure / NAV: 1.760368530814817436452516051x
- Net exposure / NAV: 0.05347614383051871528676798412x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.29 | 346.23 | 343.7 | 2x |
| short | ESPORTS_USDT | 15930 | 0.00642 | 0.005888 | 2x |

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

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 98.90315160 USDT
- ROI: -1.096848400%
- Realized gross P&L: -0.737670 USDT
- Unrealized P&L: 0.12872000 USDT
- Fees paid: 0.48789840 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.99140811263198660550461370%
- Gross exposure / NAV: 1.968990440138815556207209882x
- Net exposure / NAV: 1.645130992974343195753127042x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.52 | 346.23 | 343.7 | 2x |
| short | ESPORTS_USDT | 2720 | 0.006419 | 0.005888 | 2x |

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

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 84.93930120000000000000000000 USDT
- ROI: -15.06069880000000000000000000%
- Realized gross P&L: -14.86200000000000000000000000 USDT
- Unrealized P&L: -0.07434000000000000000000000 USDT
- Fees paid: 0.12435880 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -34.68079393624447018407224622%
- Gross exposure / NAV: 1.970169964148468883330064411x
- Net exposure / NAV: -0.03029057178068707727960446183x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | CMCSASTOCK_USDT | 3.0 | 27.477 | 27.462 | 2x |
| short | SNDKSTOCK_USDT | 0.978 | 86.84 | 86.87 | 2x |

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

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 79.61410708000000000000000000 USDT
- ROI: -20.38589292000000000000000000%
- Realized gross P&L: -20.15520000000000000000000000 USDT
- Unrealized P&L: -0.09180000000000000000000000 USDT
- Fees paid: 0.13889292 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -40.71679713703750428853564778%
- Gross exposure / NAV: 1.986920481831773374704286139x
- Net exposure / NAV: 1.048541559551960750320833718x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | CMCSASTOCK_USDT | 4.4 | 27.477 | 27.462 | 2x |
| short | SNDKSTOCK_USDT | 0.430 | 86.81 | 86.87 | 2x |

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

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 95.73248000 USDT
- ROI: -4.26752000%
- Realized gross P&L: -9.756790 USDT
- Unrealized P&L: 5.59480000 USDT
- Fees paid: 0.10553000 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -20.07731071323794924598195727%
- Gross exposure / NAV: 1.784995019454212405235924109x
- Net exposure / NAV: 0.05671220467703333288764690939x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | QNT_USDT | 0.78 | 115.43 | 113.02 | 2x |
| short | ESPORTS_USDT | 14050 | 0.00642 | 0.005888 | 2x |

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

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 87.73367760000000000000000001 USDT
- ROI: -12.26632239999999999999999999%
- Realized gross P&L: -14.17187999999999999999999999 USDT
- Unrealized P&L: 2.03595000000000000000000000 USDT
- Fees paid: 0.13039240 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -21.14417765230996687344092432%
- Gross exposure / NAV: 1.868197076466791128792257535x
- Net exposure / NAV: 0.7340009191635664432696709387x
- Open positions: 2
- Closed trades: 6
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | QNT_USDT | 1.01 | 115.43 | 113.02 | 2x |
| short | ESPORTS_USDT | 8450 | 0.006417 | 0.005888 | 2x |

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
