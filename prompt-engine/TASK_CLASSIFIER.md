# Task Classifier & Mode Router (`prompt-engine/TASK_CLASSIFIER.md`)

## 1. Fifteen Intent Categories

| Intent | Typical User Signals | Default Prompt Mode | Primary Workflow |
|---|---|---|---|
| **1. New feature** | "add", "implement", "build" (new capability) | Mode C (or G if multi-stage) | `feature-development` |
| **2. Existing feature modification** | "update", "extend", "change behavior" | Mode C | `feature-development` |
| **3. Bug fixing** | "fix", "wrong value", "broken", regression | Mode E | `debugging` |
| **4. Security vulnerability** | "CVE", "exploit", "reentrancy", "leak", "bypass" | Mode D | `vulnerability-investigation` |
| **5. Architecture design** | "design", "propose ADR", "compare architectures" | Mode B | `architecture-design` |
| **6. Smart contract development** | "Solidity", "ERC-20", "vault", "proxy", "contract" | Mode C | `smart-contract-development` |
| **7. Blockchain integration** | "RPC", "indexer", "Esplora", "chain client", "adapter" | Mode C (or G) | `blockchain-integration` |
| **8. Performance optimization** | "optimize gas", "reduce latency", "memory", "alloc" | Mode C | `performance-optimization` |
| **9. Refactoring** | "extract", "simplify", "modularize" (same behavior) | Mode C | `refactoring` |
| **10. Testing** | "write tests", "fuzz", "invariant", "vectors", "coverage" | Mode C | `testing` |
| **11. Audit** | "audit", "security review", "find bugs in contract" | Mode D | `security-audit` |
| **12. Deployment / release** | "release", "deploy", "verify bytecode", "pre-prod gate" | Mode G (or F) | `release-validation` |
| **13. Documentation** | "document", "report", "spec", "ADR write-up" | Mode A / B | `architecture-design` |
| **14. Research** | "research", "compare", "check license/status", "evaluate" | Mode A | (Research output) |
| **15. Debugging** | "why is X failing", "trace", "diagnose", "flaky test" | Mode E | `debugging` |

## 2. Eight Prompt Modes (`A`–`H`)

| Mode | Name | Mandatory Distinguishing Requirement |
|---|---|---|
| **A** | **Expert Research Prompt** | Primary sources prioritized; explicit Verified Fact vs Assumption vs Unknown separation |
| **B** | **Architecture Design Prompt** | Alternatives + trade-offs matrix + ADR impact + trust-boundary/security impact |
| **C** | **Implementation Prompt** | Exact scope, verified files, ordered steps, tests, and binary acceptance criteria |
| **D** | **Security Audit Prompt** | Evidence, severity, exploitability/PoC, false-positive analysis, remediation & regression tests |
| **E** | **Debugging Prompt** | Root-cause analysis **before** any code edit; targeted fix + regression test |
| **F** | **Code Review Prompt** | Prioritizes correctness, security, architecture compliance, maintainability, performance |
| **G** | **Phased Development Prompt** | Stage isolation, commit boundaries, CI verification, explicit owner gate between stages |
| **H** | **Advanced Blockchain Prompt** | Exact EIP/BIP/RFC specs, protocol/cryptographic proofs, low-level implementation references |

## 3. Selective Domain Routing Rules

Select **only** the minimal matching set (typically 2–5 domains):
- **Solidity / ERC / DeFi:** `solidity-engineering`, `evm-engineering`, `token-standards`, `smart-contract-security`, `testing-and-fuzzing` (do NOT load `bitcoin-engineering` or `rust-blockchain`!).
- **Reentrancy / Contract Audit:** `smart-contract-security`, `contract-auditing`, `solidity-engineering`, `abi-and-bytecode` (do NOT load `rpc-infrastructure` or `bitcoin-engineering`!).
- **Bitcoin Tx / UTXO / PSBT:** `bitcoin-engineering`, `wallet-engineering`, `transaction-engineering`, `cryptography` (do NOT load `solidity-engineering` or `smart-contract-security`!).
- **EVM RPC / Phase 07:** `blockchain-architecture`, `evm-engineering`, `rpc-infrastructure`, `indexing-and-data` (do NOT load `solidity-engineering` or `formal-verification` unless auditing contracts!).
- **Rust Crypto / Signer:** `rust-blockchain`, `cryptography`, `wallet-engineering`, `testing-and-fuzzing` (do NOT load `solidity-engineering` or `rpc-infrastructure`!).
- **Wallet Recovery / Import:** `wallet-engineering`, `cryptography`, `bitcoin-engineering`, `evm-engineering` (do NOT load `formal-verification` or `advanced-blockchain`!).
- **Fuzzing / Formal:** `testing-and-fuzzing`, `formal-verification`, plus target domain (`solidity-engineering` or `rust-blockchain`).
- **L2 / EIP-4337 / EIP-7702 / ZK / Cross-chain:** `advanced-blockchain`, `evm-engineering`, `cryptography`, `smart-contract-security` (always flag MVP exclusion for RAVA!).
