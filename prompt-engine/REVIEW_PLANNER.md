# Review Planner (`prompt-engine/REVIEW_PLANNER.md`)

Defines verification gates, checklist routing, and self-review criteria included inside compiled prompts (especially Modes C, D, F, G).

## 1. Automated & Manual Verification Order

1. **Format & lint:** `pnpm format:check && pnpm lint` (TS) / `cargo fmt --check && cargo clippy --all-targets -- -D warnings` (Rust) / `forge fmt --check` (Solidity).
2. **Build & typecheck:** `pnpm build && pnpm typecheck` (`--concurrency=2` on M1).
3. **Tests & boundaries:** `pnpm test` (incl. `tests/architecture-boundaries.test.ts`), `cargo test`, `forge test`.
4. **Security & supply chain:** `pnpm security:secrets`, `pnpm audit --audit-level=high`, `cargo audit`, `cargo deny check`, `slither` (for Solidity if installed).
5. **Diff inspection:** Check `git diff --stat` and `git status -s` to confirm zero unintended files, zero secret leakage, zero unrequested dependency/ADR/flag changes.

## 2. Checklist Pairing

Attach only relevant checklists from `checklists/`:
- Wallet / native / secret UI → [`../checklists/wallet-security.md`](../checklists/wallet-security.md)
- Crypto / FFI / envelopes / Ed25519 → [`../checklists/cryptography-review.md`](../checklists/cryptography-review.md)
- RPC / transport / remote config / indexer / price → [`../checklists/rpc-security.md`](../checklists/rpc-security.md)
- Transaction lifecycle / signing / fees / UTXO → [`../checklists/transaction-safety.md`](../checklists/transaction-safety.md)
- Solidity / smart contracts → [`../checklists/solidity-security.md`](../checklists/solidity-security.md)
- Cross-cutting blockchain invariants → [`../checklists/blockchain-security.md`](../checklists/blockchain-security.md)
- Test quality → [`../checklists/testing-completeness.md`](../checklists/testing-completeness.md)
- Release / pre-prod → [`../checklists/release-readiness.md`](../checklists/release-readiness.md)

## 3. Independent Audit Triggers

Flag explicitly in the review report when changes warrant an **independent third-party human audit** (never substitute automated/AI review!):
- Any cryptographic signing, KDF, AEAD envelope, or FFI memory-boundary change
- Keystore/Secure Enclave/StrongBox storage changes
- Smart contracts holding user funds or handling upgrades/oracles/signatures
- Production remote-config trust-root key ceremonies
- Pre-beta / pre-mainnet release candidate (`Phase 10–11`)
