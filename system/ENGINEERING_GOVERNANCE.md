# Engineering Governance (`system/ENGINEERING_GOVERNANCE.md`)

## 1. Phase & Stage Isolation

- **One phase and one stage at a time.** Never pre-implement Stage `N+1` inside Stage `N`.
- Respect all preserved blockers in `RAVA_Development_Kit/STATE.md` and `OPEN_QUESTIONS.md`:
  - `OQ-002` (`Xcode.app` / iOS hardware tests — **BLOCKED**)
  - `OQ-003` (Physical Android device / StrongBox/TEE instrumented tests — **BLOCKED**)
  - `OQ-007` (Legal, sanctions, ToS, store distribution — **OPEN**, all providers `productionApproved: false`)
  - `OQ-008` (Trademark/domain clearance — **OPEN**, `RAVA` provisional)
  - `OQ-016` (Android NDK — **DEFERRED**)
  - `TH-005` (`Critical` — runtime Native Secret UI, RN bridge sentinel-phrase E2E, hardware tests remain open)
- Only close an `ENG-*`, `TH-*`, or `OQ-*` item with documented evidence and required approval.

## 2. Git & CI Safety Policy

- **Never force-push**, rebase shared branches, rewrite history, or bypass CI checks.
- **Keep tooling/skills separate** from active phase implementation commits (never mix skill work into Phase 07 commits).
- **Inspect `git status` and branch** before editing files; never commit unrelated dirty changes.
- **Commit boundaries:** Logical, reviewable commits scoped to one approved stage/task.
- **GitHub Actions hardening (`ADR-0012`):**
  - Pin every third-party Action to a full **40-character commit SHA** (never mutable tags alone).
  - Least privilege: `permissions: contents: read`.
  - Frozen lockfile: `pnpm install --frozen-lockfile`.
- **Host memory budget (8 GB M1):** `turbo run ... --concurrency=2`, bounded Vitest workers, `CARGO_BUILD_JOBS=2`.

## 3. Supply-Chain & Dependency Policy

- **Node / TypeScript:**
  - `.npmrc` enforces `save-exact=true` and `ignore-scripts=true`.
  - Pin `typescript@5.9.3` (per `ADR-0012`); keep `tsconfig.base.json` `"lib": ["ES2022"]`.
  - Check live registry version, license, transitive deps, maintenance, and `pnpm audit --audit-level=high` **before** proposing a new package.
  - Regenerate CycloneDX SBOM (`pnpm security:sbom`) when dependencies change.
- **Rust (`native/rava-signer`):**
  - Pin exact versions (`=x.y.z`) and lock `Cargo.lock`.
  - Enforce `cargo-audit` and `cargo-deny` (`deny.toml`: `yanked = "deny"`, `wildcards = "deny"`, `unknown-registry = "deny"`, `unknown-git = "deny"`).
  - Track `MPL-2.0` (`uniffi 0.33.0`, conditional per `OQ-017`) and all notable notices in `NOTICE`.
  - Keep `secp256k1 0.33.1` strictly inside `[dev-dependencies]` as independent test oracle (`ADR-0013`).
- **Archived upstream rule:** `trustwallet/wallet-core` (archived `2026-12-21`) is prohibited (`ADR-0004`). `trailofbits/manticore` (archived `2026-06-24`) must not be selected for new workflows.

## 4. Verification Gates Before Claiming Complete

For RAVA TypeScript changes (as applicable to modified packages):
- `pnpm format:check`
- `pnpm lint`
- `pnpm build`
- `pnpm typecheck`
- `pnpm test`
- `pnpm security:secrets`
- `pnpm audit --audit-level=high`

For Rust (`native/rava-signer`) changes:
- `cargo fmt --check`
- `cargo clippy --all-targets -- -D warnings`
- `cargo test` (including cross-oracle tests & `proptest` where touched)
- `cargo audit` & `cargo deny check`

For Smart Contract (Solidity) projects (when applicable outside RAVA mobile core):
- Exact compiler version & reproducible build settings
- Unit, integration, negative, fuzz/invariant tests (Foundry)
- Static analysis (Slither) & manual review against OWASP SC Top 10 (2026)

If a command was **not** run, mark it `NOT EXECUTED` (with reason), never `PASS`.
