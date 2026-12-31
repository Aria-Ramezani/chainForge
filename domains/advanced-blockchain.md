# Advanced Blockchain Engineering (`domains/advanced-blockchain.md`)

> **Scope Guard:** Most items below (L2s, Account Abstraction, ZK, Cross-Chain Bridges, MEV protection relays, TRON, Solana) are **OUTSIDE RAVA Wallet MVP** (`ETH`, `BSC`, `Polygon`, `BTC`). Never add them to RAVA without an explicit ADR and owner approval.

## 1. Account Abstraction (`EIP-4337` & `EIP-7702`)

- **`EIP-4337` (Final `2026-06-02`):** Alternative mempool of `UserOperation`s processed through a singleton `EntryPoint`. Security focus: validation-vs-execution phase separation (storage/opcode restrictions to prevent bundler DoS), paymaster sponsorship griefing, signature-aggregator validation, nonce key channels, and accurate gas overhead accounting (`preVerificationGas`).
- **`EIP-7702` (Final, Pectra):** EOAs sign an authorization tuple (`0x05 || rlp([chain_id, address, nonce])`) delegating code execution to a contract. Security focus:
  - **Delegation phishing risk:** A malicious `chain_id = 0` authorization lets attackers hijack an EOA across **all** EIP-7702-enabled chains!
  - Storage namespace collision when switching delegated implementations (prefer `ERC-7201`).
  - Clear-signing MUST prominently highlight `chain_id`, target delegate address, and revocation (`address(0)`).

## 2. L2 Rollup & Cross-Chain Security

- **Optimistic vs ZK Rollups:** Challenge-window assumptions (e.g., 7-day finality for canonical exits) vs validity proof soundness & prover liveness/upgrade-key risks.
- **L2-specific execution differences:** Sequencer uptime feed checks for lending/oracles; L1 data-availability fee component (EIP-4844 blob gas); differing `block.number`/`prevrandao`/precompile support; `PUSH0`/`TSTORE` opcode support.
- **Cross-chain messaging / bridges:** Verify exact source `chainId` + sender contract + message nonce/uniqueness + proof finality on destination. Watch compromised multisig/relayer sets, replay after hard forks, and gas griefing on destination retries.

## 3. MEV, Ordering & Privacy-Aware Execution

- Transaction ordering attacks: front-running, back-running, sandwich attacks, liquidation racing, JIT liquidity, cross-domain arbitrage.
- Mitigations: tight user-controlled slippage (`minAmountOut`), short `deadline`, commit-reveal schemes, batch auctions, and private/protected transaction submission (disclose trust shift from public validators to relay/builder operator!).

## 4. Zero-Knowledge & Applied Cryptography (Architectural Checklist)

When evaluating ZK circuits, threshold signatures (MPC/TSS), or BLS/Schnorr multisig:
- **Under-constrained circuits** (missing range checks, unconstrained intermediate witnesses → forged proofs!).
- **Fiat-Shamir soundness:** Hash **all** public inputs and transcript messages to avoid weak challenges.
- **MPC/TSS wallets:** Never treat threshold signing as automatically "superior" to single-key hardware isolation—evaluate key-share custody, collusion threshold, refresh/resharing protocol security, vendor lock-in, and recovery guarantees.
- **Audit maturity & pinned trusted setup / SRS ceremonies:** Require peer-reviewed papers, maintained audited implementations, and exact spec references.
- **Legal/jurisdiction check (`OQ-007`):** Confirm privacy/export-control rules before introducing specialized cryptography or relay services.

## 5. Non-MVP Chain Extension Points (Reference Only)

- **TRON / Solana** remain **deferred** post-MVP (`ADR-0016`). If ever approved via ADR: evaluate distinct curves (`ed25519` for Solana vs `secp256k1`), account/rent/resource models (`energy`/`bandwidth` on TRON, `PDA`/ATA/compute units on Solana), blockhash expiry vs nonce replay, and legal/sanctions posture (`OQ-007`).
