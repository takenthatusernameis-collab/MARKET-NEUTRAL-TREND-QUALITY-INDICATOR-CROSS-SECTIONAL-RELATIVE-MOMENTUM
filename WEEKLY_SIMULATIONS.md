# Weekly-Decision Multi-Timeframe Trend-Quality Simulations

## Objective

Compare the effect of slower portfolio decisions with the effect of slower indicator observations without changing the existing daily paper portfolios.

The new engine creates eight independent, forward-only USDT paper accounts. Every account starts with 100 USDT; balances and financial histories are not shared.

## Experiment matrix

| Relative family | Q observation timeframe | Portfolio decision | Sizing |
|---|---|---|---|
| USD-relative | Daily | Weekly | Equal exposure |
| USD-relative | Daily | Weekly | Inverse volatility |
| USD-relative | Weekly | Weekly | Equal exposure |
| USD-relative | Weekly | Weekly | Inverse volatility |
| BTC-relative | Daily | Weekly | Equal exposure |
| BTC-relative | Daily | Weekly | Inverse volatility |
| BTC-relative | Weekly | Weekly | Equal exposure |
| BTC-relative | Weekly | Weekly | Inverse volatility |

The daily-Q/weekly-decision variant evaluates the existing daily Q methodology at the latest completed Sunday close. The weekly-Q variant uses Q calculated on complete weekly closes. Both are sampled and acted upon only at the weekly decision point.

## Indicator contract

All four signal families preserve the current mathematical definitions:

- Fast EMA: 7 observations.
- Slow EMA: 15 observations.
- Trend: 5-observation rolling mean of CPC.
- Noise: 10-observation rolling mean of absolute CPC-minus-Trend residuals.
- Correction factor: 1.0.
- Long threshold: Q > +2.
- Short threshold: Q < -2.
- Minimum ranking history: 35 observations on the signal timeframe.

The initial EMA seed, crossover semi-cycle logic, CPC calculation, left-censoring, numerical floor and signed-Q ranking remain the same as the existing indicator implementation. No new indicator or parameter search is introduced.

## Weekly bar construction and information cutoff

Weeks are Monday 00:00 through Sunday 23:59 UTC. Daily candles are stamped with their UTC open time. A weekly bar is emitted only if all seven completed daily candles exist at the exact expected UTC midnights. The weekly bar is timestamped with Sunday's daily-bar timestamp and contains Monday's open, the maximum daily high, minimum daily low, Sunday's close, and summed available volume / turnover fields.

The most recent completed weekly decision key is the Sunday daily-bar timestamp immediately preceding the current UTC Monday boundary. A delayed invocation keeps that same cutoff until another full week closes. Daily Q, weekly Q, turnover gates, volatility inputs and weekly pair selection are all bounded by this cutoff. Partial weeks and future daily candles are excluded.

The BTC-relative family first resolves the BTC perpetual benchmark matching each instrument's quote currency. Asset and benchmark weekly closes must share the exact same Sunday timestamp before the relative-price series is calculated. BTC benchmark contracts remain denominators, not position candidates.

## Execution and sizing

The two sizing alternatives in each signal group share the same selected long/short pair. Candidate ranking is determined by Q; sizing does not change candidate order. A pair is accepted only when both sizing portfolios can meet instrument lot, leverage and public order-book fill gates.

Equal exposure targets approximately 1x current NAV notional on each leg. Inverse volatility uses the existing trailing 30 completed daily paired-return observations, even for weekly-Q signals. The quieter leg receives the larger share. If the required history or valid volatility is unavailable, sizing falls back to 50/50.

Both sizing alternatives retain the same 2x NAV total gross exposure and 2x maximum position leverage per leg. Inverse-volatility target leg fractions are twice their normalized weights, so the two fractions sum to 2. No volatility-matching leverage overlay is applied. The existing per-leg ATR stop and paired flatten mechanics are reused.

The weekly decision is a full close-and-reopen refresh, matching the existing strategy's refresh policy but occurring only at the weekly decision cadence. If no qualifying executable long/short candidates exist, the prior paired book is closed and the account remains flat. If candidates exist but simulated fills fail, the old book remains intact and the frozen weekly shortlist is retried on subsequent five-minute runs without recalculating Q. The weekly watermark advances only after a complete decision, a definitive flat decision, or a risk-stop block.

## Operating cadence

The existing serialized MEXC paper workflow remains the only scheduler. The weekly decision step is deliberately ordered immediately after the MEXC daily market-data / daily-portfolio cycle has refreshed and committed its market data, and before the separate BTC-relative daily simulation and its reporting. This gives the weekly portfolios priority in the first eligible five-minute workflow invocation after the weekly close, rather than waiting for unrelated downstream simulation work.

- Every five minutes: mark all eight portfolios, reconcile funding, update daily drawdown and paired-stop controls, append equity snapshots and update the current UTC day's NAV observation.
- First eligible five-minute invocation after the weekly candle closes (Monday 00:00 UTC): use the freshly refreshed, complete Sunday daily candle, calculate each applicable ranking, select a common pair for the equal/inverse sizing pair, and execute the paper refresh in that same workflow run.
- The weekly engine records the GitHub workflow run start time and the exact weekly candle-close timestamp so decision latency can be audited.
- If the market-data refresh or coverage gate is incomplete, do not advance the weekly watermark or use a partial week. The next five-minute invocation retries the same completed-week cutoff; if an execution is pending, it retries the frozen shortlist rather than recalculating the signal.
- Daily reporting: derive the latest daily NAV observations from five-minute snapshots. No additional daily decision workflow is required.

GitHub scheduled workflows are best-effort and can start late. The design therefore means the first eligible five-minute run after close, with data-readiness gating and auditable latency, not a guarantee of execution at an exact wall-clock second.

The original daily USD-relative and BTC-relative simulations continue to run on their existing logic and cadence. They are not read, merged, reinitialized or modified by the weekly engine.

## State and recovery

Eight unique account IDs and strategy IDs are used. Each account owns its cash, positions, realized and unrealized P&L, funding, fees, risk state, trade history, daily NAV series and five-minute equity curve.

The weekly engine reads and verifies the shared immutable event chain. On first activation it publishes recovery probes for all missing account IDs without initializing financial state. A subsequent fresh state-branch checkout verifies those probes before the eight 100 USDT accounts are initialized. All weekly account events are appended in one serialized state batch. The existing GitHub state publisher verifies exact read-back and fast-forward-only chain continuity.

If PAPER_STATE_WRITE_ENABLED is false, no weekly account is initialized or written. An incomplete daily market-data watermark, missing active-instrument history, missing ticker or invalid benchmark blocks weekly decisions without advancing the weekly decision watermark. Existing positions continue through the established monitoring and risk path.

## Reporting

The engine publishes:

- WEEKLY_PAPER_STATUS.md with account balances, positions, performance, signal/decision timestamps and monitoring status.
- WEEKLY_PAPER_TRADE_JOURNAL.md with weekly decisions, entries, exits and pending execution outcomes.
- Eight separate SVG equity curves.
- Machine-readable JSON and Markdown cycle diagnostics under the MEXC market-data reports directory.

Daily NAV rows are the latest five-minute NAV observation for each UTC date. The five-minute equity history is retained independently from the daily reporting series.

## Validation and safety

Unit tests cover UTC week boundaries, complete-week aggregation, missing daily candles, look-ahead prevention, daily execution-history preservation for weekly signal rankers, and fixed gross exposure under equal and inverse-volatility sizing. The full Ruff and pytest suites remain required.

Paper-only boundary: the engine uses public MEXC market data and simulated fills. It does not use exchange credentials, private endpoints, wallets, proxy/VPN infrastructure or live order submission.
