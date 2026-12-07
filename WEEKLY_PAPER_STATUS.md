# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-07T20:23:14.082000+00:00
- Latest completed daily bar: 2026-12-06T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-06T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: WEEKLY_DECISION_OR_RETRY
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 100.00925800 | 2026-12-06 | PAIR_REBUILT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 99.94331496 | 2026-12-06 | PAIR_REBUILT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 99.96181808 | 2026-12-06 | PAIR_REBUILT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 99.89149072 | 2026-12-06 | PAIR_REBUILT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 99.72371300000000000000000000 | 2026-12-06 | PAIR_REBUILT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 99.77336100000000000000000001 | 2026-12-06 | PAIR_REBUILT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 100.1724040 | 2026-12-06 | PAIR_REBUILT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 100.1331286 | 2026-12-06 | PAIR_REBUILT |

## Usd Daily

- Decision status: PAIR_REBUILT
- Selected pair: ['DISSTOCK_USDT', 'SNDKSTOCK_USDT']
- Candidate pairs checked: 1
- Research candidates: 27 long / 520 short
- Executable candidates: 19 long / 457 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| INDA_USDT | 29.53751284686529 | 96.7253390771716 | long |
| DISSTOCK_USDT | 20.880327868852486 | 95.42968457331236 | long |
| WENSTOCK_USDT | 16.85608279632884 | 94.39966754519308 | long |
| MCDSTOCK_USDT | 15.749624651462081 | 94.02971695898445 | long |
| TAKEDASTOCK_USDT | 11.95722793719544 | 92.28229984957377 | long |
| APPSTOCK_USDT | 10.575587682850474 | 91.3611297551525 | long |
| TGTSTOCK_USDT | 10.422114962702944 | 91.24505397410779 | long |
| RBLXSTOCK_USDT | 10.226333752469912 | 91.09237243387682 | long |
| REGNSTOCK_USDT | 7.974899711620561 | 88.85781421373193 | long |
| TSTOCK_USDT | 7.827529021558871 | 88.67180161563027 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| SNDKSTOCK_USD1 | -300.0429868445444 | 99.66782152592832 | short |
| SNDKSTOCK_USDT | -296.9563000728352 | 99.66438031357097 | short |
| SNDKSTOCK_USDC | -296.9336634384342 | 99.66435481359875 | short |
| UAI_USDT | -247.6047971306878 | 99.59775514730944 | short |
| CYS_USDT | -241.9413416163899 | 99.58837800378207 | short |
| ANTHROPIC_USDT | -227.05832589180818 | 99.5615156797764 | short |
| KEYENCESTOCK_USDT | -221.92887931034343 | 99.5514264445712 | short |
| ANSEM_USDT | -172.78906146289634 | 99.42458979202583 | short |
| SOXX_USDT | -119.13937890999291 | 99.16763345285047 | short |
| PLAY_USDT | -93.29376419725935 | 98.9394844839283 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| DISSTOCK_USDT | 20.880327868852486 | 95.42968457331236 | long |
| MCDSTOCK_USDT | 15.749624651462081 | 94.02971695898445 | long |
| TAKEDASTOCK_USDT | 11.95722793719544 | 92.28229984957377 | long |
| APPSTOCK_USDT | 10.575587682850474 | 91.3611297551525 | long |
| TGTSTOCK_USDT | 10.422114962702944 | 91.24505397410779 | long |
| RBLXSTOCK_USDT | 10.226333752469912 | 91.09237243387682 | long |
| VZSTOCK_USDT | 7.596287703016229 | 88.36707152496625 | long |
| TMUSSTOCK_USDT | 7.566522629065261 | 88.32665197653117 | long |
| BWET_USDT | 6.504447436797089 | 86.67456853523113 | long |
| ZSSTOCK_USDT | 6.487199708808544 | 86.64387168912404 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| SNDKSTOCK_USDT | -296.9563000728352 | 99.66438031357097 | short |
| UAI_USDT | -247.6047971306878 | 99.59775514730944 | short |
| CYS_USDT | -241.9413416163899 | 99.58837800378207 | short |
| ANTHROPIC_USDT | -227.05832589180818 | 99.5615156797764 | short |
| KEYENCESTOCK_USDT | -221.92887931034343 | 99.5514264445712 | short |
| ANSEM_USDT | -172.78906146289634 | 99.42458979202583 | short |
| SOXX_USDT | -119.13937890999291 | 99.16763345285047 | short |
| PLAY_USDT | -93.29376419725935 | 98.9394844839283 | short |
| LONGXIA_USDT | -77.98435462842234 | 98.7339264785989 | short |
| US_USDT | -77.16731942799858 | 98.72069298612558 | short |
- Inverse-volatility weights (long / short): 0.9272488450662758614880217461 / 0.0727511549337241385119782539
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## Usd Weekly

- Decision status: PAIR_REBUILT
- Selected pair: ['AAPLSTOCK_USDT', 'ESPORTS_USDT']
- Candidate pairs checked: 1
- Research candidates: 13 long / 67 short
- Executable candidates: 11 long / 67 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| AAPLSTOCK_USDT | 17.583245706274088 | 94.61880870647704 | long |
| PROM_USDT | 8.444893591725123 | 89.4122682242167 | long |
| MSFTSTOCK_USDT | 7.842546290039191 | 88.69104025922417 | long |
| VSTOCK_USDT | 6.8986914135215995 | 87.33967504682964 | long |
| LLYSTOCK_USDT | 6.202315372859141 | 86.11557605810553 | long |
| MASTOCK_USDT | 4.901802782611678 | 83.05602479726579 | long |
| PIEVERSE_USDT | 4.410456724266655 | 81.51727199822409 | long |
| DODO_USDT | 4.382808854787703 | 81.42233865297749 | long |
| SPOTSTOCK_USDT | 3.99625876431561 | 79.98502385140213 | long |
| GMX_USDT | 2.86127990884922 | 74.101851624167 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -404.32217000772994 | 99.75328267881795 | short |
| GUA_USDT | -233.05085980763792 | 99.57274243691226 | short |
| RIVER_USDT | -97.53865380144191 | 98.98516981770928 | short |
| GUN_USDT | -62.33797821129984 | 98.42116842336847 | short |
| TRIA_USDT | -53.10976226605952 | 98.1519046506193 | short |
| HOME_USDT | -30.578758427458215 | 96.83331438664008 | short |
| BARD_USDT | -28.96331501559481 | 96.66258556678545 | short |
| BEAT_USDT | -25.576404362612863 | 96.23726375338126 | short |
| RAVE_USDT | -21.54657123512913 | 95.56473581028618 | short |
| CHZ_USDT | -21.158584831016192 | 95.4870764192474 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| AAPLSTOCK_USDT | 17.583245706274088 | 94.61880870647704 | long |
| PROM_USDT | 8.444893591725123 | 89.4122682242167 | long |
| MSFTSTOCK_USDT | 7.842546290039191 | 88.69104025922417 | long |
| VSTOCK_USDT | 6.8986914135215995 | 87.33967504682964 | long |
| LLYSTOCK_USDT | 6.202315372859141 | 86.11557605810553 | long |
| PIEVERSE_USDT | 4.410456724266655 | 81.51727199822409 | long |
| DODO_USDT | 4.382808854787703 | 81.42233865297749 | long |
| GMX_USDT | 2.86127990884922 | 74.101851624167 | long |
| COPSTOCK_USDT | 2.847994607347486 | 74.01243759306296 | long |
| CVXSTOCK_USDT | 2.728140605111133 | 73.17697732137464 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -404.32217000772994 | 99.75328267881795 | short |
| GUA_USDT | -233.05085980763792 | 99.57274243691226 | short |
| RIVER_USDT | -97.53865380144191 | 98.98516981770928 | short |
| GUN_USDT | -62.33797821129984 | 98.42116842336847 | short |
| TRIA_USDT | -53.10976226605952 | 98.1519046506193 | short |
| HOME_USDT | -30.578758427458215 | 96.83331438664008 | short |
| BARD_USDT | -28.96331501559481 | 96.66258556678545 | short |
| BEAT_USDT | -25.576404362612863 | 96.23726375338126 | short |
| RAVE_USDT | -21.54657123512913 | 95.56473581028618 | short |
| CHZ_USDT | -21.158584831016192 | 95.4870764192474 | short |
- Inverse-volatility weights (long / short): 0.9151888331977034793801649829 / 0.0848111668022965206198350171
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## Btc Daily

- Decision status: PAIR_REBUILT
- Selected pair: ['BITO_USDT', 'CYS_USDT']
- Candidate pairs checked: 1
- Research candidates: 460 long / 60 short
- Executable candidates: 367 long / 58 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| BITO_USDT | 220.3944373324825 | 99.54831746811314 | long |
| DODO_USDT | 16.155365204925477 | 94.17091977900365 | long |
| TA_USDT | 12.935283694779578 | 92.8239709940414 | long |
| FASTRETAILSTOCK_USDT | 11.65853510107324 | 92.10019175192542 | long |
| SIREN_USDT | 11.657674131818712 | 92.09965441055074 | long |
| SHELL_USDT | 11.477798265957404 | 91.98576560795782 | long |
| APPSTOCK_USDT | 11.340968958204446 | 91.89690855404683 | long |
| STRCSTOCK_USDT | 11.296209071475328 | 91.86741219031649 | long |
| LUNC_USDT | 11.290191979877774 | 91.86343059866552 | long |
| KGEN_USDT | 11.137854812570966 | 91.7613119003177 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| CYS_USDT | -277.153052293952 | 99.64048569959851 | short |
| RVN_USDT | -154.98630099211323 | 99.35891806290698 | short |
| UAI_USDT | -103.48942747692737 | 99.04296537540048 | short |
| ANSEM_USDT | -101.70191903753732 | 99.02630835979365 | short |
| SNDKSTOCK_USD1 | -98.11744201014304 | 98.99109583568786 | short |
| SNDKSTOCK_USDT | -96.27346317905193 | 98.9719703942695 | short |
| SNDKSTOCK_USDC | -96.12025533966981 | 98.97034867082816 | short |
| ANTHROPIC_USDT | -79.84661752860995 | 98.76308987244133 | short |
| US_USDT | -72.38578373269037 | 98.63733825662675 | short |
| ZIL_USDT | -55.21329387014247 | 98.22106136973562 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| BITO_USDT | 220.3944373324825 | 99.54831746811314 | long |
| DODO_USDT | 16.155365204925477 | 94.17091977900365 | long |
| TA_USDT | 12.935283694779578 | 92.8239709940414 | long |
| FASTRETAILSTOCK_USDT | 11.65853510107324 | 92.10019175192542 | long |
| SIREN_USDT | 11.657674131818712 | 92.09965441055074 | long |
| SHELL_USDT | 11.477798265957404 | 91.98576560795782 | long |
| APPSTOCK_USDT | 11.340968958204446 | 91.89690855404683 | long |
| STRCSTOCK_USDT | 11.296209071475328 | 91.86741219031649 | long |
| LUNC_USDT | 11.290191979877774 | 91.86343059866552 | long |
| KGEN_USDT | 11.137854812570966 | 91.7613119003177 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| CYS_USDT | -277.153052293952 | 99.64048569959851 | short |
| RVN_USDT | -154.98630099211323 | 99.35891806290698 | short |
| UAI_USDT | -103.48942747692737 | 99.04296537540048 | short |
| ANSEM_USDT | -101.70191903753732 | 99.02630835979365 | short |
| SNDKSTOCK_USDT | -96.27346317905193 | 98.9719703942695 | short |
| ANTHROPIC_USDT | -79.84661752860995 | 98.76308987244133 | short |
| US_USDT | -72.38578373269037 | 98.63733825662675 | short |
| ZIL_USDT | -55.21329387014247 | 98.22106136973562 | short |
| HUMA_USDT | -51.17795113434893 | 98.08348166560779 | short |
| KEYENCESTOCK_USDT | -45.6747572750813 | 97.85751430027494 | short |
- Inverse-volatility weights (long / short): 0.3982158909660929269065664732 / 0.6017841090339070730934335268
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## Btc Weekly

- Decision status: PAIR_REBUILT
- Selected pair: ['PROM_USDT', 'ESPORTS_USDT']
- Candidate pairs checked: 1
- Research candidates: 28 long / 122 short
- Executable candidates: 22 long / 121 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| PROM_USDT | 8.170776027479079 | 89.09579737850292 | long |
| ZAMA_USDT | 7.791649093861889 | 88.62556968182255 | long |
| KOMA_USDT | 7.173036971657115 | 87.76464607381746 | long |
| ZEC_USDT | 7.1079348646442995 | 87.66640313847822 | long |
| ZEC_USDC | 7.0978452388874125 | 87.65103591758204 | long |
| ARB_USDT | 7.075169757744734 | 87.61635940791314 | long |
| ARB_USDC | 7.067938052481578 | 87.60525931786978 | long |
| RAY_USDT | 6.0657899594181135 | 85.84730078669996 | long |
| STX_USDT | 5.761903346598343 | 85.21126451026453 | long |
| BTR_USDT | 5.002138007550884 | 83.3392701277117 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -473.43663041239716 | 99.78922369482079 | short |
| RIVER_USDT | -96.70269302840582 | 98.97648675895836 | short |
| GUN_USDT | -81.37369542009893 | 98.78602022781655 | short |
| TRIA_USDT | -66.66315649070445 | 98.52209082185313 | short |
| GUA_USDT | -65.26328780109554 | 98.49086872507485 | short |
| BSB_USDT | -56.74622071956349 | 98.26828494135339 | short |
| HOME_USDT | -53.394937132662555 | 98.16159361015323 | short |
| RESOLV_USDT | -44.49502733194259 | 97.80195757944323 | short |
| LAB_USDT | -36.5306485023107 | 97.33551100259183 | short |
| BARD_USDT | -35.68502555753662 | 97.2740921266864 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| PROM_USDT | 8.170776027479079 | 89.09579737850292 | long |
| ZAMA_USDT | 7.791649093861889 | 88.62556968182255 | long |
| KOMA_USDT | 7.173036971657115 | 87.76464607381746 | long |
| ZEC_USDT | 7.1079348646442995 | 87.66640313847822 | long |
| ARB_USDT | 7.075169757744734 | 87.61635940791314 | long |
| RAY_USDT | 6.0657899594181135 | 85.84730078669996 | long |
| STX_USDT | 5.761903346598343 | 85.21126451026453 | long |
| BTR_USDT | 5.002138007550884 | 83.3392701277117 | long |
| UNI_USDT | 4.946099673263116 | 83.18225299019892 | long |
| LIT_USDT | 4.7393700411219735 | 82.57648500035532 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -473.43663041239716 | 99.78922369482079 | short |
| RIVER_USDT | -96.70269302840582 | 98.97648675895836 | short |
| GUN_USDT | -81.37369542009893 | 98.78602022781655 | short |
| TRIA_USDT | -66.66315649070445 | 98.52209082185313 | short |
| GUA_USDT | -65.26328780109554 | 98.49086872507485 | short |
| BSB_USDT | -56.74622071956349 | 98.26828494135339 | short |
| HOME_USDT | -53.394937132662555 | 98.16159361015323 | short |
| RESOLV_USDT | -44.49502733194259 | 97.80195757944323 | short |
| LAB_USDT | -36.5306485023107 | 97.33551100259183 | short |
| BARD_USDT | -35.68502555753662 | 97.2740921266864 | short |
- Inverse-volatility weights (long / short): 0.5705666461148963052334157420 / 0.4294333538851036947665842580
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 100.00925800 USDT
- ROI: 0.00925800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 0.02916000 USDT
- Fees paid: 0.01990200 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: 0%
- Gross exposure / NAV: 1.994326965209560898851984283x
- Net exposure / NAV: -0.004611173097594624689646232552x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 0.75 | 132.68 | 132.66 | 2x |
| short | SNDKSTOCK_USDT | 1.104 | 90.58 | 90.54 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:23:34.295000+00:00 | 100.00925800 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 99.94331496 USDT
- ROI: -0.0566850400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.01980000 USDT
- Fees paid: 0.03688504 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -0.0566850400%
- Gross exposure / NAV: 1.989966013030472728678440465x
- Net exposure / NAV: 1.700073687449760371646572008x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 1.39 | 132.68 | 132.66 | 2x |
| short | SNDKSTOCK_USDT | 0.160 | 90.59 | 90.54 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:23:34.295000+00:00 | 99.94331496 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 99.96181808 USDT
- ROI: -0.0381819200%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 0.00084000 USDT
- Fees paid: 0.03902192 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -0.0381819200%
- Gross exposure / NAV: 1.975636335885258640746002726x
- Net exposure / NAV: -0.02407519237069082327358966339x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.28 | 348.41 | 348.36 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006736 | 0.006735 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:23:47.793000+00:00 | 99.96181808 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 99.89149072 USDT
- ROI: -0.1085092800%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.03604000 USDT
- Fees paid: 0.07246928 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -0.1085092800%
- Gross exposure / NAV: 1.982671882984989454565224652x
- Net exposure / NAV: 1.644207617847831833818487237x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.52 | 348.41 | 348.36 | 2x |
| short | ESPORTS_USDT | 2510 | 0.006731 | 0.006735 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:23:47.793000+00:00 | 99.89149072 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 99.72371300000000000000000000 USDT
- ROI: -0.27628700000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.25630000000000000000000000 USDT
- Fees paid: 0.0199870 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -0.27628700000000000000000000%
- Gross exposure / NAV: 2.001509911689710149480695730x
- Net exposure / NAV: -0.002025596459690585327483745015x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 7.9 | 12.65 | 12.62 | 2x |
| short | CYS_USDT | 2700 | 0.03699285185185185185185185185 | 0.037 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:24:01.331000+00:00 | 99.72371300000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 99.77336100000000000000000001 USDT
- ROI: -0.2266389999999999999999999900%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -0.21069999999999999999999999 USDT
- Fees paid: 0.0159390 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -0.2266389999999999999999999900%
- Gross exposure / NAV: 2.002097533829696285364186539x
- Net exposure / NAV: -0.4083655155207210068827890843x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 6.3 | 12.65 | 12.62 | 2x |
| short | CYS_USDT | 3250 | 0.03699332307692307692307692308 | 0.037 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:24:01.331000+00:00 | 99.77336100000000000000000001 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 100.1724040 USDT
- ROI: 0.17240400%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 0.1916400 USDT
- Fees paid: 0.0192360 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: 0%
- Gross exposure / NAV: 1.956700569949384463210047350x
- Net exposure / NAV: -0.03880709501590877263961839231x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 20 | 4.809 | 4.803 | 2x |
| short | ESPORTS_USDT | 14840 | 0.006756 | 0.006735 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:24:14.819000+00:00 | 100.1724040 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 100.1331286 USDT
- ROI: 0.133128600%
- Realized gross P&L: 0 USDT
- Unrealized P&L: 0.1552500 USDT
- Fees paid: 0.0221214 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: 0%
- Gross exposure / NAV: 1.960792124895216746478447693x
- Net exposure / NAV: 0.2456504689697671146170499261x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | PROM_USDT | 23 | 4.809 | 4.803 | 2x |
| short | ESPORTS_USDT | 12750 | 0.006758 | 0.006735 | 2x |

### Daily NAV from five-minute snapshots

| UTC observation | NAV (USDT) |
|---|---:|
| 2026-12-07T20:24:14.819000+00:00 | 100.1331286 |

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
