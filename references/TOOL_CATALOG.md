# Tool Catalog (`references/TOOL_CATALOG.md`)

**Verified `2026-12-31`.** Select tools strictly by applicability, license compatibility, maintenance status, and host resource limits (8 GB M1). Never claim a tool ran unless actually executed in the session.

## 1. Smart Contract Development, Testing & Static Analysis

| Tool | Repo / Source | License | Status | Primary Use | RAVA Applicability | Key Limitations |
|---|---|---|---|---|---|---|
| **Foundry (`forge`, `cast`, `anvil`)** | `foundry-rs/foundry` | `Apache-2.0 OR MIT` | Active | Solidity compile, unit/fuzz/invariant/fork tests, ABI/bytecode inspection | External Solidity tasks & audits (not RAVA mobile core) | Fork tests need RPC URL; fuzzing is bounded, not proof |
| **Hardhat** | `NomicFoundation/hardhat` | `MIT` | Active | JS/TS Solidity dev, plugins, verification | Alternative to Foundry for existing TS contract repos | Slower fuzzing than Forge |
| **Slither** | `crytic/slither` | `AGPL-3.0` | Active | Fast Solidity AST/IR static analyzer & custom detectors | CLI tool for external contract audits (do **not** vendor code into MIT repos!) | False positives on guards; misses deep business-logic bugs |
| **Echidna** | `crytic/echidna` | `AGPL-3.0` | Active | Coverage-guided Solidity property fuzzer | External contract invariant fuzzing | Setup/harness effort; bounded random search |
| **Medusa** | `crytic/medusa` | `AGPL-3.0` | Active | High-throughput parallel Go-based EVM fuzzer | Alternative/complement to Echidna | Memory/CPU tuning needed; bounded |
| **Halmos** | `a16z/halmos` | `AGPL-3.0` | Active | Symbolic execution on Foundry-style tests (SMT/Z3) | Bounded equivalence & math checks on contracts | Path explosion, loop bounds, external call modeling |
| **Mythril** | `Consensys/mythril` | `MIT` | Stable / maintenance | EVM bytecode symbolic execution | Quick legacy bytecode checks | Slower updates; path explosion; FP rate on complex DeFi |
| **Semgrep** | `semgrep/semgrep` | `LGPL-2.1` (CE engine); Rules License v1.0; Pro proprietary | Active | Pattern-based static rules across TS/Rust/Solidity | Lightweight CI custom pattern checks (watch Rules License restrictions for SaaS!) | Syntactic/intra-file mostly (CE); needs curated rules |
| **Certora Prover** | `Certora/CertoraProver` | `GPL-3.0` (OSS prover; SaaS/enterprise separate) | Active | Deep formal verification via CVL specifications | High-value protocol invariants & multi-contract proofs | High spec cost; vacuity risk |
| **Solidity SMTChecker** | `ethereum/solidity` | `GPL-3.0` | Active (built into `solc`) | Lightweight built-in CHC/BMC assert/arithmetic checks | Zero-extra-install sanity checks on small contracts | Solver timeouts on complex state/loops |
| **Manticore** | `trailofbits/manticore` | `AGPL-3.0` | **ARCHIVED (`2026-06-24`)** | Historical reference only | **REJECT for new workflows** | Read-only, unmaintained |

## 2. Rust & Supply-Chain Security Tools (Core to RAVA `native/rava-signer`)

| Tool | Repo / Source | License | Status | Primary Use | RAVA Status | Key Limitations |
|---|---|---|---|---|---|---|
| **`cargo-audit`** | `rustsec/rustsec` | `Apache-2.0 OR MIT` | Active | Advisories/CVEs/yanked check on `Cargo.lock` | **Installed & Active** (`0.23.0` per `OQ-015`) | Advisory DB only—does not audit licenses or logic bugs |
| **`cargo-deny`** | `EmbarkStudios/cargo-deny` | `Apache-2.0 OR MIT` | Active | Advisories, SPDX licenses, bans, source registry enforcement | **Installed & Active** (`0.22.3` per `OQ-015`, `deny.toml`) | Requires explicit `deny.toml` policy maintenance |
| **`proptest`** | `proptest-rs/proptest` | `Apache-2.0 OR MIT` | Active | Rust property-based testing with shrinking | **Active dev-dep** (`1.12.0` in `native/rava-signer`) | Not coverage-guided binary fuzzing |
| **`cargo-fuzz` / `libFuzzer`** | `rust-fuzz/cargo-fuzz` | `Apache-2.0 OR MIT` | Active | Coverage-guided fuzzing for untrusted Rust parsers | **Recommended** for `keystore_v3`, `envelope`, `import_engine` | Requires nightly toolchain / target setup; report `NOT EXECUTED` if absent |

## 3. Prohibited / Rejected Dependencies (RAVA Governance)

- **`trustwallet/wallet-core`** — Archived read-only `2026-12-21`; rejected by `ADR-0004` (`OQ-005`).
- **`trailofbits/manticore`** — Archived read-only `2026-06-24`; do not select for new symbolic execution work.
- **Unreviewed heavy JS crypto/RPC bundles** (`ethers`, `viem`, `web3`, `axios`, `bitcoinjs-lib`) — Excluded from Phase 07 `@rava/connectivity` per `PHASE_07_IMPLEMENTATION_PLAN.md` (pure `ES2022` + `@noble/*` + `@scure/base` used instead).
