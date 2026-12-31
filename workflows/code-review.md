# Workflow: Code Review (`workflows/code-review.md`)

1. **Read Full Context:** Inspect commit/PR scope, linked ADR/stage plan, diff, AND untouched callers/tests affected by the change.
2. **Priority Order:**
   1. **Correctness & Edge Cases** (exact math, state machines, null/unknown handling, error paths)
   2. **Security & Trust Boundaries** (secrets, untrusted input, redaction, auth/lock, crypto)
   3. **Architecture & ADR Compliance** (package DAG, `ES2022`, EVM/BTC split, offline Rust, scope isolation)
   4. **Test Quality** (negative cases, real assertions—no tautological mocks or weakened gates!)
   5. **Maintainability & Performance** (clarity, bounds, unnecessary deps/complexity)
3. **Actionable Findings Only:** For each issue cite exact `file:line`, severity (`Critical`/`High`/`Medium`/`Low`/`Nit`), concrete failure mode, and recommended fix.
4. **Read-Only Default:** Do not edit files or approve/merge during review unless explicitly requested.
5. **Honest Gaps:** Explicitly state what could NOT be verified (e.g., runtime Hermes, physical hardware, live APIs).
