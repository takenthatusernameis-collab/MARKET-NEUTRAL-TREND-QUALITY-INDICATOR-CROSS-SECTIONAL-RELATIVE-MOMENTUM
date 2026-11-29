# BTC-relative Paper Trade Journal

No financial events have been recorded for either new BTC-relative paper account yet.

| Paper book | Account ID | Status |
|---|---|---|
| Equal exposure | `mexc-btc-relative-equal-exposure-100usdt-v1` | Awaiting verified non-financial recovery probe and fresh state checkout |
| Inverse volatility, risk matched | `mexc-btc-relative-inverse-volatility-100usdt-v1` | Awaiting verified non-financial recovery probe and fresh state checkout |

The first successful BTC-relative workflow invocation appends separate non-financial recovery probes. Those probes do not initialize capital or create positions. Financial initialization and the first daily decision can occur only on a subsequent invocation after both probes are verified from a fresh checkout of the append-only `state` branch.

This journal is account-specific. It will record the two independent books' daily pair decisions, simulated fills, fees, funding, stop exits and paper snapshots after initialization. The original USD-relative paper journal and event history are separate and are not imported.
