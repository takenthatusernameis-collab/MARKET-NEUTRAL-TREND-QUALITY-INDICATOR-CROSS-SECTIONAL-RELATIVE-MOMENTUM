# BTC-relative Trend-Quality Paper Simulations

**Status: implementation merged; paper accounts not yet initialized.**

**Status checked:** 2026-11-29. The two independent simulation implementations and their workflow integration are on `main`. Their financial accounts have not yet been initialized, so there are no positions, trades, fees, returns or performance observations to report.

## Accounts

| Paper book | Account ID | Starting capital | Current financial state |
|---|---|---:|---|
| Equal exposure | `mexc-btc-relative-equal-exposure-100usdt-v1` | 100 USDT | Awaiting verified recovery probe |
| Inverse volatility, risk matched | `mexc-btc-relative-inverse-volatility-100usdt-v1` | 100 USDT | Awaiting verified recovery probe |

The first eligible invocation of the serialized MEXC paper workflow publishes a separate non-financial recovery probe for each account. A later invocation must verify both probes from a fresh checkout of the `state` branch before either 100 USDT financial ledger is initialized. The BTC-relative cycle runs after the state branch is refreshed even when the original account cycle reports failure; it independently verifies the shared event chain and the BTC-relative data-readiness gate. `PAPER_STATE_WRITE_ENABLED` must be enabled.

No execution of the new BTC-relative workflow step has yet been confirmed on the merged implementation. The latest recorded scheduled run available at integration time was run #174 (2026-11-29 17:11 UTC) on an earlier commit; it failed during the original account's remote event-chain read-back verification. This status therefore makes no claim that either new account has been initialized or has traded.

## Signal and research universe

At each daily decision, each instrument's synchronized completed daily close is divided by the completed daily close of the BTC perpetual with the same quote currency. The current MEXC universe has matching benchmarks for these quote groups:

| Quote currency | BTC perpetual benchmark |
|---|---|
| USDT | `BTC_USDT` |
| USDC | `BTC_USDC` |
| USD1 | `BTC_USD1` |
| USD | `BTC_USD` |

The existing Sepiashvili Q indicator, including its current periods and threshold, is calculated on each resulting asset/BTC relative-price series. Ranking therefore measures relative trend quality against Bitcoin, not the asset's trend against the dollar. The BTC benchmark contracts are denominators only; they are not candidates.

Research spans the full active MEXC cross-margin perpetual universe for which a matching quote-currency BTC benchmark and sufficient synchronized history exist. Execution remains restricted to eligible USDT-quoted and USDT-settled perpetuals, preserving the existing turnover, lot-size, public-depth and simulated-fill gates.

## Portfolio comparison

Both books use the same daily BTC-relative Q rankings, selected long/short pair, execution timestamps, starting capital and paper accounting.

**Equal exposure:** approximately 1× NAV notional on each leg, using the existing 2× position leverage. Combined gross target is approximately 2× NAV before lot rounding and fees.

**Inverse volatility, risk matched:** use the repository's existing inverse-30-day-volatility allocation. The quieter leg receives the larger share. The overlay is the existing increase-only multiplier:

`max(1, equal	ext{-}exposure pair volatility ,/, inverse	ext{-}volatility base pair volatility)`

The notional split and leverage are increased together, retaining the portfolio-level leverage math of the established alternative path. Candidate pairs are rejected if the inverse-weighted base portfolio is already riskier than the equal-exposure portfolio (so an increase-only overlay cannot match it), or if venue leverage/quantity limits prevent the intended sizing. With fewer than 30 completed paired returns, the existing 50/50, 1×-overlay fallback is used and is explicitly not represented as a measured risk match.

## Monitoring and safety

Daily portfolio decisions use completed UTC daily candles. Five-minute workflow invocations mark equity, apply confirmed funding and monitor the existing paired ATR-stop and combined-book daily drawdown controls. Once initialized, both accounts will have independent positions and NAV inside the existing append-only, hash-chained `state` ledger. Their events are appended sequentially to that shared chain by the single serialized writer.

Paper only: no exchange orders, private endpoints, API credentials or wallet access. All fills are simulated from public market data. Five-minute risk checks are sampled, not continuous.

## Equity curves

![BTC-relative equal-exposure equity curve](btc_relative_equal_exposure_equity_curve.svg)

![BTC-relative inverse-volatility equity curve](btc_relative_inverse_volatility_equity_curve.svg)

Both charts intentionally remain empty until their corresponding financial paper state has been initialized and its first equity observation is recorded.

## Workflow and implementation

The BTC-relative cycle runs after the original MEXC paper cycle in `.github/workflows/mexc-paper-cycle.yml`. It reuses the established market-data store, MEXC public API adapter, simulated-fill logic, paper accounting, funding/stop monitoring and GitHub state publisher.

Implementation:
- `src/trend_quality/btc_relative.py`
- `scripts/btc_relative_paper_cycle.py`
- `tests/test_btc_relative.py`

No historical trades or balances are imported from the original USD-relative paper account.
