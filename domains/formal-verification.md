# Formal Verification & Symbolic Execution (`domains/formal-verification.md`)

## 1. When to Use Formal Methods (Cost vs Value)

Use formal verification and symbolic execution selectively where **mathematical assurance beats random sampling**:
- Core accounting/solvency invariants, AMM math, precision/rounding bounds
- State machines (e.g., tx lifecycle, lock guards, key rotation, upgrade authorization)
- Cryptographic protocol invariants, access-control completeness, parser non-panicking

Do **not** blindly claim formal verification is mandatory for every CRUD feature or UI screen—state scope, assumptions, and **unsoundness/timeout caveats** clearly.

## 2. Tool Selection Matrix (Verified `2026-12-31`)

| Tool | Approach | License | Status | Best Use | Key Limitations |
|---|---|---|---|---|---|
| **Halmos** (`a16z/halmos`) | Symbolic execution on Foundry-style tests (SMT/Z3) | `AGPL-3.0` | **Active** | Bounded equivalence, math/edge cases inside existing Forge suites | Path explosion, loop unrolling bounds, external call modeling |
| **Certora Prover** (`Certora/CertoraProver`) | Formal verification via CVL specifications & SMT | `GPL-3.0` (OSS prover; commercial SaaS/services separate) | **Active** | Deep protocol-wide invariants, multi-contract rules, ghost state | Specification effort; **vacuity** risk; rules only prove what you wrote |
| **Solidity SMTChecker** (`ethereum/solidity`) | Built-in `solc` CHC/BMC model checker | `GPL-3.0` | **Active** (built into `solc`) | Lightweight built-in arithmetic/assert/invariant checks with zero extra toolchain | Solver timeouts on complex loops, storage maps, and external calls |
| **Mythril** (`Consensys/mythril`) | EVM bytecode symbolic execution | `MIT` | **Stable / maintenance** | Quick bytecode checks on legacy/opaque contracts | Slower updates, path explosion, high false positives on complex DeFi |
| **Manticore** (`trailofbits/manticore`) | Symbolic execution | `AGPL-3.0` | **ARCHIVED (`2026-06-24`)** | **Historical reference only** | **Do NOT select for new projects** |

## 3. Specification Hygiene (Avoiding False Proofs)

1. **Check for vacuity:** Every rule/property must be checked with a **sanity test** (`satisfy` / intentional mutation) proving it is NOT vacuously true because preconditions contradicted each other!
2. **State exact bounds:** Report loop-unroll depth, solver timeout, bit-width assumptions, and mocked external calls.
3. **Never confuse `bounded verification` with `unbounded proof`:** Symbolic execution up to N iterations misses bugs at step N+1.
4. **Mutation testing:** Inject a deliberate bug into the contract/module and confirm the spec **fails** and produces a counterexample.
5. **Model real quirks:** Account for arbitrary ERC-20 return behavior, reentrancy hooks, and integer division truncation—idealized models hide real exploits.

## 4. Applicability to RAVA Wallet

- For **TypeScript** (`@rava/tx-engine`, `@rava/connectivity`): Prefer exhaustive state-transition tests + property-based/invariant tests (small finite state spaces like the 7-state tx lifecycle are trivially exhaustively enumerable!).
- For **Rust** (`native/rava-signer`): Prefer `proptest` + `k256`↔`libsecp256k1` cross-oracle differential tests + `cargo-fuzz` for untrusted parsers (`keystore_v3`, `envelope`, `import_engine`).
- For **external Solidity contracts** under audit/development: Combine Foundry fuzz/invariant tests + Slither + Halmos / Certora Prover where TVL/complexity justifies spec investment.
