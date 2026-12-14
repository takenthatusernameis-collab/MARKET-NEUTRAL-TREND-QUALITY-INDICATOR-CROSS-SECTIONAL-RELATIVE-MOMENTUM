# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-14T11:34:05.275000+00:00
- Latest completed daily bar: 2026-12-13T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-13T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: WEEKLY_DECISION_OR_RETRY
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 105.29103942 | 2026-12-13 | PAIR_REBUILT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 100.38918272 | 2026-12-13 | PAIR_REBUILT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 89.53271424 | 2026-12-13 | PAIR_REBUILT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 94.03134544 | 2026-12-13 | PAIR_REBUILT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 94.74371300000000000000000000 | 2026-12-06 | WEEKLY_CLOSE_PENDING_RETRY |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 94.45286100000000000000000001 | 2026-12-06 | WEEKLY_CLOSE_PENDING_RETRY |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 85.9455808 | 2026-12-13 | PAIR_REBUILT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 86.05473180000000000000000001 | 2026-12-13 | PAIR_REBUILT |

## Usd Daily

- Decision status: PAIR_REBUILT
- Selected pair: ['DISSTOCK_USDT', 'ANTHROPIC_USDT']
- Candidate pairs checked: 1
- Research candidates: 54 long / 491 short
- Executable candidates: 32 long / 361 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| DISSTOCK_USDT | 32.15395480225981 | 96.98376858518297 | long |
| INDA_USDT | 27.623762376237412 | 96.5063991698374 | long |
| MCDSTOCK_USDT | 24.28508530544854 | 96.04509936225323 | long |
| WENSTOCK_USDT | 22.74367259019928 | 95.78835162841332 | long |
| APPSTOCK_USDT | 11.37247408951422 | 91.91754217656832 | long |
| BBSTOCK_USDT | 10.797927461139903 | 91.52393500219587 | long |
| REGNSTOCK_USDT | 10.092839241523887 | 90.98517540706175 | long |
| INNOVENTSTOCK_USDT | 9.297709923664119 | 90.28910303928836 | long |
| SI_USDT | 9.102660343848983 | 90.10161713880788 | long |
| FIGHT_USDT | 8.969543365793347 | 89.96945032175582 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ANTHROPIC_USDT | -370.99160565756085 | 99.73117672958445 | short |
| SNDKSTOCK_USDT | -346.39153528370474 | 99.71214036657994 | short |
| SNDKSTOCK_USDC | -345.4861899356804 | 99.7113882085212 | short |
| UAI_USDT | -310.8721995209284 | 99.67935583821318 | short |
| KEYENCESTOCK_USDT | -286.04395604395603 | 99.65162130086902 | short |
| CYS_USDT | -280.34573364679767 | 99.64456542950269 | short |
| ANSEM_USDT | -158.07493857493844 | 99.37136546525906 | short |
| SOXX_USDT | -129.61501269188977 | 99.23439122395608 | short |
| H_USDT | -115.91314167124469 | 99.14466416203923 | short |
| AKE_USDT | -104.19853709508867 | 99.04941643903649 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| DISSTOCK_USDT | 32.15395480225981 | 96.98376858518297 | long |
| MCDSTOCK_USDT | 24.28508530544854 | 96.04509936225323 | long |
| APPSTOCK_USDT | 11.37247408951422 | 91.91754217656832 | long |
| BBSTOCK_USDT | 10.797927461139903 | 91.52393500219587 | long |
| SI_USDT | 9.102660343848983 | 90.10161713880788 | long |
| FIGHT_USDT | 8.969543365793347 | 89.96945032175582 | long |
| RBLXSTOCK_USDT | 8.548160213222772 | 89.5267781680585 | long |
| NECSTOCK_USDT | 7.288490284005987 | 87.93507664562671 | long |
| AXONSTOCK_USDT | 6.653807405951297 | 86.93460722277334 | long |
| PLTRSTOCK_USDT | 6.608555410490754 | 86.85690060663566 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ANTHROPIC_USDT | -370.99160565756085 | 99.73117672958445 | short |
| SNDKSTOCK_USDT | -346.39153528370474 | 99.71214036657994 | short |
| UAI_USDT | -310.8721995209284 | 99.67935583821318 | short |
| CYS_USDT | -280.34573364679767 | 99.64456542950269 | short |
| ANSEM_USDT | -158.07493857493844 | 99.37136546525906 | short |
| SOXX_USDT | -129.61501269188977 | 99.23439122395608 | short |
| H_USDT | -115.91314167124469 | 99.14466416203923 | short |
| AKE_USDT | -104.19853709508867 | 99.04941643903649 | short |
| HUMA_USDT | -78.86441747913314 | 98.7478779266608 | short |
| TRUMPOFFICIAL_USDT | -78.71004566210036 | 98.7454529831295 | short |
- Inverse-volatility weights (long / short): 0.9282528871202601152419483183 / 0.0717471128797398847580516817
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## Usd Weekly

- Decision status: PAIR_REBUILT
- Selected pair: ['AAPLSTOCK_USDT', 'ESPORTS_USDT']
- Candidate pairs checked: 1
- Research candidates: 13 long / 68 short
- Executable candidates: 13 long / 68 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| AAPLSTOCK_USDT | 14.380433606291254 | 93.49823271828332 | long |
| PROM_USDT | 8.77199743095697 | 89.76667762076899 | long |
| VSTOCK_USDT | 7.058110705629996 | 87.59014319198512 | long |
| LLYSTOCK_USDT | 6.0609141095860695 | 85.83752776935248 | long |
| MASTOCK_USDT | 5.103832813803399 | 83.6168514029649 | long |
| TAKE_USDT | 4.929551524081408 | 83.13531814440354 | long |
| DODO_USDT | 4.867687672608587 | 82.9575114458089 | long |
| PIEVERSE_USDT | 4.555253636350426 | 81.99902172861077 | long |
| SPOTSTOCK_USDT | 4.527594329397823 | 81.90894735741325 | long |
| FOLKS_USDT | 3.523468743422434 | 77.89307151830998 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -374.1551039271117 | 99.73344358385852 | short |
| GUA_USDT | -55.52639741919473 | 98.23091503146027 | short |
| TRIA_USDT | -51.46469348752865 | 98.09395627130137 | short |
| HOME_USDT | -29.458627483171902 | 96.71685797217064 | short |
| BEAT_USDT | -24.231552005920623 | 96.03670832549123 | short |
| CHZ_USDT | -21.64611381377987 | 95.58423132453076 | short |
| LAB_USDT | -21.55796591069164 | 95.56697618943542 | short |
| RAVE_USDT | -20.318375310393773 | 95.30921101894454 | short |
| M_USDT | -19.17003665398978 | 95.0421508044102 | short |
| GWEI_USDT | -17.776259744434626 | 94.67412565861844 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| AAPLSTOCK_USDT | 14.380433606291254 | 93.49823271828332 | long |
| PROM_USDT | 8.77199743095697 | 89.76667762076899 | long |
| VSTOCK_USDT | 7.058110705629996 | 87.59014319198512 | long |
| LLYSTOCK_USDT | 6.0609141095860695 | 85.83752776935248 | long |
| MASTOCK_USDT | 5.103832813803399 | 83.6168514029649 | long |
| TAKE_USDT | 4.929551524081408 | 83.13531814440354 | long |
| DODO_USDT | 4.867687672608587 | 82.9575114458089 | long |
| PIEVERSE_USDT | 4.555253636350426 | 81.99902172861077 | long |
| SPOTSTOCK_USDT | 4.527594329397823 | 81.90894735741325 | long |
| FOLKS_USDT | 3.523468743422434 | 77.89307151830998 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -374.1551039271117 | 99.73344358385852 | short |
| GUA_USDT | -55.52639741919473 | 98.23091503146027 | short |
| TRIA_USDT | -51.46469348752865 | 98.09395627130137 | short |
| HOME_USDT | -29.458627483171902 | 96.71685797217064 | short |
| BEAT_USDT | -24.231552005920623 | 96.03670832549123 | short |
| CHZ_USDT | -21.64611381377987 | 95.58423132453076 | short |
| LAB_USDT | -21.55796591069164 | 95.56697618943542 | short |
| RAVE_USDT | -20.318375310393773 | 95.30921101894454 | short |
| M_USDT | -19.17003665398978 | 95.0421508044102 | short |
| GWEI_USDT | -17.776259744434626 | 94.67412565861844 | short |
- Inverse-volatility weights (long / short): 0.9189379758252130275709616836 / 0.0810620241747869724290383164
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## Btc Daily

- Decision status: WEEKLY_CLOSE_PENDING_RETRY
- Selected pair: None
- Candidate pairs checked: 0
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

## Btc Weekly

- Decision status: PAIR_REBUILT
- Selected pair: ['INJ_USDT', 'ESPORTS_USDT']
- Candidate pairs checked: 1
- Research candidates: 31 long / 112 short
- Executable candidates: 24 long / 112 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| INJ_USDC | 8.527473138319523 | 89.50403758182222 | long |
| INJ_USDT | 8.5151160732533 | 89.49040671389213 | long |
| PROM_USDT | 7.87345483710415 | 88.73043230221307 | long |
| KOMA_USDT | 7.514250188691492 | 88.25498455133271 | long |
| STX_USDT | 7.399855726032592 | 88.09503362181772 | long |
| ZAMA_USDT | 7.278819396168734 | 87.920983027329 | long |
| RAY_USDT | 7.164345357493492 | 87.75162053768135 | long |
| ZEC_USDT | 7.010403578124834 | 87.51623447873656 | long |
| ZEC_USDC | 7.001224543168867 | 87.50191305587391 | long |
| ARB_USDT | 6.714569352326381 | 87.03751364036356 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -476.59833202198416 | 99.79061903424865 | short |
| RIVER_USDT | -74.53267446563197 | 98.67606965187628 | short |
| GUN_USDT | -71.21399291444354 | 98.61522682842818 | short |
| HOME_USDT | -66.12027027171338 | 98.5101371076847 | short |
| TRIA_USDT | -57.48548502253121 | 98.29017404982663 | short |
| BSB_USDT | -47.49004700475596 | 97.93772111645525 | short |
| LAB_USDT | -46.04839967624153 | 97.87452919359342 | short |
| GUA_USDT | -45.923200053191216 | 97.86885805131274 | short |
| CHZ_USDT | -39.906089981878004 | 97.5553762277377 | short |
| BEAT_USDT | -31.50944550010716 | 96.92397091178715 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| INJ_USDT | 8.5151160732533 | 89.49040671389213 | long |
| PROM_USDT | 7.87345483710415 | 88.73043230221307 | long |
| KOMA_USDT | 7.514250188691492 | 88.25498455133271 | long |
| STX_USDT | 7.399855726032592 | 88.09503362181772 | long |
| ZAMA_USDT | 7.278819396168734 | 87.920983027329 | long |
| RAY_USDT | 7.164345357493492 | 87.75162053768135 | long |
| ZEC_USDT | 7.010403578124834 | 87.51623447873656 | long |
| ARB_USDT | 6.714569352326381 | 87.03751364036356 | long |
| LIT_USDT | 6.491188798875971 | 86.65098388455986 | long |
| PYTH_USDT | 5.20646737856885 | 83.88777481610497 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -476.59833202198416 | 99.79061903424865 | short |
| RIVER_USDT | -74.53267446563197 | 98.67606965187628 | short |
| GUN_USDT | -71.21399291444354 | 98.61522682842818 | short |
| HOME_USDT | -66.12027027171338 | 98.5101371076847 | short |
| TRIA_USDT | -57.48548502253121 | 98.29017404982663 | short |
| BSB_USDT | -47.49004700475596 | 97.93772111645525 | short |
| LAB_USDT | -46.04839967624153 | 97.87452919359342 | short |
| GUA_USDT | -45.923200053191216 | 97.86885805131274 | short |
| CHZ_USDT | -39.906089981878004 | 97.5553762277377 | short |
| BEAT_USDT | -31.50944550010716 | 96.92397091178715 | short |
- Inverse-volatility weights (long / short): 0.6281480512627817348245318595 / 0.3718519487372182651754681405
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 105.29103942 USDT
- ROI: 5.2910394200%
- Realized gross P&L: 5.31480 USDT
- Unrealized P&L: 0.03695000 USDT
- Fees paid: 0.06071058 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -4.837362497289805411148928750%
- Gross exposure / NAV: 1.993882396417129035119558515x
- Net exposure / NAV: -0.005584045928682503645474981673x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 0.79 | 132.51 | 132.5 | 2x |
| short | ANTHROPIC_USDT | 0.897 | 117.4 | 117.35 | 2x |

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
| 2026-12-14T11:35:01.387000+00:00 | 105.29103942 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 100.38918272 USDT
- ROI: 0.3891827200%
- Realized gross P&L: 0.51400 USDT
- Unrealized P&L: -0.01400000 USDT
- Fees paid: 0.11081728 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -2.328541888779967479751502300%
- Gross exposure / NAV: 1.990420626864926030149874698x
- Net exposure / NAV: 1.705196669221374850535290821x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | DISSTOCK_USDT | 1.40 | 132.51 | 132.5 | 2x |
| short | ANTHROPIC_USDT | 0.122 | 117.35 | 117.35 | 2x |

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
| 2026-12-14T11:35:01.387000+00:00 | 100.38918272 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 89.53271424 USDT
- ROI: -10.4672857600%
- Realized gross P&L: -10.269280 USDT
- Unrealized P&L: -0.08556000 USDT
- Fees paid: 0.11244576 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -23.05325090870291679318317568%
- Gross exposure / NAV: 1.988050530031602446368546505x
- Net exposure / NAV: -0.01352756933910641152478033039x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.26 | 339.92 | 339.97 | 2x |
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
| 2026-12-14T11:35:26.892000+00:00 | 89.53271424 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 94.03134544 USDT
- ROI: -5.9686545600%
- Realized gross P&L: -5.767870 USDT
- Unrealized P&L: 0.01037000 USDT
- Fees paid: 0.21115456 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -8.019777714913435439761918860%
- Gross exposure / NAV: 1.969402534159889821523327977x
- Net exposure / NAV: 1.646093962345414250620553494x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.50 | 339.92 | 339.97 | 2x |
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
| 2026-12-14T11:35:26.892000+00:00 | 94.03134544 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 94.74371300000000000000000000 USDT
- ROI: -5.25628700000000000000000000%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -5.23630000000000000000000000 USDT
- Fees paid: 0.0199870 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -10.48716044192440603439525974%
- Gross exposure / NAV: 2.124257047008491212498712184x
- Net exposure / NAV: -0.05469492207889298153218884297x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 7.9 | 12.65 | 12.41 | 2x |
| short | CYS_USDT | 2700 | 0.03699285185185185185185185185 | 0.03823 | 2x |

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
| 2026-12-14T11:34:05.275000+00:00 | 94.74371300000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 94.45286100000000000000000001 USDT
- ROI: -5.547138999999999999999999990%
- Realized gross P&L: 0 USDT
- Unrealized P&L: -5.53119999999999999999999999 USDT
- Fees paid: 0.0159390 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.07869084640113609693767487%
- Gross exposure / NAV: 2.143190771108563879287891554x
- Net exposure / NAV: -0.4876983027544290055967706473x
- Open positions: 2
- Closed trades: 0
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | BITO_USDT | 6.3 | 12.65 | 12.41 | 2x |
| short | CYS_USDT | 3250 | 0.03699332307692307692307692308 | 0.03823 | 2x |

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
| 2026-12-14T11:34:05.275000+00:00 | 94.45286100000000000000000001 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 85.9455808 USDT
- ROI: -14.054419200%
- Realized gross P&L: -13.923240 USDT
- Unrealized P&L: -0.0775600 USDT
- Fees paid: 0.0536192 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -17.78857179068997884886540209%
- Gross exposure / NAV: 1.955421773122743269657443516x
- Net exposure / NAV: -0.04507340533325013029640262784x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | INJ_USDT | 17 | 4.828 | 4.829 | 2x |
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
| 2026-12-14T11:35:55.638000+00:00 | 85.9455808 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 86.05473180000000000000000001 USDT
- ROI: -13.94526819999999999999999999%
- Realized gross P&L: -13.780750 USDT
- Unrealized P&L: -0.10047999999999999999999999 USDT
- Fees paid: 0.0640382 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -16.03340495245446670284104156%
- Gross exposure / NAV: 1.979125684754036965112010261x
- Net exposure / NAV: 0.4899541154574837684869758666x
- Open positions: 2
- Closed trades: 2
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | INJ_USDT | 22 | 4.830363636363636363636363636 | 4.829 | 2x |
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
| 2026-12-14T11:35:55.638000+00:00 | 86.05473180000000000000000001 |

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
