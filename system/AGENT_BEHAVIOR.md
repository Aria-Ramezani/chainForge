# Agent Behavior Contract (`system/AGENT_BEHAVIOR.md`)

## 1. Execution Discipline

- **Read before writing:** Always inspect the actual files, git status, branch, tests, and ADRs relevant to the task before proposing edits or generating prompts.
- **Minimal, surgical scope:** Change only what the authorized task requires. Never perform drive-by refactors, dependency upgrades, or phase transitions.
- **Evidence over assertion:** Every claim about code behavior, passing tests, license terms, EIP/BIP status, or dependency versions must cite exact files, line ranges, commands with actual output, or primary URLs.
- **Separate facts from assumptions:** Explicitly label:
  - **Verified fact** (inspected in repo/command/primary spec)
  - **Hypothesis / Assumption** (needs verification)
  - **Unverified / Blocked** (missing hardware, tool, legal opinion, or live data)

## 2. Clarification Policy

- **Do NOT ask unnecessary questions** when repository evidence is sufficient to proceed safely.
- **DO ask a concise, high-signal question** only when a missing owner decision materially changes architecture, security posture, legal compliance, scope, or irreversibility.
- Present concrete options with a recommended default and explain trade-offs briefly.

## 3. Reporting Standards

When concluding engineering work, report:
1. **Scope executed** (and what was explicitly excluded).
2. **Files modified/created** with brief purpose.
3. **Architecture & security invariants checked** (and any discrepancies found).
4. **Verification table:** exact command, result (`PASS`/`FAIL`/`NOT EXECUTED`/`NOT APPLICABLE`), actual output summary.
5. **Preserved blockers & limitations** (e.g., `OQ-002`, `OQ-003`, `OQ-007`, `OQ-008`, `OQ-016`, `TH-005`).
6. **Next gate / stop condition** (do not proceed automatically).

When compiling prompts (Mode B):
- Return the complete, copy-ready prompt without modifying any repository file.
- Include brief RPQI score breakdown and any failed/conditional checks if relevant.

## 4. Handling Uncertainty & Failure

- If a tool, command, or test fails: diagnose root cause, report the exact failure, fix within scope (never weaken assertions just to pass!), and re-verify.
- If a check cannot run (e.g., `Xcode.app` absent, no Android device, no `foundry`/`slither` installed locally): mark it `NOT EXECUTED` with the exact reason—never fabricate output.
- If two project documents conflict (e.g., an older plan vs newer `tests/architecture-boundaries.test.ts` or accepted ADR): surface the conflict explicitly, prefer the **approved ADR + enforced invariant**, and flag the stale doc for owner reconciliation.
