# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-17T03:58:54.315000+00:00
- Latest completed daily bar: 2026-12-16T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-13T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: FIVE_MINUTE_WEEKLY_PORTFOLIO_SNAPSHOT
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 86.90154124 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 91.77568152 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 90.73707424 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 89.26186544 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 93.90527300000000000000000000 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 94.81126960000000000000000001 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 90.1455408 | 2026-12-13 | WITHIN_DAILY_LIMIT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 89.36241180000000000000000001 | 2026-12-13 | WITHIN_DAILY_LIMIT |

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 86.90154124 USDT
- ROI: -13.0984587600%
- Realized gross P&L: -13.01757 USDT
- Unrealized P&L: 0E-8 USDT
- Fees paid: 0.08088876 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -18.01097701274245323297929107%
- Gross exposure / NAV: 0E+8x
- Net exposure / NAV: 0E+8x
- Open positions: 0
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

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
| 2026-12-17T03:58:54.315000+00:00 | 86.90154124 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 91.77568152 USDT
- ROI: -8.2243184800%
- Realized gross P&L: -8.07772 USDT
- Unrealized P&L: 0E-8 USDT
- Fees paid: 0.14659848 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -9.580143838291444988657673450%
- Gross exposure / NAV: 0E+8x
- Net exposure / NAV: 0E+8x
- Open positions: 0
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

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
| 2026-12-17T03:58:54.315000+00:00 | 91.77568152 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 90.73707424 USDT
- ROI: -9.2629257600%
- Realized gross P&L: -10.269280 USDT
- Unrealized P&L: 1.11880000 USDT
- Fees paid: 0.11244576 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -23.05325090870291679318317568%
- Gross exposure / NAV: 1.885866405030782266492440081x
- Net exposure / NAV: -0.00007494180363380427197693166440x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.26 | 339.92 | 329.06 | 2x |
| short | ESPORTS_USDT | 12320 | 0.007265 | 0.006945 | 2x |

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
| 2026-12-17T03:58:54.315000+00:00 | 90.73707424 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 89.26186544 USDT
- ROI: -10.7381345600%
- Realized gross P&L: -5.767870 USDT
- Unrealized P&L: -4.75911000 USDT
- Fees paid: 0.21115456 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -11.76538136311092001393816317%
- Gross exposure / NAV: 2.005840334138551250066727263x
- Net exposure / NAV: 1.680616344510937659830291801x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.50 | 339.92 | 329.06 | 2x |
| short | ESPORTS_USDT | 2090 | 0.007266 | 0.006945 | 2x |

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
| 2026-12-17T03:58:54.315000+00:00 | 89.26186544 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 93.90527300000000000000000000 USDT
- ROI: -6.09472700000000000000000000%
- Realized gross P&L: -4.640300000000000000000000005 USDT
- Unrealized P&L: -1.39600000000000000000000000 USDT
- Fees paid: 0.0584270 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -13.06023721975815417586493777%
- Gross exposure / NAV: 1.953766749605211200440256427x
- Net exposure / NAV: -0.02109572696732376253248313330x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 7.6 | 12.4 | 11.94 | 2x |
| short | CYS_USDT | 2500 | 0.03793 | 0.03709 | 2x |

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
| 2026-12-17T03:58:54.315000+00:00 | 93.90527300000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 94.81126960000000000000000001 USDT
- ROI: -5.188730399999999999999999990%
- Realized gross P&L: -4.844699999999999999999999990 USDT
- Unrealized P&L: -0.29760000000000000000000000 USDT
- Fees paid: 0.0464304 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -13.38708356965638870545225271%
- Gross exposure / NAV: 1.944848969726273974502288491x
- Net exposure / NAV: -0.4336362140645778252504278246x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 6.0 | 12.4 | 11.94 | 2x |
| short | CYS_USDT | 3040 | 0.0379 | 0.03709 | 2x |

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
| 2026-12-17T03:58:54.315000+00:00 | 94.81126960000000000000000001 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 90.1455408 USDT
- ROI: -9.854459200%
- Realized gross P&L: -13.923240 USDT
- Unrealized P&L: 4.1224000 USDT
- Fees paid: 0.0536192 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -17.78857179068997884886540209%
- Gross exposure / NAV: 1.824892263556091506636121928x
- Net exposure / NAV: 0.003617483428531386657342012418x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | INJ_USDT | 17 | 4.828 | 4.848 | 2x |
| short | ESPORTS_USDT | 11820 | 0.007265 | 0.006945 | 2x |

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
| 2026-12-17T03:58:54.315000+00:00 | 90.1455408 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 89.36241180000000000000000001 USDT
- ROI: -10.63758819999999999999999999%
- Realized gross P&L: -13.780750 USDT
- Unrealized P&L: 3.20720000000000000000000001 USDT
- Fees paid: 0.0640382 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -16.03340495245446670284104156%
- Gross exposure / NAV: 1.878210834054503439442756848x
- Net exposure / NAV: 0.5088330662087166273191386716x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | INJ_USDT | 22 | 4.830363636363636363636363636 | 4.848 | 2x |
| short | ESPORTS_USDT | 8810 | 0.007265 | 0.006945 | 2x |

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
| 2026-12-17T03:58:54.315000+00:00 | 89.36241180000000000000000001 |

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
