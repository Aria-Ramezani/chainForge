# Execution Planner (`prompt-engine/EXECUTION_PLANNER.md`)

Generates Section 11 (`IMPLEMENTATION PLAN`), Section 15 (`GIT AND CI REQUIREMENTS`), and Section 18 (`STOP CONDITIONS`).

## Required Elements

1. **Preconditions**
   - Clean working tree on the right branch (e.g., `phase/07-rpc-indexer-and-price-engine`).
   - Explicit owner approval if starting a new stage, adding a dependency, or touching an ADR.
   - Required toolchain confirmed (`node`/`pnpm`, `rustc`/`cargo`, `forge`/`slither` if applicable).
2. **Ordered Implementation Steps**
   - Prefer small, testable vertical slices:
     1. Types / contracts / pure helpers & validators
     2. Core implementation (with explicit error taxonomy & bounds)
     3. Unit, negative, vector, and boundary tests
     4. Integration / mock failure-injection tests
     5. Documentation / report updates (only what is authorized)
   - Name exact expected files (marking new files `[NEW]` vs modified `[MODIFY]`).
3. **Validation Gates (Between Steps)**
   - Run targeted tests after core logic before moving to docs/finalization.
   - Run full relevant verify suite at the end (e.g., `pnpm format:check && pnpm lint && pnpm build && pnpm typecheck && pnpm test && pnpm security:secrets` with M1 `--concurrency=2`).
4. **Commit Boundaries**
   - One cohesive logical commit per approved stage/task (e.g., `feat(phase-07): ...`, `fix(phase-07): ...`, `docs(phase-07): ...`).
   - Never bundle unrelated refactors, dependency upgrades, or skill edits into active phase commits.
   - **Never force-push or rewrite history.**
5. **Rollback Considerations**
   - Note reversibility (`high` for isolated pure modules/tests; `low/irreversible` for binary vault schemas like `VaultEnvelopeV1` or shipped signing roots → require version bump + migration plan!).
   - Explain clean revert command strategy without destructive history rewrites (`git revert <sha>` rather than `reset --hard` on shared branches).
6. **Stop Conditions**
   - Halt immediately and report to owner upon:
     - Completion of the single authorized stage/task
     - Discovery of an ADR conflict or security vulnerability outside scope
     - Unexpected failing existing test or boundary check
     - Need for a new unapproved dependency, network call, or provider flag change
     - Missing required hardware/legal/owner input
