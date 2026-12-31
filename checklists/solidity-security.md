# Checklist: Solidity Security (`checklists/solidity-security.md`)

Aligned with OWASP Smart Contract Top 10 (2025 & 2026):
- [ ] **SC01 Access Control:** Every privileged/upgrade/init/mint/withdraw path guarded; `Ownable2Step` / RBAC; no `tx.origin` auth.
- [ ] **SC02 Business Logic:** State machine invariants enforced; ERC-4626 inflation/first-depositor mitigated; slippage & deadlines enforced.
- [ ] **SC03 Oracles:** No spot AMM reserves; staleness/round/sequencer-uptime & decimal scaling checked.
- [ ] **SC04 Flash Loans:** No single-tx governance/ratio/callback assumptions exploitable atomically.
- [ ] **SC05 Input Validation:** Zero-address, array length, bounded loops, no arbitrary `target.call(data)`, valid `chainId`/nonce/deadline.
- [ ] **SC06 External Calls:** Checked returns, safe ERC-20 wrappers, non-standard token quirks (no bool, fee-on-transfer, rebasing), returnbomb bounded.
- [ ] **SC07 Arithmetic & Rounding:** Multiply before divide; rounding favors protocol solvency; safe downcasts; decimal scaling explicit.
- [ ] **SC08 Reentrancy:** CEI + guard covering single/cross-function, cross-contract, read-only reentrancy, and ERC-721/1155/777 callbacks.
- [ ] **SC09 Overflow/Underflow:** Every `unchecked {}` and Yul block mathematically proven safe.
- [ ] **SC10 Proxies & Upgrades:** `_disableInitializers()` in implementation constructor; `initializer`/`reinitializer` safe; storage layout diff / ERC-7201 verified.
- [ ] **Signatures:** EIP-712 `chainId` + `verifyingContract` + `nonce` + `deadline`; low-S malleability check; `ecrecover != address(0)`; no `abi.encodePacked` hash collision.
- [ ] **Randomness & DoS:** No weak on-chain randomness; pull-over-push payments; bounded arrays.
- [ ] **Build Reproducibility:** Exact `solc` version, `evmVersion` compatibility, optimizer runs, `viaIR`, and commit SHA recorded.
