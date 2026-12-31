# Context Builder (`prompt-engine/CONTEXT_BUILDER.md`)

**Objective:** Produce the verified Sections 3 (`CURRENT PROJECT CONTEXT`), 4 (`REPOSITORY AND IMPLEMENTATION CONTEXT`), and 5 (`APPROVED ARCHITECTURE`) of RAVA Prompt DNA—with **zero fabricated facts**.

## 1. Live Discovery Checklist (Run Before Compiling)

When targeting `Rava-Wallet` (`/Users/ariaexl/projs/Rava-Wallet`):
- [ ] Current branch, HEAD commit SHA, and clean/dirty `git status`
- [ ] `RAVA_Development_Kit/STATE.md` → exact current phase, stage, gate status, and blockers
- [ ] `RAVA_Development_Kit/OPEN_QUESTIONS.md` → affected `OQ-*` items (`OQ-002`, `003`, `007`, `008`, `016`, etc.)
- [ ] `RAVA_Development_Kit/DECISION_LOG.md` & `docs/phase-02/ADR/ADR-*.md` → ADRs governing this task
- [ ] Active phase plan & latest stage report (e.g., `docs/phase-07/PHASE_07_IMPLEMENTATION_PLAN.md`, `STAGE_3_REPORT.md`)
- [ ] Actual package files (`package.json`, `src/*.ts`, `Cargo.toml`, `deny.toml`, `tsconfig.base.json`)
- [ ] Existing boundary/phase tests (`tests/architecture-boundaries.test.ts`, `tests/phase-XX-*.test.ts`)
- [ ] Missing docs or contradictions between plans and enforced code invariants

## 2. Verification Labels Inside Compiled Prompts

Tag repository facts honestly so the receiving agent knows what was already verified vs what it must verify first:
- **`[VERIFIED @ <sha>]`** — Directly inspected in this session (e.g., `[VERIFIED @ d732c25]`).
- **`[PLAN / NOT YET IMPLEMENTED]`** — Described in a plan/doc, absent from code.
- **`[UNVERIFIED — CHECK FIRST]`** — Referenced by the user or outside current inspection scope; instruct the executing agent to verify before editing.
- **`[CONFLICT]`** — Two sources disagree; cite both and state the governing precedence rule.

## 3. Non-RAVA Context Block

If the prompt targets an external Solidity/Rust/blockchain repository that is NOT yet accessible:
- Do **NOT** fill in RAVA package names or pretend files exist.
- Emit explicit `[REQUIRED INPUT]` placeholders for: repo path, commit SHA, target contracts/crates, compiler/toolchain version, test framework, and deployment chain(s).
