# Workflow: Feature Development (`workflows/feature-development.md`)

1. **Gate Check:** Confirm active phase/stage authorization, clean branch (`git status`), and no unresolved ADR/owner blockers.
2. **Context Inspection:** Read affected package exports, existing tests, relevant ADRs, and `tests/architecture-boundaries.test.ts`.
3. **Design Minimal Slice:** Define types, error codes, input bounds, and exact-math invariants before editing. Avoid new dependencies unless approved & live-checked.
4. **Implement:** Write clean, surgical code strictly inside authorized files. Preserve `ES2022` lib (no DOM globals in pure packages), zero-JS-secret, offline `rava-signer`, and EVM/BTC separation.
5. **Test:** Add unit, negative/hostile, boundary, and vector/property tests (deterministic offline mocks). Never weaken existing assertions.
6. **Verify:** Run relevant format, lint, build, typecheck, test, secret scan, and dependency audit commands (with `--concurrency=2` / `CARGO_BUILD_JOBS=2` on 8 GB M1).
7. **Self-Review:** Run matching checklist(s) in `checklists/`. Check `git diff --stat`.
8. **Report & Stop:** Summarize scope, files, commands/results, preserved blockers, and limitations. Wait for owner approval before next stage/feature.
