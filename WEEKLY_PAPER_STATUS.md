# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-14T11:42:02.723000+00:00
- Latest completed daily bar: 2026-12-13T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-13T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: WEEKLY_DECISION_OR_RETRY
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 104.84253942 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 100.32818272 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 89.54051424 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 94.04634544 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 95.27827300000000000000000000 | 2026-12-13 | PAIR_REBUILT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 94.92486960000000000000000001 | 2026-12-13 | PAIR_REBUILT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 86.0645808 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 86.20873180000000000000000001 | 2026-12-13 | WITHIN_DAILY_LIMIT |

## Btc Daily

- Decision status: PAIR_REBUILT
- Selected pair: ['BITO_USDT', 'CYS_USDT']
- Candidate pairs checked: 1
- Research candidates: 572 long / 54 short
- Executable candidates: 546 long / 51 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| BITO_USDT | 280.04599391182126 | 99.64418635324375 | long |
| BLEND_USDT | 25.248036112978937 | 96.19019116060447 | long |
| DODO_USDT | 17.809599960253028 | 94.68356582748638 | long |
| OPG_USDT | 17.49460166439691 | 94.59301682649887 | long |
| YB_USDT | 15.39470374175827 | 93.9004692262115 | long |
| APPSTOCK_USDT | 13.73058199913501 | 93.21140196593237 | long |
| SI_USDT | 13.6572003787313 | 93.17741468929445 | long |
| SENT_USDT | 13.482834894845352 | 93.09527445931242 | long |
| CLAUDIA_USDT | 12.796170279382356 | 92.75161164475878 | long |
| STRCSTOCK_USDT | 12.594537909673013 | 92.64410451723803 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| CYS_USDT | -216.58496015829533 | 99.5404094109848 | short |
| RVN_USDT | -148.5537648952333 | 99.3313441485739 | short |
| ANSEM_USDT | -106.26939600276773 | 99.06776766042927 | short |
| SNDKSTOCK_USDT | -98.49121944975795 | 98.99488617635751 | short |
| SNDKSTOCK_USDC | -98.03507747072841 | 98.99025675998934 | short |
| H_USDT | -97.39563203641899 | 98.98369472373543 | short |
| HUMA_USDT | -95.3131173992969 | 98.96171982902996 | short |
| US_USDT | -95.16996048064848 | 98.96017426335408 | short |
| ANTHROPIC_USDT | -91.79707498106052 | 98.92237982694596 | short |
| AKE_USDT | -69.88745367714243 | 98.58931313211713 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| BITO_USDT | 280.04599391182126 | 99.64418635324375 | long |
| BLEND_USDT | 25.248036112978937 | 96.19019116060447 | long |
| DODO_USDT | 17.809599960253028 | 94.68356582748638 | long |
| OPG_USDT | 17.49460166439691 | 94.59301682649887 | long |
| YB_USDT | 15.39470374175827 | 93.9004692262115 | long |
| APPSTOCK_USDT | 13.73058199913501 | 93.21140196593237 | long |
| SI_USDT | 13.6572003787313 | 93.17741468929445 | long |
| SENT_USDT | 13.482834894845352 | 93.09527445931242 | long |
| CLAUDIA_USDT | 12.796170279382356 | 92.75161164475878 | long |
| STRCSTOCK_USDT | 12.594537909673013 | 92.64410451723803 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| CYS_USDT | -216.58496015829533 | 99.5404094109848 | short |
| RVN_USDT | -148.5537648952333 | 99.3313441485739 | short |
| ANSEM_USDT | -106.26939600276773 | 99.06776766042927 | short |
| SNDKSTOCK_USDT | -98.49121944975795 | 98.99488617635751 | short |
| H_USDT | -97.39563203641899 | 98.98369472373543 | short |
| HUMA_USDT | -95.3131173992969 | 98.96171982902996 | short |
| US_USDT | -95.16996048064848 | 98.96017426335408 | short |
| ANTHROPIC_USDT | -91.79707498106052 | 98.92237982694596 | short |
| AKE_USDT | -69.88745367714243 | 98.58931313211713 | short |
| KEYENCESTOCK_USDT | -48.69755859764131 | 97.98782872193755 | short |
- Inverse-volatility weights (long / short): 0.3927577917840323638230460328 / 0.6072422082159676361769539672
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 104.84253942 USDT
- ROI: 4.8425394200%
- Realized gross P&L: 5.31480 USDT
- Unrealized P&L: -0.41155000 USDT
- Fees paid: 0.06071058 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -4.837362497289805411148928750%
- Gross exposure / NAV: 2.006689757457994239033474949x
- Net exposure / NAV: -0.009885777335552447075589920884x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 0.79 | 132.51 | 132.5 | 2x |
| short | ANTHROPIC_USDT | 0.897 | 117.4 | 117.85 | 2x |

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

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 100.32818272 USDT
- ROI: 0.3281827200%
- Realized gross P&L: 0.51400 USDT
- Unrealized P&L: -0.07500000 USDT
- Fees paid: 0.11081728 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -2.328541888779967479751502300%
- Gross exposure / NAV: 1.992238816463235147094270024x
- Net exposure / NAV: 1.705625432064040479811453720x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 1.40 | 132.51 | 132.5 | 2x |
| short | ANTHROPIC_USDT | 0.122 | 117.35 | 117.85 | 2x |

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

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 89.54051424 USDT
- ROI: -10.4594857600%
- Realized gross P&L: -10.269280 USDT
- Unrealized P&L: -0.07776000 USDT
- Fees paid: 0.11244576 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -23.05325090870291679318317568%
- Gross exposure / NAV: 1.987964459561718952218516988x
- Net exposure / NAV: -0.01343927952853356317735617240x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.26 | 339.92 | 340 | 2x |
| short | ESPORTS_USDT | 12320 | 0.007265 | 0.007273 | 2x |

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

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 94.04634544 USDT
- ROI: -5.9536545600%
- Realized gross P&L: -5.767870 USDT
- Unrealized P&L: 0.02537000 USDT
- Fees paid: 0.21115456 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -8.019777714913435439761918860%
- Gross exposure / NAV: 1.969247918497320824761226362x
- Net exposure / NAV: 1.645990913052112745658221932x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.50 | 339.92 | 340 | 2x |
| short | ESPORTS_USDT | 2090 | 0.007266 | 0.007273 | 2x |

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

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 95.27827300000000000000000000 USDT
- ROI: -4.72172700000000000000000000%
- Realized gross P&L: -4.640300000000000000000000005 USDT
- Unrealized P&L: -0.02300000000000000000000000 USDT
- Fees paid: 0.0584270 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -10.48716044192440603439525974%
- Gross exposure / NAV: 1.987777423295655243457236048x
- Net exposure / NAV: -0.006381307939953949417198189560x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 7.6 | 12.4 | 12.42 | 2x |
| short | CYS_USDT | 2500 | 0.03793 | 0.038 | 2x |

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

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 94.92486960000000000000000001 USDT
- ROI: -5.075130399999999999999999990%
- Realized gross P&L: -4.844699999999999999999999990 USDT
- Unrealized P&L: -0.18400000000000000000000000 USDT
- Fees paid: 0.0464304 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.07869084640113609693767487%
- Gross exposure / NAV: 2.002004330380454902410526988x
- Net exposure / NAV: -0.4319205301283869237993664834x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 6.0 | 12.4 | 12.42 | 2x |
| short | CYS_USDT | 3040 | 0.0379 | 0.038 | 2x |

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

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 86.0645808 USDT
- ROI: -13.935419200%
- Realized gross P&L: -13.923240 USDT
- Unrealized P&L: 0.0414400 USDT
- Fees paid: 0.0536192 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -17.78857179068997884886540209%
- Gross exposure / NAV: 1.954100728043051131668325049x
- Net exposure / NAV: -0.04362840049991854488879355583x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | INJ_USDT | 17 | 4.828 | 4.836 | 2x |
| short | ESPORTS_USDT | 11820 | 0.007265 | 0.007273 | 2x |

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

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 86.20873180000000000000000001 USDT
- ROI: -13.79126819999999999999999999%
- Realized gross P&L: -13.780750 USDT
- Unrealized P&L: 0.05352000000000000000000001 USDT
- Fees paid: 0.0640382 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -16.03340495245446670284104156%
- Gross exposure / NAV: 1.977376611866595165479513526x
- Net exposure / NAV: 0.4908652420287662786381460259x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | INJ_USDT | 22 | 4.830363636363636363636363636 | 4.836 | 2x |
| short | ESPORTS_USDT | 8810 | 0.007265 | 0.007273 | 2x |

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
