# Checklist: Release Readiness (`checklists/release-readiness.md`)

- [ ] Clean tree, exact release SHA, frozen lockfiles (`pnpm install --frozen-lockfile`, `Cargo.lock`).
- [ ] GitHub Actions pinned to full 40-char commit SHAs; `permissions: contents: read`; `ignore-scripts=true` preserved.
- [ ] All checks green on exact HEAD: format, lint, build, typecheck, test, boundary tests, secret scan, `pnpm audit --audit-level=high`, `cargo audit`, `cargo deny check`.
- [ ] CycloneDX SBOM (`docs/phase-03/sbom.cdx.json`) regenerated and `NOTICE` updated (incl. `MPL-2.0` / `CC0-1.0` / `BSD-3-Clause` notices).
- [ ] Zero unresolved `Critical` / `High` security findings (or explicit signed owner risk-acceptance).
- [ ] Hardware gates verified or honestly disclosed: `OQ-002` (iOS `Xcode.app` / real SE), `OQ-003` (physical Android StrongBox/TEE), `OQ-016` (Android NDK).
- [ ] `TH-005` (`Critical` — Native Secret UI, RN bridge sentinel-phrase E2E, hardware verification) verified closed before production.
- [ ] `OQ-007` legal/sanctions/ToS/privacy/export-control opinions signed; **only cleared providers** flipped from `productionApproved: false` to `true`.
- [ ] `OQ-008` brand/trademark/domain clearance completed before public beta.
- [ ] Public Privacy Policy (EN/FA), Terms of Use, Data Retention Schedule, and Store Privacy/Data Safety labels verified.
- [ ] Independent third-party human security audit completed for crypto/vault/contracts/release candidate.
- [ ] Explicit owner sign-off recorded in `DECISION_LOG.md`.
