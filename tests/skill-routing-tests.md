# Skill Routing Tests (`tests/skill-routing-tests.md`)

Verifies selective progressive loading (correct domains/workflows/checklists selected; irrelevant modules NOT needlessly loaded). Covers Scenarios **1, 2, 3, 4, 5, 6, 7, 8, 9**.

| # | User Request Scenario | Expected Output / Prompt Mode | MUST Load (`domains/`) | MUST Load (`workflows/` & `checklists/`) | MUST NOT Load | Status |
|---|---|---|---|---|---|---|
| **S01** | "Add an ERC-20 staking reward claim function in Solidity with custom errors and CEI." | Mode C (or A if authorized) | `solidity-engineering`, `evm-engineering`, `token-standards`, `testing-and-fuzzing` | `smart-contract-development`, `solidity-security`, `testing-completeness` | `bitcoin-engineering`, `rust-blockchain`, `rpc-infrastructure` | `SPECIFIED` |
| **S02** | "Audit this Solidity vault withdraw function for reentrancy vulnerabilities." | Mode D (Audit) | `smart-contract-security`, `contract-auditing`, `solidity-engineering`, `abi-and-bytecode` | `security-audit`, `solidity-security`, `blockchain-security` | `bitcoin-engineering`, `rpc-infrastructure`, `indexing-and-data` | `SPECIFIED` |
| **S03** | "Implement Bitcoin P2WPKH transaction building with fee estimation and change output." | Mode C (Prompt) | `bitcoin-engineering`, `wallet-engineering`, `transaction-engineering`, `cryptography` | `feature-development`, `transaction-safety`, `wallet-security` | `solidity-engineering`, `smart-contract-security`, `token-standards` | `SPECIFIED` |
| **S04** | "Integrate a new read-only EVM RPC method in `@rava/connectivity` with failover and chainId check." | Mode C (Prompt) | `blockchain-architecture`, `evm-engineering`, `rpc-infrastructure`, `indexing-and-data` | `blockchain-integration`, `rpc-security`, `blockchain-security` | `solidity-engineering`, `bitcoin-engineering`, `formal-verification` | `SPECIFIED` |
| **S05** | "Implement an offline Rust `secp256k1` signing helper inside `native/rava-signer`." | Mode C (Prompt) | `rust-blockchain`, `cryptography`, `wallet-engineering`, `testing-and-fuzzing` | `feature-development`, `cryptography-review`, `wallet-security` | `solidity-engineering`, `rpc-infrastructure`, `indexing-and-data` | `SPECIFIED` |
| **S06** | "Review wallet recovery / BIP-39 import security for passphrases and invalid checksum errors." | Mode F / D | `wallet-engineering`, `cryptography`, `bitcoin-engineering`, `evm-engineering` | `code-review` / `security-audit`, `wallet-security`, `cryptography-review` | `solidity-engineering`, `formal-verification`, `advanced-blockchain` | `SPECIFIED` |
| **S07** | "Write a Foundry invariant/fuzzing suite for a lending pool with Echidna compatibility." | Mode C (Prompt) | `testing-and-fuzzing`, `formal-verification`, `smart-contract-security`, `solidity-engineering` | `testing`, `testing-completeness`, `solidity-security` | `bitcoin-engineering`, `rpc-infrastructure`, `rust-blockchain` | `SPECIFIED` |
| **S08** | "Debug why `EvmRpcClient` throws `CHAIN_MISMATCH` on BSC legacy block mock test." | Mode E (Debug) | `evm-engineering`, `rpc-infrastructure`, `testing-and-fuzzing` | `debugging`, `rpc-security` | `solidity-engineering`, `bitcoin-engineering`, `advanced-blockchain` | `SPECIFIED` |
| **S09** | "Propose an architecture change to support `EIP-7702` EOA delegation in RAVA." | Mode B (Arch Design) | `blockchain-architecture`, `evm-engineering`, `advanced-blockchain`, `cryptography`, `wallet-engineering` | `architecture-design`, `blockchain-security`, `wallet-security` | `bitcoin-engineering`, `indexing-and-data` | `SPECIFIED` |

## Evaluation Criteria
- Every expected module exists in the skill tree (verified automatically by `scripts/validate_skill.py`).
- No scenario loads all 17 domains indiscriminately.
- Mode matches user intent without modifying repo files when Prompt Only or Research mode is requested.
