# 

Proven operational patterns for running Hermes in production.

- **Nightly self-evolution + guardrail verification** - Run self-evolution cycles during off-peak hours with automated regression testing to catch drift before it reaches production.
- **Memory pressure management with Honcho/Hindsight** - Monitor memory utilization, set retention policies, and archive stale context to prevent memory bloat and performance degradation.
- **Tune session timeout/expiry early** - Configure session timeouts appropriate to your workflow cadence. Too short breaks long-running tasks; too long wastes resources.
- **OpenClaw side-by-side migration strategy** - Run Hermes and OpenClaw in parallel during transition. Validate behavior parity before cutting over completely.
- **Treat USER.md and MEMORY.md as infrastructure** - Version control your agent personality and memory configuration. These files are as critical as production configs.

---
