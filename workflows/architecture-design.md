# Workflow: Architecture Design (`workflows/architecture-design.md`)

1. **Verify Baseline:** Inspect `DECISION_LOG.md`, `docs/phase-02/ADR/*`, `TRUST_BOUNDARIES.md`, and live code invariants. Note any conflicts.
2. **Problem Framing:** State exact driver, constraints (`minSdk 24`, `iOS >= 15.1`, `ES2022`, `OQ-007`, M1 host budget), and non-goals.
3. **Generate Options (2–3+):** Include a "minimal/no-new-dep" baseline alongside alternatives.
4. **Evaluate Trade-Offs:** Score each option using [`../system/DECISION_ENGINE.md`](../system/DECISION_ENGINE.md) (security, RAVA fit, license/supply-chain, reversibility, `OQ-007`, testability, host fit).
5. **Threat & Trust-Boundary Analysis:** Map changes across `TB-01`–`TB-07` and check whether any invariant shifts.
6. **Draft ADR (Proposed):** Status = `Proposed`, Context, Options, Decision, Security/Privacy/Product/Operational impact, Reversibility, Migration path, References.
7. **Stop for Approval:** Do **not** implement architecture changes or update accepted ADRs until explicit owner approval is recorded.
