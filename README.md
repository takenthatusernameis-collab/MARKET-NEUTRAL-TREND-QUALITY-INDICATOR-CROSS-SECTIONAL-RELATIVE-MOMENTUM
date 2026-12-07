# Market-Neutral Trend-Quality Indicator — Cross-Sectional Relative Momentum

A paper-only research system for the Sepiashvili Trend-Quality Indicator (Q), ranking every active MEXC linear perpetual with cross-margin capability across settlement currencies. The separate forward paper portfolio remains restricted to eligible **USDT-settled cross-margin perpetuals**; it maintains one long and one short.

**Primary USD-relative paper-account status:** [PAPER_STATUS.md](PAPER_STATUS.md) — the original $100 USDT account and its existing equal-exposure / visual-only inverse-volatility comparison.

**Additional BTC-relative paper simulations:** [BTC_RELATIVE_PAPER_STATUS.md](BTC_RELATIVE_PAPER_STATUS.md) and [BTC_RELATIVE_PAPER_TRADE_JOURNAL.md](BTC_RELATIVE_PAPER_TRADE_JOURNAL.md). These are two new independent $100 USDT forward-paper accounts. They calculate Q on each asset's synchronized daily close divided by the BTC perpetual close in the same quote currency (for example, USDT-quoted assets use BTC_USDT; USDC-quoted assets use BTC_USDC). Research covers the full active cross-margin perpetual universe across quote currencies; BTC benchmark contracts are denominators, not candidate positions. Both accounts share the same daily selected pair; one uses equal notional and the other uses inverse-volatility weights while retaining the same gross exposure and 2x-per-leg ceiling. No volatility-matching leverage multiplier is applied. Their financial state begins only after the recovery probe has been verified from a fresh state-branch checkout. The report and equity curves are published by the serialized MEXC paper workflow.


## ▶ MANUAL TRIGGER — ACTIVE $100 USDT PAPER ACCOUNT

**🟢 Correct workflow:** [▶ ACTIVE PAPER ACCOUNT — MEXC $100 USDT PAPER ONLY — MANUAL / AUTO](https://github.com/takenthatusernameis-collab/MARKET-NEUTRAL-TREND-QUALITY-INDICATOR-CROSS-SECTIONAL-RELATIVE-MOMENTUM/actions/workflows/mexc-paper-cycle.yml)

Choose branch **main**, select **Run workflow**, and confirm `I_CONFIRM_ACTIVE_100_USDT_PAPER_ONLY`. The run title starts **▶ MANUAL PAPER RUN — MEXC $100 USDT — ACTIVE ACCOUNT**. Only manual dispatch and the five-minute / 00:01 UTC scheduled triggers run the portfolio workflow; source-code pushes do not trigger account actions. The $100 v4 account has a clean decision watermark and does not import the old $50 account's financial state.

The separate MEXC public preflight is a read-only diagnostic, not the account workflow. It runs automatically on `main` when its workflow, preflight script, MEXC public adapter or dependency manifest changes; manual dispatch remains available as an explicit diagnostic option. It shares the paper writer's non-cancelling concurrency group to avoid competing bursts of public API calls. It does not run on a recurring schedule and is not a prerequisite for each daily account decision. The retired Polymarket paper-state workflow has been removed. No exchange orders are ever sent; all executions remain simulated from public MEXC data. See [ACTIVE_PAPER_ACCOUNT.md](ACTIVE_PAPER_ACCOUNT.md) for the account identity and operating boundary.


## Current provider selection

**Selected provider: MEXC Futures**

The ordered technical search was Polymarket Perps → MEXC → Bitget. MEXC was the first provider to pass the public-data qualification.

| Provider | Result |
|---|---|
| MEXC Futures | **Selected — technical public-data pass** |
| Polymarket Perps | Not ready — fee coverage was missing for four reported categories and sampled public order books failed |
| Bitget | Curiosity-only diagnostic passed; it did not replace MEXC |

### MEXC verification

**Pre-restoration supported-host public preflight (2026-11-18, automatic run #16)** used `https://api.mexc.com` with `/api/v1/contract/detail/country` and reported:

- 690 raw instrument records; **684 active cross-margin perpetuals** returned by that endpoint and accepted by the adapter's active/cross/API-allowed filter.
- **612 active USDT/USDT quote-and-settlement contracts** in that endpoint's paper-execution subset.
- 1,166 all-market ticker rows; **zero unmatched symbols** across all 684 returned active cross-margin instruments.
- Sampled order-book, daily-candle and funding-history checks passed across commodity, crypto, equity and unclassified categories.
- No credentials or private endpoints were used; no wallet or orders were used.

[Pre-restoration MEXC preflight run #16](https://github.com/takenthatusernameis-collab/MARKET-NEUTRAL-TREND-QUALITY-INDICATOR-CROSS-SECTIONAL-RELATIVE-MOMENTUM/actions/runs/44256962226) · `TECHNICAL_PUBLIC_DATA_PASS`

This was a successful coverage check for the **country-detail route**, not the broad research-universe baseline. The adapter has now been restored to the default `/api/v1/contract/detail` route on the supported hostname. A new automatic preflight must establish the current broad-universe count; do not carry 684 or 612 forward as current counts.

**Historical universe observations:** run [43977889004](https://github.com/takenthatusernameis-collab/MARKET-NEUTRAL-TREND-QUALITY-INDICATOR-CROSS-SECTIONAL-RELATIVE-MOMENTUM/actions/runs/43977889004) on 2026-11-16 used the former `https://contract.mexc.com` host with the default `/api/v1/contract/detail` route and reported 1,143 active cross-margin / 1,061 USDT contracts. MEXC discontinued that hostname on 2026-01-19, so this remains a historical observation, not a current supported-host count. On 2026-11-18 the implementation moved to `https://api.mexc.com` but selected `/detail/country`, producing the separate 684 / 612 observation in run #16. The adapter now uses the supported hostname with the default `/api/v1/contract/detail` route. Do not assume the new count will equal either historical observation; use the fresh automatic preflight as the current source of truth.

The broad research discovery route is intentionally not an individual-account eligibility check. The Q research universe must not be silently narrowed by country-configured execution metadata. Any live-promotion review can separately verify account eligibility and applicable exchange restrictions at that time.

## Research universe and currency

The research ranking includes **every active MEXC linear perpetual with per-instrument cross-margin support**, across all quote/settlement currencies and every asset category. MEXC's positionOpenType values 2 or 3 indicate cross-margin capability; isolated-only, inactive and retired/settled contracts are excluded. Unknown category labels remain eligible as unclassified. A subsequent supported-host refresh log enumerated **1,153 active cross-margin perpetuals** across settlements. The exact count is queried from MEXC on every full refresh and may change as contracts list, settle or become unavailable.

The last reported broad-route execution subset was **1,061 active USDT-quoted and USDT-settled contracts** on the same historical run; the current supported-host count is pending fresh verification. Non-USDT contracts remain in the research Q rankings but are labelled research-only for execution. Do not mix USDC, USD1, BTC or other collateral and quote-currency P&L into USDT NAV without a separately validated point-in-time conversion and settlement model.

MEXC contract volume is denominated in contracts. Convert it using each instrument's contractSize only for validated linear USDT execution; use volUnit, minVol, maxVol, priceUnit and its fee rates. Public order-book quantities and Kline volume are also in contract units. amount24 and daily amount are denominated in the instrument's quote currency, not universally USDT; never mix USDC, USD1 or other quote turnover into USDT comparisons. See the [current MEXC Futures API integration guide](https://www.mexc.io/api-docs/futures/integration-guide) and [contract-information endpoint](https://www.mexc.io/api-docs/futures/market-endpoints/get-contract-info). MEXC announced that Futures REST requests must use `https://api.mexc.com`; support for the former `https://contract.mexc.com` host ended on 2026-01-19. The client now uses the default `/api/v1/contract/detail` route on the supported hostname, a 1.5-second minimum interval between requests, and bounded exponential retries for transient upstream failures (including endpoint-specific diagnostics without query strings).

## Implemented components

- Exchange-neutral EMA/semi-cycle/CPC, Trend, Noise, Q, B and Wilder ATR calculations.
- Cross-sectional positive-Q long and negative-Q short rankings, with research membership separated from execution eligibility.
- Public MEXC adapter for contract metadata, bulk REST tickers, order book, daily Klines and funding history. All-market ticker snapshots use the documented bulk REST endpoint, avoiding a WebSocket dependency in hosted paper cycles.
- Contract-multiplier-aware quantity conversion, book VWAP fills, taker fees and impact caps.
- Incremental, provider-isolated market-data persistence: up to 365 days of initial daily history, with every stale or unbootstrapped active cross-margin perpetual selected in the full-refresh invocation. The manifest records per-instrument watermarks and retry counters; daily candles are gzip-partitioned by UTC date and committed to the dedicated `market-data` branch. Local data/manifest checkpoints are written every 25 contracts; interrupted runs resume without requesting already-stored history again.
- USDT paper-account accounting primitives for cash, realized/unrealized P&L, fees, funding, ATR stops, five-minute equity snapshots, combined daily drawdown control and sample-gated performance metrics.
- Margin-aware default sizing: 50% NAV margin per leg at 2× leverage, targeting 1× NAV notional per leg and 2× total gross notional.
- Daily full-book refresh: close both legs and reopen both selected legs after each completed daily candle, even when the same contracts remain selected; model and report every close/open fee and slippage charge.
- Simple per-leg sizing: target about 1× current NAV notional per leg (about 100 USDT each at the 100 USDT seed), independently rounded down to venue lot sizes; report the remaining dollar imbalance without a percentage tolerance gate.
- After the pre-rebalance daily risk check passes, every successful daily pair decision resets the combined drawdown window to post-rebalance NAV. The separate daily-return metric remains anchored to UTC-day opening NAV. A latched emergency stop or pending flatten cannot be cleared by this reset.
- Application-level append-only event journal and GitHub state publisher with remote hash-chain validation, exact read-back and fast-forward-only updates.

Key files: src/trend_quality/mexc_api.py, mexc_paper.py, mexc_portfolio.py, market_data_store.py, btc_relative.py, scripts/mexc_paper_cycle.py and scripts/btc_relative_paper_cycle.py.

## Operating state and account safety gate

The single serialized MEXC workflow in [.github/workflows/mexc-paper-cycle.yml](.github/workflows/mexc-paper-cycle.yml) runs the original USD-relative paper account first, then the two independent BTC-relative paper books from the same refreshed daily data and shared append-only state branch. The BTC-relative cycle runs after the state branch has been refreshed even when the primary account cycle reports failure; it independently verifies the full state chain and its own market-data watermark, and fails closed if either check is invalid. The new signal is Q(asset close / same-quote BTC-perpetual close), using exact common daily timestamps and the existing Q threshold. Research covers the full active cross-margin perpetual universe across quote currencies that have a matching BTC benchmark (currently USDT, USDC, USD1 and USD); execution remains restricted to the existing eligible USDT quote-and-settlement contracts and their liquidity gates. Both books share the same selected pair and decision timestamps. The inverse-volatility book uses trailing 30-completed-day pair-return weights to allocate the same total gross exposure toward the quieter leg; it does not multiply leverage to match the equal-exposure book's estimated volatility. Each position remains within the same 2x-per-leg leverage ceiling, with contract-specific maximum-leverage checks still enforced. The daily refresh selects all stale or unbootstrapped active cross-margin perpetuals discovered from the live MEXC contract feed in one invocation; its research watermark advances only after full latest-bar, history and ticker coverage passes. Portfolio decisions remain blocked while any required data is incomplete. After the gate passes, it recalculates Q once, freezes the daily shortlist, closes both held legs and opens both selected legs again—even when the symbols are unchanged. Each leg independently targets about 1× NAV notional, rounded down to its own MEXC lot size; the resulting dollar imbalance is reported without a 0.5%-of-NAV rejection gate. If a full close/reopen cannot be simulated, the existing paper state remains intact and five-minute workflow invocations retry the same frozen shortlist (up to five candidate pairs per invocation) without recalculating Q. The first successful rebuild clears the pending signal; no more portfolio construction occurs until the next daily candle. Five-minute passes otherwise monitor equity, funding and risk exits. See [OPERATING_MODEL.md](OPERATING_MODEL.md).

**Historical full daily-close MEXC run (2026-11-16, retired hostname):** [43984343892](https://github.com/takenthatusernameis-collab/MARKET-NEUTRAL-TREND-QUALITY-INDICATOR-CROSS-SECTIONAL-RELATIVE-MOMENTUM/actions/runs/43984343892) completed successfully with 1,143 active cross-margin perpetuals, 273,160 stored daily-candle rows, 93 instruments completed in the final bootstrap batch, zero bootstrap instruments remaining, zero missing tickers, zero missing latest completed bars and zero reported API failures. The history-coverage gate passed. Q rankings were recalculated. The routine follow-up snapshot run [43984739626](https://github.com/takenthatusernameis-collab/MARKET-NEUTRAL-TREND-QUALITY-INDICATOR-CROSS-SECTIONAL-RELATIVE-MOMENTUM/actions/runs/43984739626) reported PORTFOLIO_SNAPSHOT_ONLY, daily_decision_due=false and q_rankings_recalculated=false. These are historical public-data workflow checks from the retired hostname, not current supported-host universe or portfolio-performance evidence. After the restored default endpoint passes preflight, the next eligible full daily cycle must establish fresh broad-universe history coverage and Q rankings.

**Original forward generation: $100 USDT paper-only (v4).** Account `mexc-usdt-forward-100usdt-v4` / strategy `trend-quality-daily-cross-sectional-v4-100usdt` remains the original USD-relative paper book. The two BTC-relative accounts are additional independent paper generations and do not replace, merge with or rewrite this account's ledger. Scheduled run [#91](https://github.com/takenthatusernameis-collab/MARKET-NEUTRAL-TREND-QUALITY-INDICATOR-CROSS-SECTIONAL-RELATIVE-MOMENTUM/actions/runs/44303345661) successfully published its non-financial recovery probe; no cash, positions or trades were created by that run. The next fresh-checkout invocation can initialize the 100 USDT paper account and attempt the latest genuinely completed daily candle, subject to data-coverage and simulated-execution gates. The previous v3 $50 generation and earlier $1/$10 generations are archived and excluded. Current values belong in [PAPER_STATUS.md](PAPER_STATUS.md). Paper-state writing can be paused by setting the Actions variable `PAPER_STATE_WRITE_ENABLED=false`.

The 25% emergency stop is a combined portfolio daily drawdown stop, measured from the highest observed NAV in the UTC day; it closes both simulated legs. It does not cap lifetime MDD. Default leverage is 2× on 50% NAV margin per leg (1× NAV notional each, 2× combined gross). Five-minute monitoring is sampled and cannot guarantee detection at the exact threshold between invocations.

Historical replay is not implemented. The v4 $100 account has not yet initialized financial state; no positions, fees, returns or performance observations exist. Previous-generation results are archived, not pooled into v4. Daily performance statistics will remain unavailable until their sample gates are met.

## Safety boundary

Paper research only. No live orders, Testnet, private account endpoints, exchange credentials, wallet, proxy/VPN or paid infrastructure. All fills from the simulator are hypothetical. Five-minute monitoring is sampled, not continuous; missed runs and delayed stop detection must be reported.

## Development

Python 3.12+.

```bash
python -m pip install -e '.[dev]'
ruff check .
pytest
python scripts/mexc_public_preflight.py
```

The preflight is a live, read-only public-data check. It never accesses an account or submits an order.

See [STATUS](STATUS.md), [master implementation directive](IMPLEMENTATION_PROMPT.md), [implementation plan](IMPLEMENTATION_PLAN.md), [decisions](IMPLEMENTATION_DECISIONS.md), [prompt refinement log](PROMPT_REFINEMENT_LOG.md) and [runbook](RUNBOOK.md).


## Forward-paper seed and activation

The active forward seed is 100 USDT. At 50% NAV margin per leg and 2× leverage, the nominal target is approximately 100 USDT notional per leg (about 200 USDT combined gross exposure before fees and valuation drift). Earlier minimum-order diagnostics measured $1 and $10 per-leg thresholds; they are not extrapolated to the new account. The v4 account has published its non-financial recovery probe but has not yet initialized its simulated portfolio. The previous v3 $50 generation and the $1/$10 generations remain immutable archived history and are excluded from the current report. Only the MEXC paper workflow writes this portfolio's state; the preflight workflow is read-only and the retired Polymarket workflow file has been removed. The MEXC publisher still validates the full hash chain, rejects forks and conflicting writes, uses fast-forward-only commits and verifies exact remote read-back. The `state` branch is intentionally unprotected, so repository users with write access can still rewrite or delete history outside the application publisher; this residual risk is documented in OPERATING_MODEL.md.

See the [paper-state operating guide](STATE_PROTECTION_SETUP.md) for the writer switch, recovery handshake and integrity limitations.


## BTC-relative auxiliary paper-path generation

The BTC-relative inverse-volatility paper path is a separate generation: v1 (including its historical volatility-matching leverage overlay and open positions) is retained in the immutable event history; the current v2 path is unlevered inverse-volatility allocation under the same 2× per-leg ceiling as the equal-exposure book.


## Weekly-decision multi-timeframe simulations

Eight new independent forward-paper accounts compare daily-resolution Q signals sampled weekly with Q signals calculated from complete weekly candles, across both USD-relative and BTC-relative performance and equal-exposure / inverse-volatility sizing. They use the existing five-minute MEXC scheduler for snapshots and risk monitoring; no additional daily or weekly workflow is introduced.

- [Weekly simulation specification and operating rules](WEEKLY_SIMULATIONS.md)
- [Weekly paper status and eight equity curves](WEEKLY_PAPER_STATUS.md)
- [Weekly paper trade journal](WEEKLY_PAPER_TRADE_JOURNAL.md)

The original daily portfolios and their state histories remain separate and unchanged. Each new account starts with an independent 100 USDT paper balance. All simulations remain paper-only.
