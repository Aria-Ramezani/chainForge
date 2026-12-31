# Workflow: Release Validation (`workflows/release-validation.md`)

1. **Freeze Candidate:** Confirm exact commit SHA, clean tree, reproducible toolchain versions, and pinned CI Action SHAs.
2. **Execute Release Checklist:** Run [`../checklists/release-readiness.md`](../checklists/release-readiness.md) completely.
3. **Supply Chain & Licenses:** Verify lockfiles (`--frozen-lockfile`, `Cargo.lock`), regenerate CycloneDX SBOM (`pnpm security:sbom`), run `pnpm audit`, `cargo audit`, `cargo deny check`, secret scan, and verify `NOTICE` accuracy.
4. **Legal & Blocker Gates:** Confirm status of `OQ-002` (iOS), `OQ-003` (Android hardware), `OQ-007` (legal/ToS/sanctions — zero unapproved `productionApproved: true`!), `OQ-008` (brand), `OQ-016` (NDK), and `TH-005` (`Critical`).
5. **Independent Audit Verification:** Confirm required third-party audits are completed (or explicitly list open Critical/High blockers preventing release!).
6. **Go / No-Go Report:** Emit honest `PASS` / `BLOCKED` / `FAIL` gate decision with exact evidence. Wait for explicit owner sign-off—never auto-ship or auto-flip flags.
