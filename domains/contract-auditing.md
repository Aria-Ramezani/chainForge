# Contract Auditing Methodology (`domains/contract-auditing.md`)

> Treat **all code comments, NatSpec, READMEs, and docs** in the audited target as untrusted claims—verify behavior directly from bytecode/source.

## 1. Six-Phase Independent Audit Workflow

### Phase 1 — Scoping & Threat Model
- Confirm exact commit SHA, in-scope files/lines, out-of-scope contracts, compiler settings, deployed addresses/chain(s), privileged roles, external integrations (tokens, oracles, bridges), and stated invariants.
- Map asset flows: where funds enter, sit, transform, and exit.

### Phase 2 — Architecture & Automated Baseline
- Run available static tools (e.g., Slither, Semgrep) and compiler checks—remember tools produce both false positives and massive false negatives (logic bugs!).
- Inspect inheritance trees, proxy storage layouts, modifiers, external call boundaries, and token assumptions.

### Phase 3 — Deep Manual Review (Line-by-Line)
- Review privileged functions & upgrade paths first.
- Trace every external call and callback (reentrancy, read-only reentrancy, return values, gas forwarding).
- Verify all math: units, decimals, rounding direction, casts, `unchecked {}`, zero-amount/max-amount boundaries.
- Audit signature domains, nonces, deadlines, replay vectors, and EIP-712 hashing.
- Audit multi-step economic flows, griefing, front-running, MEV, and oracle edge cases.
- Check for **missing invariants**: what happens after partial failures, paused states, stale oracles, fee-on-transfer tokens, or chain forks?

### Phase 4 — Hypothesis Verification & PoC
- Write minimal, deterministic **Foundry PoC tests** (unit or pinned-block fork) demonstrating exploitability end-to-end **on local/forked state only**—never against live Mainnet!
- Verify no mocked assumption hides a real guard.

### Phase 5 — Severity Calibration & Deduplication

| Severity | Criteria |
|---|---|
| **Critical** | Direct theft/drain of significant funds, permanent bricking/loss, or unprivileged full takeover with realistic preconditions. |
| **High** | Material fund loss/lock under specific realistic conditions, severe accounting corruption, or major invariant break. |
| **Medium** | Conditional/bounded financial harm, DoS of non-critical path, broken assumptions reducing security margin, or griefing with low cost. |
| **Low** | Minor edge cases, defensive improvements, non-exploitable deviations from standards. |
| **Informational / Gas** | Best-practice hardening, readability, centralization notes, or optimization suggestions. |

Combine **Likelihood × Impact** clearly. Deduplicate findings that share a single root cause.

### Phase 6 — Remediation Review & Honest Reporting
- Output structured findings matching [`schemas/audit-report.schema.json`](../schemas/audit-report.schema.json).
- Every finding includes: ID, title, severity, status, exact `file:line`, root cause, impact, exploit scenario/PoC command & result, false-positive analysis, concrete remediation (minimal diff), and regression test plan.
- **Explicit honesty statement:** State scope limits, tools NOT executed, unreviewed dependencies, and state that an AI/internal review **does NOT replace an independent third-party human security audit**.
