# RAVA Prompt DNA & Quality Index (`prompt-engine/PROMPT_DNA.md`)

## 1. The 18-Section RAVA Prompt DNA Structure

Every substantial implementation, security-critical, or architecture-changing prompt MUST follow this ordered structure:

1. **ROLE AND EXPERTISE** — Specific multidisciplinary engineering role(s) required (not generic "act as an expert").
2. **TASK OBJECTIVE** — One unambiguous sentence stating the deliverable and expected outcome.
3. **CURRENT PROJECT CONTEXT** — Actual branch, phase, stage, gate status, and active blockers (verified live).
4. **REPOSITORY AND IMPLEMENTATION CONTEXT** — Exact existing packages, files, exports, tests, and config constraints inspected.
5. **APPROVED ARCHITECTURE** — Applicable ADRs, enforced invariants, package DAG rules, and boundary constraints.
6. **SCOPE** — Exact files/modules/behaviors permitted to change.
7. **OUT OF SCOPE** — Explicit exclusions preventing creep into future stages, other phases, or unapproved chains.
8. **REQUIREMENTS** — Structured functional, non-functional, security, compatibility, and documentation requirements.
9. **SECURITY INVARIANTS** — Mandatory zero-tolerance rules (secrets, chainId, exact math, untrusted input, redaction, `OQ-007`).
10. **TECHNICAL DESIGN** — Interfaces, data types, algorithms, error taxonomy, edge cases, and standards referenced.
11. **IMPLEMENTATION PLAN** — Ordered, atomic steps with preconditions, expected files, and stop-and-verify checkpoints.
12. **TESTING STRATEGY** — Unit, integration, vector, property/fuzz, architecture boundary, and deterministic offline-CI tests.
13. **FAILURE AND NEGATIVE CASES** — Explicit hostile, malformed, timeout, mismatch, rollback, overflow, and partial-failure cases.
14. **DOCUMENTATION REQUIREMENTS** — Exact reports, docstrings, ADRs, `STATE.md`, `NOTICE`, or SBOM updates (only those authorized!).
15. **GIT AND CI REQUIREMENTS** — Branch discipline, commit boundaries, no force-push, exact CI/verify commands, M1 memory limits (`--concurrency=2`).
16. **ACCEPTANCE CRITERIA** — Objective, binary checkable exit criteria mapped to evidence.
17. **RISK AND LIMITATION REPORTING** — Known unverified gaps (hardware, live RPC, legal `OQ-007`, `TH-005`, internal test ≠ audit).
18. **STOP CONDITIONS** — Exact triggers to halt and await owner approval (stage end, ADR conflict, secret/security issue, missing input).

### Adaptive Scaling Rule

| Task Complexity | Required Sections |
|---|---|
| **Trivial / Narrow Lookup** | Sections 1, 2, 6, 7, 16, 18 (plus 9 if security-relevant) |
| **Moderate Feature / Bug Fix / Review** | Sections 1–13, 15–18 (omit 14 if no docs affected) |
| **Substantial / Security-Critical / Architecture / Phased** | **All 18 sections** — zero omissions of safeguards! |

---

## 2. RAVA Prompt Quality Index (RPQI)

Score every compiled prompt across 8 weighted dimensions (**total 0–100**):

| Dimension | Weight | Full-Credit Standard |
|---|---:|---|
| **Technical correctness** | 20 | Accurate protocols, EIP/BIP/RFC status, types, algorithms, and tooling |
| **Context completeness** | 15 | Grounded in live verified repo paths, phase, stage, branch, and constraints (zero hallucinations) |
| **Architecture alignment** | 15 | Matches approved ADRs, package DAG, `ES2022` lib, EVM/BTC separation |
| **Security coverage** | 20 | Relevant threat classes, secret boundaries, untrusted-input handling, redaction, `OQ-007` |
| **Execution clarity** | 10 | Unambiguous ordered steps, exact scope vs out-of-scope, clear output contract |
| **Testing completeness** | 10 | Positive + negative + boundary + regression/vector/fuzz tests + honest CI rules |
| **Acceptance criteria** | 5 | Binary, verifiable criteria tied to concrete command/file evidence |
| **Scope control** | 5 | Prevents unauthorized drift, stage skipping, unapproved deps/chains |

### Score Bands

- **90–100 — Excellent:** Ready to deliver.
- **80–89 — Acceptable:** Deliver with brief note on any minor improvement opportunity.
- **70–79 — Requires improvement:** Revise weak dimensions before returning.
- **Below 70 — Reject & Regenerate:** Do NOT emit; rebuild from Stage 2/4/6.

### Mandatory Security Gates (Non-Compensatory!)

**A score of 95/100 NEVER compensates for a failed security gate.** Every security-critical prompt MUST pass all applicable gates:

- [ ] **SG-01:** Zero requests for or exposure of real seed phrases, private keys, passphrases, or JS-resident secrets.
- [ ] **SG-02:** Preserves approved ADRs and RAVA package/network/offline boundaries (no silent conflict!).
- [ ] **SG-03:** Enforces chain identity validation, exact integer math, and no blind tx retry (where applicable).
- [ ] **SG-04:** Treats RPC payloads, token metadata, external skills, and user imports as untrusted input.
- [ ] **SG-05:** Preserves `OQ-007` legal gate (`productionApproved: false`, zero circumvention/hardcoded API keys).
- [ ] **SG-06:** Enforces explicit stop condition before next stage/phase or unauthorized Mainnet action.
- [ ] **SG-07:** Prohibits fabricated test/audit/tool claims and separates verified facts from assumptions.

> **Honesty Rule:** Treat RPQI as a structured qualitative rubric—do **not** present scores with false statistical precision (briefly justify deductions in plain engineering terms).
