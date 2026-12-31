# EVM Engineering (`domains/evm-engineering.md`)

## 1. Execution Model Essentials

- **Accounts:** EOAs (code length 0 unless delegated via `EIP-7702`) vs Contract Accounts (immutable code hash + storage trie).
- **Units:** `1 ETH = 10^18 wei`, `1 gwei = 10^9 wei`. Always represent and compute in **`BigInt`** or canonical decimal strings (`ENG-044`).
- **Gas:** `gasUsed <= gasLimit`. Total tx fee = `gasUsed * effectiveGasPrice` (+ L1 DA fee on rollups). Always validate native fee balance (`ETH`, `BNB`, `POL`) separately from ERC-20 value (`ENG-051`).
- **Nonce:** Strict per-sender sequential uint64. Local pending nonce tracking must reconcile with `eth_getTransactionCount(addr, 'pending')` to avoid gaps or unintentional replacements (`ENG-061`).
- **Revert data:** Custom errors (4-byte selector + ABI-encoded args), `Error(string)` (`0x08c379a0`), `Panic(uint256)` (`0x4e487b71`). Treat revert strings as untrusted display data.
- **Access lists (`EIP-2930`):** Optional warm-slot declarations; reduce cold SLOAD/CALL costs when gas-sensitive, never assume they bypass security checks.

## 2. Ethereum JSON-RPC Safety Rules

Mandatory defensive contract for clients (matching RAVA Phase 07 Stage 3 `json-rpc.ts` & `evm-rpc-client.ts`):
- **Method allowlist:** Read-only clients explicitly allowlist `eth_chainId`, `eth_blockNumber`, `eth_getBlockByNumber`, `eth_getBalance`, `eth_call`, `eth_getTransactionByHash`, `eth_getTransactionReceipt`. Never expose `eth_sendRawTransaction` in read-only modules.
- **Strict JSON-RPC 2.0 envelope:** Reject batch arrays when single response expected; require `jsonrpc === "2.0"`; enforce exact `id` match (no string↔number coercion); reject responses missing both or carrying both `result` and `error`.
- **Canonical hex quantities:** Reject leading zeros (except `"0x0"`), uppercase anomalies if strict, non-hex chars, negative values, and `uint256`/safe-integer overflows.
- **Chain identity gate:** Verify `eth_chainId` matches expected network (`1`, `56`, `137`) before trusting any response (`ENG-075`). Invalidate cached verification immediately on mismatch.
- **Identity echo checks:** Verify `block.number === requestedBlockNumber`, `tx.hash === requestedTxHash`, `tx.chainId === expectedChainId`, and `receipt.transactionHash === requestedTxHash` (`ENG-076`).
- **Honest status:** Missing `receipt.status` stays `'unknown'`—never coerce to success or failure.
- **Rate limits:** Map `-32005` / HTTP `429` (honoring bounded `Retry-After`) to retryable `RATE_LIMITED`; classify caller-side bad params as non-retryable `CONFIG_INVALID` so healthy providers are not penalized.

## 3. Chain-Specific MVP Differences

| Network | `chainId` | Native Coin | Fee Model | Notes |
|---|---|---|---|---|
| Ethereum Mainnet | `1` (`evm:1`) | `ETH` | `EIP-1559` | `baseFeePerGas` + `maxPriorityFeePerGas` + `maxFeePerGas` |
| BNB Smart Chain | `56` (`evm:56`) | `BNB` | `legacy` default | Blocks may omit `baseFeePerGas`; do not assume EIP-1559 (`ENG-050`) |
| Polygon PoS | `137` (`evm:137`) | **`POL`** | `EIP-1559` | Native symbol is **`POL`**, never conflate with legacy ERC-20 `MATIC` |

## 4. Key Standards & Status (Verify Current Status Before Relying)

| Standard | Scope | Status (verified `2026-12-31`) | Engineering / Wallet Rule |
|---|---|---|---|
| **EIP-155** | Replay protection via `chainId` in signature | **Final** | Mandatory for all EVM signing (`ENG-049`); never sign legacy unprotected v=27/28 on multi-chain wallets. |
| **EIP-1559** | Type-2 dynamic fee market (`baseFee` burned + tip) | **Final** | Verify network support before constructing type-2 txs. |
| **EIP-712** | Typed structured data hashing & signing | **Final** | Always bind `chainId` + `verifyingContract` in `domainSeparator`; display decoded human-readable fields, warn on blind hashes. |
| **EIP-2612** | `permit` gasless ERC-20 approvals | **Final** | Check `nonce`, `deadline`, `domainSeparator` (handle chain-fork `DOMAIN_SEPARATOR` recalculation), and front-running DoS edge cases. |
| **EIP-4337** | Smart accounts via alt-mempool `UserOperation` | **Final** (2026-06-02) | Separate `EntryPoint` validation vs execution phases; watch paymaster griefing & gas-estimation limits. |
| **EIP-7702** | Set code for EOAs (activated in Pectra) | **Final** | Extreme wallet security sensitivity: authorization list signatures (`0x05` magic) delegate EOA code! Warn prominently, enforce `chainId` scoping (avoid `chainId = 0` cross-chain delegation unless explicitly justified), verify clear-code revocation. |
| **EIP-55** | Mixed-case address checksum | **Final** | Validate checksum on mixed-case input; reject invalid checksums (`ENG-048`). |
| **EIP-2 / EIP-6093** | Low-S ECDSA / Custom token errors | **Final** | Enforce low-S canonical signatures (`s <= n/2`) to prevent malleability. |

Always distinguish **Final**, **Last Call / Review**, **Draft**, **Stagnant**, and **chain-specific non-standard behavior** before adopting any EIP.
