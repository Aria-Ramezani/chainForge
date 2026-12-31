# Testing, Property-Based Testing & Fuzzing (`domains/testing-and-fuzzing.md`)

> Never confuse passing unit tests with absence of bugs, and never fabricate test commands or outputs.

## 1. Multi-Layer Verification Pyramid

| Layer | Purpose | Typical Tools (RAVA / EVM / Rust) |
|---|---|---|
| **Unit tests** | Pure logic, edge cases, exact math, boundary checks | Vitest (`pnpm test`), `cargo test`, `forge test` |
| **Negative tests** | Reject malformed, hostile, spoofed, expired, oversized, wrong-chain inputs | Vitest, `cargo test`, `forge test` (`vm.expectRevert`) |
| **Official vector & parity tests** | Byte-identical compliance across standards & platforms | BIP-32/39/44/49/84/86, EIP-155/1559, `VaultEnvelopeV1` (Rust == Kotlin == Swift), `shared-chain-vectors.json` |
| **Differential / cross-oracle** | Catch implementation bugs by comparing two independent engines | `k256` vs C `secp256k1` (`ADR-0013`), reference JS/Python vs Solidity |
| **Property-based & stateless fuzzing** | Random input space exploration for invariants & round-trips | `proptest` (Rust), `forge test` fuzzing (Solidity) |
| **Stateful invariant / coverage fuzzing** | Multi-step action sequences discovering deep state bugs | **Echidna**, **Medusa**, Foundry invariant suites |
| **Coverage-guided binary/parser fuzzing** | Memory/panic/DoS bugs in untrusted parsers (`keystore_v3`, ABI, envelope) | `cargo-fuzz` (`libFuzzer`) |
| **Integration / fork testing** | Realistic interaction against deterministic mocks or pinned historical block state | Deterministic `HttpTransportPort` mocks (default CI), `forge test --fork-url ... --fork-block-number ...` (opt-in only!) |
| **Regression tests** | Lock every fixed bug/audit finding forever | Dedicated test referencing finding ID (e.g., `RC-01`..`RC-10`) |
| **Architecture boundary tests** | Enforce invariants automatically in CI | `tests/architecture-boundaries.test.ts` |

## 2. Writing High-Signal Smart Contract Fuzz & Invariant Suites

- **Bound, don't discard excessively:** Use `bound(x, min, max)` rather than wide `vm.assume()` to prevent wasted runs and skewed distributions.
- **Write handler contracts for stateful fuzzing:** Model realistic actor actions (`deposit`, `withdraw`, `borrow`, `liquidate`, `advanceTime`) with tracked **ghost variables** capturing expected totals.
- **State true protocol invariants**, e.g.:
  - *Solvency:* `asset.balanceOf(vault) >= totalExpectedLiabilities`
  - *Accounting conservation:* `sum(userBalances) == totalSupply`
  - *Monotonicity:* `nonce` never decreases; `configVersion` never rolls back
  - *Access safety:* unprivileged actor never changes admin/implementation
- **Corpus & reproducibility:** Record fuzzer seed, run count/depth, config file (`echidna.yaml`/`medusa.json`), compiler version, and shrinking counterexample. Never claim "fuzzing proved safety"—it only raises confidence within explored bounds!

## 3. RAVA Testing Rules

- **Offline & deterministic CI default:** Never depend on live RPC/Indexer/Price network access or real API keys in default `pnpm test`.
- **Opt-in live smoke tests:** Gate behind explicit env var (e.g., `RAVA_LIVE_RPC_TEST=1`) and skip cleanly by default; zero real funds or keys.
- **Throwaway fixtures only:** Zero real seed phrases or private keys in snapshots/fixtures.
- **Resource bounds (8 GB M1):** Respect `maxWorkers: 2` / `--concurrency=2` / `CARGO_BUILD_JOBS=2`.
- **Failure-injection matrix for connectivity:** Always test DNS, TLS, timeout, transport drop, `429`/`Retry-After`, redirect `3xx`, oversized payload, malformed JSON, JSON-RPC `id` mismatch, wrong `chainId`/genesis spoof, rollback/expired/tampered remote config, stale cache, and Price Engine outage isolation.
