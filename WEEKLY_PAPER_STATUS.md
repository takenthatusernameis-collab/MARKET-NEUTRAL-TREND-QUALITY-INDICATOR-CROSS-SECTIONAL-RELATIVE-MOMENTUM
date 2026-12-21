# Weekly-Decision Trend-Quality Paper Simulations

- Updated (UTC): 2026-12-21T02:17:06.811000+00:00
- Latest completed daily bar: 2026-12-20T00:00:00+00:00
- Weekly decision cutoff (Sunday daily-bar timestamp): 2026-12-20T00:00:00+00:00
- Market-data coverage gate: True
- Cycle status: WEEKLY_DECISION_OR_RETRY
- Initial capital: 100 USDT per independent paper account
- Paper-only: no exchange orders, private endpoints, API credentials or wallet access

## Experiment matrix

| Relative family | Q timeframe | Decision timeframe | Sizing | Account | NAV (USDT) | Last weekly decision | Status |
|---|---|---|---|---|---:|---|---|
| USD-relative | daily | weekly | equal | mexc-weekly-usd-relative-daily-q-equal-100usdt-v1 | 87.09784864 | 2026-12-20 | PAIR_REBUILT |
| USD-relative | daily | weekly | inverse | mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1 | 91.78453288 | 2026-12-20 | PAIR_REBUILT |
| USD-relative | weekly | weekly | equal | mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1 | 95.74127392 | 2026-12-20 | PAIR_REBUILT |
| USD-relative | weekly | weekly | inverse | mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1 | 94.36469144 | 2026-12-20 | PAIR_REBUILT |
| BTC-relative | daily | weekly | equal | mexc-weekly-btc-relative-daily-q-equal-100usdt-v1 | 80.28123444000000000000000000 | 2026-12-20 | PAIR_REBUILT |
| BTC-relative | daily | weekly | inverse | mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1 | 77.44722000000000000000000001 | 2026-12-20 | PAIR_REBUILT |
| BTC-relative | weekly | weekly | equal | mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1 | 93.72212920 | 2026-12-20 | PAIR_REBUILT |
| BTC-relative | weekly | weekly | inverse | mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1 | 92.63860200000000000000000001 | 2026-12-20 | PAIR_REBUILT |

## Usd Daily

- Decision status: PAIR_REBUILT
- Selected pair: ['MCDSTOCK_USDT', 'UAI_USDT']
- Candidate pairs checked: 11
- Research candidates: 73 long / 471 short
- Executable candidates: 71 long / 438 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| WENSTOCK_USDT | 36.3590419687981 | 97.32327183112675 | long |
| INDA_USDT | 32.260869565217355 | 96.99346405228758 | long |
| MCDSTOCK_USDT | 27.954279776594237 | 96.54627914175103 | long |
| BIIBSTOCK_USDT | 23.283040488922794 | 95.88189954855049 | long |
| RBLXSTOCK_USDT | 21.279298622293776 | 95.51152836113363 | long |
| SNXX_USDT | 16.43649641870699 | 94.26490290258577 | long |
| REGNSTOCK_USDT | 15.917342287008998 | 94.08890602888664 | long |
| APPSTOCK_USDT | 14.656512000000003 | 93.61288133653268 | long |
| AKAMSTOCK_USDT | 14.437530384054446 | 93.52227995591245 | long |
| NECSTOCK_USDT | 13.63272311212818 | 93.16600203299713 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| UAI_USDT | -655.4289106559845 | 99.84766057926963 | short |
| SNDKSTOCK_USDC | -642.6548533793483 | 99.84463723146811 | short |
| SNDKSTOCK_USDT | -642.4127929764247 | 99.84457878193966 | short |
| H_USDT | -588.1161210623919 | 99.83025417837885 | short |
| ANSEM_USDT | -310.58415130476936 | 99.67905941434682 | short |
| ANTHROPIC_USDT | -267.93212822096496 | 99.62815896835563 | short |
| KEYENCESTOCK_USDT | -218.38777660695644 | 99.5441860911916 | short |
| Q_USDT | -216.495145631068 | 99.54021962324792 | short |
| LONGXIA_USDT | -195.22354454808536 | 99.49037716024188 | short |
| AKE_USDT | -191.67763661411308 | 99.48099840875526 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| WENSTOCK_USDT | 36.3590419687981 | 97.32327183112675 | long |
| MCDSTOCK_USDT | 27.954279776594237 | 96.54627914175103 | long |
| BIIBSTOCK_USDT | 23.283040488922794 | 95.88189954855049 | long |
| RBLXSTOCK_USDT | 21.279298622293776 | 95.51152836113363 | long |
| SNXX_USDT | 16.43649641870699 | 94.26490290258577 | long |
| REGNSTOCK_USDT | 15.917342287008998 | 94.08890602888664 | long |
| APPSTOCK_USDT | 14.656512000000003 | 93.61288133653268 | long |
| AKAMSTOCK_USDT | 14.437530384054446 | 93.52227995591245 | long |
| NECSTOCK_USDT | 13.63272311212818 | 93.16600203299713 | long |
| ELSA_USDT | 12.851763094830527 | 92.78070240478485 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| UAI_USDT | -655.4289106559845 | 99.84766057926963 | short |
| SNDKSTOCK_USDT | -642.4127929764247 | 99.84457878193966 | short |
| H_USDT | -588.1161210623919 | 99.83025417837885 | short |
| ANSEM_USDT | -310.58415130476936 | 99.67905941434682 | short |
| ANTHROPIC_USDT | -267.93212822096496 | 99.62815896835563 | short |
| KEYENCESTOCK_USDT | -218.38777660695644 | 99.5441860911916 | short |
| Q_USDT | -216.495145631068 | 99.54021962324792 | short |
| LONGXIA_USDT | -195.22354454808536 | 99.49037716024188 | short |
| AKE_USDT | -191.67763661411308 | 99.48099840875526 | short |
| PLAY_USDT | -181.74085064292854 | 99.45277698090945 | short |
- Inverse-volatility weights (long / short): 0.8762315718517496937686448933 / 0.1237684281482503062313551067
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## Usd Weekly

- Decision status: PAIR_REBUILT
- Selected pair: ['AAPLSTOCK_USDT', 'ESPORTS_USDT']
- Candidate pairs checked: 1
- Research candidates: 11 long / 67 short
- Executable candidates: 10 long / 67 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| AAPLSTOCK_USDT | 12.584317307065044 | 92.63857007020948 | long |
| VSTOCK_USDT | 7.728170383423466 | 88.54284510876187 | long |
| MASTOCK_USDT | 5.383343510733244 | 84.33422863240003 | long |
| LLYSTOCK_USDT | 5.339558515803441 | 84.22603092144084 | long |
| PIEVERSE_USDT | 5.0662277427221545 | 83.51529084611549 | long |
| DODO_USDT | 4.963020452885317 | 83.22997534720626 | long |
| SPOTSTOCK_USDT | 4.509888724361889 | 81.85081314657926 | long |
| FOLKS_USDT | 3.9435432904992607 | 79.77159415349213 | long |
| BEAMX_USDT | 3.163837638376383 | 75.98369372562921 | long |
| LISTA_USDT | 2.828097398773856 | 73.87736267315714 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -344.91117304281636 | 99.71090844183972 | short |
| TRIA_USDT | -57.63072702331943 | 98.29440968794015 | short |
| HOME_USDT | -34.04257732738416 | 97.14632862001693 | short |
| BEAT_USDT | -23.358185141133127 | 95.89460382944819 | short |
| M_USDT | -22.560929809649934 | 95.75568533127064 | short |
| CHZ_USDT | -20.90664947899885 | 95.43517596810656 | short |
| LAB_USDT | -19.8775328434647 | 95.21016200765777 | short |
| RAVE_USDT | -19.311825825528203 | 95.07675967394725 | short |
| HANA_USDT | -19.10218852317766 | 95.02541726316511 | short |
| GWEI_USDT | -18.54093111092865 | 94.88253658782548 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| AAPLSTOCK_USDT | 12.584317307065044 | 92.63857007020948 | long |
| VSTOCK_USDT | 7.728170383423466 | 88.54284510876187 | long |
| MASTOCK_USDT | 5.383343510733244 | 84.33422863240003 | long |
| LLYSTOCK_USDT | 5.339558515803441 | 84.22603092144084 | long |
| PIEVERSE_USDT | 5.0662277427221545 | 83.51529084611549 | long |
| DODO_USDT | 4.963020452885317 | 83.22997534720626 | long |
| FOLKS_USDT | 3.9435432904992607 | 79.77159415349213 | long |
| BEAMX_USDT | 3.163837638376383 | 75.98369372562921 | long |
| LISTA_USDT | 2.828097398773856 | 73.87736267315714 | long |
| LIGHT_USDT | 2.6110856619331195 | 72.3074971457567 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -344.91117304281636 | 99.71090844183972 | short |
| TRIA_USDT | -57.63072702331943 | 98.29440968794015 | short |
| HOME_USDT | -34.04257732738416 | 97.14632862001693 | short |
| BEAT_USDT | -23.358185141133127 | 95.89460382944819 | short |
| M_USDT | -22.560929809649934 | 95.75568533127064 | short |
| CHZ_USDT | -20.90664947899885 | 95.43517596810656 | short |
| LAB_USDT | -19.8775328434647 | 95.21016200765777 | short |
| RAVE_USDT | -19.311825825528203 | 95.07675967394725 | short |
| HANA_USDT | -19.10218852317766 | 95.02541726316511 | short |
| GWEI_USDT | -18.54093111092865 | 94.88253658782548 | short |
- Inverse-volatility weights (long / short): 0.9071966242725691879846859044 / 0.0928033757274308120153140956
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## Btc Daily

- Decision status: PAIR_REBUILT
- Selected pair: ['MARSTOCK_USDT', 'SNDKSTOCK_USDT']
- Candidate pairs checked: 31
- Research candidates: 653 long / 51 short
- Executable candidates: 613 long / 48 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| BITO_USDT | 414.77777814425673 | 99.75948690561019 | long |
| LMTSTOCK_USDT | 58.136472486177716 | 98.30899619480392 | long |
| NEMSTOCK_USDT | 53.58896553409732 | 98.16812795366971 | long |
| MARSTOCK_USDT | 50.95171230709207 | 98.07513562962296 | long |
| IBMSTOCK_USDT | 47.40280307902795 | 97.93400394938433 | long |
| AAPLSTOCK_USDT | 45.50130624954225 | 97.8495227754815 | long |
| NINTENDOSTOCK_USDT | 44.69952135031308 | 97.81179327386292 | long |
| HDSTOCK_USDT | 43.83241815896414 | 97.76947119726118 | long |
| CMCSASTOCK_USDT | 43.8246920859346 | 97.76908673888295 | long |
| COSTSTOCK_USDT | 41.50295846504063 | 97.64722260258067 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| SNDKSTOCK_USDC | -370.7550027472136 | 99.73100563741977 | short |
| SNDKSTOCK_USDT | -369.9574562918347 | 99.73042730829671 | short |
| H_USDT | -316.29482263382806 | 99.68483570210849 | short |
| ANSEM_USDT | -274.3415842699584 | 99.63681475769401 | short |
| RVN_USDT | -182.26221267013506 | 99.45433377376057 | short |
| KEYENCESTOCK_USDT | -127.18443209556106 | 99.21987406453968 | short |
| WLFI_USD1 | -116.60663890043779 | 99.14970786568728 | short |
| WLFI_USDC | -113.84073204772469 | 99.1292288178863 | short |
| WLFI_USDT | -113.79234019601374 | 99.12886173564156 | short |
| US_USDT | -104.7331984771997 | 99.05422325778252 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| BITO_USDT | 414.77777814425673 | 99.75948690561019 | long |
| LMTSTOCK_USDT | 58.136472486177716 | 98.30899619480392 | long |
| NEMSTOCK_USDT | 53.58896553409732 | 98.16812795366971 | long |
| MARSTOCK_USDT | 50.95171230709207 | 98.07513562962296 | long |
| IBMSTOCK_USDT | 47.40280307902795 | 97.93400394938433 | long |
| AAPLSTOCK_USDT | 45.50130624954225 | 97.8495227754815 | long |
| NINTENDOSTOCK_USDT | 44.69952135031308 | 97.81179327386292 | long |
| HDSTOCK_USDT | 43.83241815896414 | 97.76947119726118 | long |
| CMCSASTOCK_USDT | 43.8246920859346 | 97.76908673888295 | long |
| COSTSTOCK_USDT | 41.50295846504063 | 97.64722260258067 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| SNDKSTOCK_USDT | -369.9574562918347 | 99.73042730829671 | short |
| H_USDT | -316.29482263382806 | 99.68483570210849 | short |
| ANSEM_USDT | -274.3415842699584 | 99.63681475769401 | short |
| RVN_USDT | -182.26221267013506 | 99.45433377376057 | short |
| KEYENCESTOCK_USDT | -127.18443209556106 | 99.21987406453968 | short |
| WLFI_USDT | -113.79234019601374 | 99.12886173564156 | short |
| US_USDT | -104.7331984771997 | 99.05422325778252 | short |
| AKE_USDT | -93.20035548277174 | 98.93843288077305 | short |
| HUMA_USDT | -92.19185026769887 | 98.92694479492849 | short |
| JTO_USDT | -74.79105206279888 | 98.68058303350715 | short |
- Inverse-volatility weights (long / short): 0.8819142568349271791922673468 / 0.1180857431650728208077326532
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## Btc Weekly

- Decision status: PAIR_REBUILT
- Selected pair: ['STX_USDT', 'ESPORTS_USDT']
- Candidate pairs checked: 1
- Research candidates: 36 long / 95 short
- Executable candidates: 28 long / 95 short

### Research longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| STX_USDT | 10.174280061287773 | 91.05087760003076 | long |
| INJ_USDC | 9.029446066762778 | 90.02935961424666 | long |
| INJ_USDT | 9.025409169253406 | 90.0253447702976 | long |
| RAY_USDT | 8.6983891535821 | 89.68900933789968 | long |
| PROM_USDT | 8.144922394259149 | 89.06497007970496 | long |
| KOMA_USDT | 7.8549074798920175 | 88.70682723370257 | long |
| ZEC_USDT | 7.605469643515945 | 88.37948373040302 | long |
| ZEC_USDC | 7.591331649858924 | 88.36036087587864 | long |
| NEAR_USDC | 6.865233329152762 | 87.28581901959011 | long |
| NEAR_USDT | 6.858087271040915 | 87.27425688328432 | long |

### Research shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -447.603410708824 | 99.77708595696588 | short |
| HOME_USDT | -65.54951250853965 | 98.49735939106739 | short |
| TRIA_USDT | -58.01324593408324 | 98.3054651812968 | short |
| BSB_USDT | -47.02020374800644 | 97.91754319651025 | short |
| LAB_USDT | -40.455999659791544 | 97.5878039169083 | short |
| CHZ_USDT | -40.071902518508736 | 97.56524548735148 | short |
| BEAT_USDT | -31.358958719459334 | 96.90966570132974 | short |
| RVN_USDT | -26.134919363972507 | 96.3147117314536 | short |
| RAVE_USDT | -24.500181180289815 | 96.07845923552519 | short |
| SAHARA_USDT | -22.240750286526918 | 95.69721292268383 | short |

### Executable longs

| Contract | Q | B | Direction |
|---|---:|---:|---|
| STX_USDT | 10.174280061287773 | 91.05087760003076 | long |
| INJ_USDT | 9.025409169253406 | 90.0253447702976 | long |
| RAY_USDT | 8.6983891535821 | 89.68900933789968 | long |
| PROM_USDT | 8.144922394259149 | 89.06497007970496 | long |
| KOMA_USDT | 7.8549074798920175 | 88.70682723370257 | long |
| ZEC_USDT | 7.605469643515945 | 88.37948373040302 | long |
| NEAR_USDT | 6.858087271040915 | 87.27425688328432 | long |
| LIT_USDT | 6.6236852220215505 | 86.88298413592118 | long |
| ARB_USDT | 6.072637650363374 | 85.86100335638397 | long |
| ZAMA_USDT | 5.812670307927391 | 85.32146787088206 | long |

### Executable shorts

| Contract | Q | B | Direction |
|---|---:|---:|---|
| ESPORTS_USDT | -447.603410708824 | 99.77708595696588 | short |
| HOME_USDT | -65.54951250853965 | 98.49735939106739 | short |
| TRIA_USDT | -58.01324593408324 | 98.3054651812968 | short |
| BSB_USDT | -47.02020374800644 | 97.91754319651025 | short |
| LAB_USDT | -40.455999659791544 | 97.5878039169083 | short |
| CHZ_USDT | -40.071902518508736 | 97.56524548735148 | short |
| BEAT_USDT | -31.358958719459334 | 96.90966570132974 | short |
| RVN_USDT | -26.134919363972507 | 96.3147117314536 | short |
| RAVE_USDT | -24.500181180289815 | 96.07845923552519 | short |
| SAHARA_USDT | -22.240750286526918 | 95.69721292268383 | short |
- Inverse-volatility weights (long / short): 0.6385387059127144799181919314 / 0.3614612940872855200818080686
- Volatility estimator: trailing 30 completed daily return observations
- Leverage overlay: disabled
- Equal/inverse books use the same selected pair

## USD-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-equal-v1-100usdt
- NAV: 87.09784864 USDT
- ROI: -12.9021513600%
- Realized gross P&L: -13.01757 USDT
- Unrealized P&L: 0.21324000 USDT
- Fees paid: 0.09782136 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -18.01097701274245323297929107%
- Gross exposure / NAV: 1.969493881634410941519209492x
- Net exposure / NAV: -0.02554230712626703979171901622x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | MCDSTOCK_USDT | 0.30 | 282.21 | 282.19 | 2x |
| short | UAI_USDT | 3132 | 0.02781 | 0.02774 | 2x |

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
| 2026-12-21T02:17:41.557000+00:00 | 87.09784864 |

![USD-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_daily_q_equal_equity_curve.svg)


## USD-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-daily-q-inverse-v1-100usdt
- NAV: 91.78453288 USDT
- ROI: -8.2154671200%
- Realized gross P&L: -8.07772 USDT
- Unrealized P&L: 0.04046000 USDT
- Fees paid: 0.17820712 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -9.580143838291444988657673450%
- Gross exposure / NAV: 1.968934354509077499376603027x
- Net exposure / NAV: 1.474486776295287280651463070x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | MCDSTOCK_USDT | 0.56 | 282.22 | 282.19 | 2x |
| short | UAI_USDT | 818 | 0.02781 | 0.02774 | 2x |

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
| 2026-12-21T02:17:41.557000+00:00 | 91.78453288 |

![USD-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_daily_q_inverse_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-usd-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-equal-v1-100usdt
- NAV: 95.74127392 USDT
- ROI: -4.2587260800%
- Realized gross P&L: -4.192400 USDT
- Unrealized P&L: 0.11928000 USDT
- Fees paid: 0.18560608 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -23.05325090870291679318317568%
- Gross exposure / NAV: 1.989652969931988137055279325x
- Net exposure / NAV: -0.008388336264159874257917122981x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.28 | 338.71 | 338.73 | 2x |
| short | ESPORTS_USDT | 14210 | 0.006739 | 0.006731 | 2x |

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
| 2026-12-21T02:18:07.058000+00:00 | 95.74127392 |

![USD-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_usd_weekly_q_equal_equity_curve.svg)


## USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-usd-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-usd-relative-weekly-q-inverse-v1-100usdt
- NAV: 94.36469144 USDT
- ROI: -5.6353085600%
- Realized gross P&L: -5.291070 USDT
- Unrealized P&L: 0.00240000 USDT
- Fees paid: 0.34663856 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -12.99140811263198660550461370%
- Gross exposure / NAV: 1.980249149850873501674642894x
- Net exposure / NAV: 1.609334992596887783560583855x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | AAPLSTOCK_USDT | 0.50 | 338.72 | 338.73 | 2x |
| short | ESPORTS_USDT | 2600 | 0.00673 | 0.006731 | 2x |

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
| 2026-12-21T02:18:07.058000+00:00 | 94.36469144 |

![USD-relative — Weekly Q / Weekly Decisions — Inverse Volatility equity curve](weekly_usd_weekly_q_inverse_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-daily-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-equal-v1-100usdt
- NAV: 80.28123444000000000000000000 USDT
- ROI: -19.71876556000000000000000000%
- Realized gross P&L: -19.52760000000000000000000000 USDT
- Unrealized P&L: -0.09880000000000000000000000 USDT
- Fees paid: 0.09236556 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -34.68079393624447018407224622%
- Gross exposure / NAV: 1.956776089652763939238700127x
- Net exposure / NAV: -0.04544524041576259549105159475x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: EMERGENCY_BOOK_FLATTENED

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | MARSTOCK_USDT | 0.19 | 404.32 | 403.8 | 2x |
| short | SNDKSTOCK_USDT | 0.880 | 91.33 | 91.33 | 2x |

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
| 2026-12-21T02:18:29.548000+00:00 | 80.28123444000000000000000000 |

![BTC-relative — Daily Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_daily_q_equal_equity_curve.svg)


## BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-daily-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-daily-q-inverse-v1-100usdt
- NAV: 77.44722000000000000000000001 USDT
- ROI: -22.55277999999999999999999999%
- Realized gross P&L: -22.29100000000000000000000000 USDT
- Unrealized P&L: -0.17399999999999999999999999 USDT
- Fees paid: 0.08778000 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -40.71679713703750428853564778%
- Gross exposure / NAV: 1.956429165565917020649675998x
- Net exposure / NAV: 1.484727276201779741093353641x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | MARSTOCK_USDT | 0.33 | 404.3272727272727272727272727 | 403.8 | 2x |
| short | SNDKSTOCK_USDT | 0.200 | 91.33 | 91.33 | 2x |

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
| 2026-12-21T02:18:29.548000+00:00 | 77.44722000000000000000000001 |

![BTC-relative — Daily Q / Weekly Decisions — Inverse Volatility equity curve](weekly_btc_daily_q_inverse_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure

- Account: mexc-weekly-btc-relative-weekly-q-equal-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-equal-v1-100usdt
- NAV: 93.72212920 USDT
- ROI: -6.277870800%
- Realized gross P&L: -6.125720 USDT
- Unrealized P&L: -0.06344000 USDT
- Fees paid: 0.08871080 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -18.35046626214541082591968143%
- Gross exposure / NAV: 1.981717995369657052136199228x
- Net exposure / NAV: -0.01915054657123602778755478807x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | STX_USDT | 480 | 0.1915 | 0.1916 | 2x |
| short | ESPORTS_USDT | 13930 | 0.006723 | 0.006731 | 2x |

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
| 2026-12-21T02:18:55.080000+00:00 | 93.72212920 |

![BTC-relative — Weekly Q / Weekly Decisions — Equal Exposure equity curve](weekly_btc_weekly_q_equal_equity_curve.svg)


## BTC-relative — Weekly Q / Weekly Decisions — Inverse Volatility

- Account: mexc-weekly-btc-relative-weekly-q-inverse-100usdt-v1
- Strategy: trend-quality-weekly-decision-btc-relative-weekly-q-inverse-v1-100usdt
- NAV: 92.63860200000000000000000001 USDT
- ROI: -7.361397999999999999999999990%
- Realized gross P&L: -7.23377999999999999999999999 USDT
- Unrealized P&L: -0.01860000000000000000000000 USDT
- Fees paid: 0.10901800 USDT
- Confirmed funding: 0 USDT
- Lifetime maximum drawdown: -16.16511640683920466258157042%
- Gross exposure / NAV: 1.984587915089651288131485404x
- Net exposure / NAV: 0.5386798691111508785506067977x
- Open positions: 2
- Closed trades: 4
- Last monitoring status: WITHIN_DAILY_LIMIT

| Side | Contract | Quantity | Entry | Mark | Leverage |
|---|---|---:|---:|---:|---:|
| long | STX_USDT | 610 | 0.1915 | 0.1916 | 2x |
| short | ESPORTS_USDT | 9950 | 0.006723 | 0.006731 | 2x |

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
| 2026-12-21T02:18:55.080000+00:00 | 92.63860200000000000000000001 |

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
