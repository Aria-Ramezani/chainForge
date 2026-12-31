# Test Planner (`prompt-engine/TEST_PLANNER.md`)

Generates Section 12 (`TESTING STRATEGY`) and Section 13 (`FAILURE AND NEGATIVE CASES`).

## 1. Mandatory Test Layers by Task Type

| Task Type | Required Layers |
|---|---|
| **TypeScript Connectivity / Phase 07** | Unit + Negative/Hostile + Deterministic Mock Failure-Injection + Architecture Boundary + Redaction + Offline CI |
| **Rust Signer / Crypto** | Unit + Official BIP/EIP/RFC Vectors + `k256`↔`secp256k1` Cross-Oracle + `proptest` + Redacted Error/Debug + `cargo audit`/`deny` + (recommend `cargo-fuzz` for parsers) |
| **Wallet Import / Recovery** | Offline classification + Invalid/bad-checksum no-echo + `xprv` deferred + `scrypt` DoS bounds + Duplicate fingerprint + Watch-only signer rejection |
| **Transaction Engine** | Exhaustive 7-state transitions + `allowsBlindRetry` false + `ReviewSnapshot` tamper rejection + Nonce/UTXO/change/dust + Fee overflow/anomaly |
| **Solidity / Smart Contracts** | Unit + Negative (`vm.expectRevert`) + Fuzz (`bound()`) + Stateful Invariant (handler + ghost vars) + Fork test (pinned block, opt-in) + Static analysis (`Slither`) + Formal (`Halmos`/`Certora` if warranted) |
| **Bug Fix / Debugging** | Minimal **failing reproduction test FIRST** → fix → verify test passes → regression coverage |

## 2. Standard Failure & Negative Case Bank (Select Relevant!)

- **Secrets:** Sentinel phrase never appears in JS outputs, logs, errors, snapshots, or telemetry; error messages never echo invalid key/mnemonic input.
- **Chain / Network Identity:** Wrong `eth_chainId`, spoofed BTC genesis hash, `tx.chainId` mismatch, Testnet↔Mainnet address/WIF swap, cross-chain ERC-20 symbol collision (`USDT`).
- **Numeric / Math:** `0`, max `uint256`, `uint256 + 1` overflow, `satoshi > 2.1e15`, negative/NaN/Infinity prices, `1 IRT ≠ 10 IRR` regression, non-canonical hex (`0x01`, leading zeros).
- **Transport / RPC / Remote Config:** DNS, TLS, timeout (`> 10s`), `429` + `Retry-After`, redirect `3xx`, oversized `Content-Length` & chunked stream overflow, bad `Content-Type`, malformed JSON, batch array, JSON-RPC `id` coercion/mismatch, dual `result`+`error`, expired/future/impossible-date (`2027-02-31`) remote config, version rollback, duplicate key across `active`/`revoked`, corrupted local version state, self-approval attempt (`productionApproved`).
- **Data / History / Cache:** Pagination cursor loop, duplicate tx page, reorg (`blockHash` change / height drop), ambiguous direction (`unknown`), missing receipt status (`unknown`), Price Engine outage isolation, stale cache never promoted to fresh, cross-chain cache key collision, partial balance fetch ≠ complete success.
- **Solidity / Contract:** Reentrancy (direct, cross-function, read-only), unauthorized caller, double-init, uninitialized implementation, storage collision, divide-before-multiply rounding, fee-on-transfer/missing-bool ERC-20, signature replay/malleability/`ecrecover==0`, stale oracle, flash-loan skew, `permit` front-run DoS, zero/max boundary inputs.
- **Honesty:** Explicitly label tests that remain `NOT EXECUTED` (e.g., iOS `OQ-002`, Android hardware `OQ-003`, live RPC `OQ-007`, RN Metro/Hermes until Phase 09).
