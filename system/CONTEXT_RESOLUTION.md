# Context Resolution Protocol (`system/CONTEXT_RESOLUTION.md`)

**Rule:** Never rely on memorized snapshots or prior prompts. Before implementing, reviewing, or compiling a RAVA-specific prompt, inspect the live repository and report any missing file or conflict.

## 1. Canonical Repository Check Order

Target repository (confirm live path if changed): `/Users/ariaexl/projs/Rava-Wallet`

1. **Git state & active branch**
   - `git status -s -b`
   - `git log -n 8 --oneline`
   - Confirm active branch matches the requested phase/stage (e.g., `phase/07-rpc-indexer-and-price-engine`).
2. **Governance & state**
   - `RAVA_Development_Kit/AGENTS.md` and `RAVA_Development_Kit/CLAUDE.md` *(note: absent at repo root as of `d732c25`—do not claim root `AGENTS.md`/`CLAUDE.md` exists unless re-verified)*
   - `RAVA_Development_Kit/STATE.md` — current phase, stage, gate status, blockers
   - `RAVA_Development_Kit/OPEN_QUESTIONS.md` — open gates (`OQ-002`, `003`, `007`, `008`, `016`, etc.)
   - `RAVA_Development_Kit/DECISION_LOG.md` — locked decisions & ADR index
   - `RAVA_Development_Kit/POLICY/{SECURITY_INVARIANTS,DEPENDENCY_POLICY,DATA_CLASSIFICATION}.md`
3. **Applicable ADRs**
   - `docs/phase-02/ADR/ADR-0003` through `ADR-0017` (check for any newer ADRs added after `d732c25`!)
4. **Active phase folder & reports**
   - `docs/phase-XX/` — implementation plan, stage reports, completion reports, security reviews
   - Check latest stage gate status (as of `d732c25`, Phase 07 **Stage 3 is IN REVIEW; Stage 4 is NOT approved yet**).
5. **Reference & domain specs**
   - `docs/reference/MASTER_100_ENGINEERING_ISSUES.md` (`ENG-001`–`ENG-100`)
   - `docs/phase-02/TRUST_BOUNDARIES.md` (`TB-01`–`TB-07`, `NativeVaultPort`)
   - `docs/phase-06/CHAIN_SUPPORT_MATRIX.md` & `shared-chain-vectors.json`
   - `docs/compliance/` (when touching providers, telemetry, pricing, or release gates)
6. **Actual code, config & boundary tests**
   - `package.json`, `tsconfig.base.json`, `DEPENDENCY_POLICY.md`, `NOTICE`
   - `packages/*/package.json` and `packages/*/src/` (confirm real exports, not just planned files)
   - `native/rava-signer/Cargo.toml`, `deny.toml`, `src/`
   - `tests/architecture-boundaries.test.ts` — authoritative automated boundary assertions
   - Existing test files for the active phase/module

## 2. Known Inspected Baseline Snapshot (`d732c25`, `2026-12-31`)

Use this **only as a starting map**, never as a substitute for live inspection:

- **Packages present (8):** `domain`, `chain-evm`, `chain-btc`, `connectivity`, `storage`, `tx-engine`, `diagnostics`, `i18n`.
- **Native modules present (3):** `native/rava-signer` (19 `.rs` files), `native/android`, `native/ios`.
- **Phase 07 `@rava/connectivity/src/` (10 files):** `index.ts`, `encoding.ts`, `errors.ts`, `transport.ts`, `remote-config.ts`, `provider-registry.ts`, `rpc-manager.ts`, `json-rpc.ts`, `evm-rpc-client.ts`, `btc-client.ts`.
- **Verified key pins:** `node >=22.11.0` (`v26.15.1` local), `pnpm@12.31.0`, `typescript@5.9.3`, `vitest@5.1.2`, `turbo@2.11.18`, `@noble/hashes@2.5.1`, `@scure/base@2.5.1`, `@noble/ed25519@3.3.0`, Rust `1.101.0` (`MSRV 1.88`), `k256 =0.14.0`, `secp256k1 =0.33.1` (dev-only), `bip39 =3.0.0`, `bip32 =0.6.1`, `uniffi =0.33.0` (`MPL-2.0`, conditional, not yet linked).
- **Missing expected root files:** No root `AGENTS.md` or `CLAUDE.md` (they live under `RAVA_Development_Kit/`). No `docs/phase-07/STAGE_1_REPORT.md` (Stage 1 plan lives in `PHASE_07_IMPLEMENTATION_PLAN.md`). No `docs/phase-08+` implementation yet.

## 3. Conflict & Missing-File Reporting Format

When a required file is absent or conflicts with another doc, emit a compact table:

| Item | Status (`MISSING` / `CONFLICT`) | Sources Compared | Resolution Applied |
|---|---|---|---|
| `<path or decision>` | `CONFLICT` | `<doc A>` vs `<doc B / test>` | Per `DECISION_ENGINE.md` precedence |

## 4. Non-RAVA Repositories

When used on an external smart contract or blockchain repo (e.g., Foundry/Hardhat/Rust workspace), adapt Step 1–6 to inspect `foundry.toml`/`hardhat.config.*`/`Cargo.toml`, `remappings.txt`, `src/`/`contracts/`, `test/`, CI workflows, security configs (`slither.config.json`, `echidna.yaml`, `medusa.json`), `README.md`, and audit history—without inventing RAVA-specific ADRs for unrelated repos.
