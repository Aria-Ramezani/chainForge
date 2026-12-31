# Workflow: Smart Contract Development (`workflows/smart-contract-development.md`)

> Applicable to Solidity/EVM smart contract repos (RAVA mobile core does not ship custom smart contracts in MVP).

1. **Specify Invariants First:** Define roles, state machine, asset flows, rounding directions, upgrade model (immutable vs proxy/ERC-7201), and out-of-scope assumptions.
2. **Pin Environment:** Exact `solc` version, `evmVersion` (check `PUSH0`/`TSTORE` support on target chain!), optimizer runs, `viaIR`, remappings, and audited library versions.
3. **Implement Securely:** Apply CEI, custom errors, explicit access control (`Ownable2Step` / `AccessControl`), pull-over-push, safe ERC-20 wrappers, `_disableInitializers()` on proxy implementations, and EIP-712 domain separation where signing applies.
4. **Multi-Layer Tests (Foundry):** Unit tests, negative revert tests, fuzz tests (`bound()`), stateful handler invariant tests (ghost vars), and opt-in pinned fork tests.
5. **Static Analysis:** Run `slither` (if available; mark `NOT EXECUTED` otherwise) and review manually against OWASP SC Top 10 (2026).
6. **Gas & Build Reproducibility:** Record `forge test --gas-report` / `forge snapshot`, exact build metadata, and storage layout (`forge inspect ... storageLayout`) for upgrades.
7. **Pre-Deployment Gate:** Checklist [`../checklists/solidity-security.md`](../checklists/solidity-security.md), independent human audit trigger for funds/upgrades, zero unreviewed mainnet deployments.
