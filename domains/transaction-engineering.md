# Transaction Engineering (`domains/transaction-engineering.md`)

## 1. RAVA 7-State Transaction Lifecycle (`ADR-0009`, `@rava/tx-engine`)

```text
CREATED ──► SIGNED ──► BROADCAST ──► PENDING ──► CONFIRMED
   │           │           │            │
   └─► FAILED  └─► FAILED  ├─► UNKNOWN_BROADCAST ──► PENDING / CONFIRMED / FAILED
                           └─► FAILED
```

**Non-negotiable invariants (`tests/architecture-boundaries.test.ts`):**
- `CONFIRMED` is terminal (cannot regress to `PENDING`; reorg invalidation is handled explicitly on the history/indexer projection plane).
- **`allowsBlindRetry(state)` is always `false`**—especially for `UNKNOWN_BROADCAST` (`ENG-058`).
- Map broadcast timeouts, connection drops, and HTTP 5xx strictly to **`UNKNOWN_BROADCAST`**—NEVER to `FAILED`!
- **Persist `SIGNED` + deterministic `txHashOrId` durably BEFORE calling any broadcast RPC** (`ENG-059`) so a crash mid-send never loses tracking identity.
- Enforce UI double-tap lock + per-request **idempotency key** inside `TransactionEngine` (`ENG-060`).

## 2. Immutable Review Snapshot (`ENG-057`)

Before signing, lock a canonical `ReviewSnapshot` digest covering:
- `family` + `chainId` (`evm:1` / `evm:56` / `evm:137` / `utxo:btc-mainnet` / `utxo:btc-testnet`)
- Sender account identifier
- Recipient address (checksum-validated)
- Canonical `AssetId` (contract address for ERC-20, NEVER symbol only!)
- Exact transfer amount (base-unit integer string)
- Fee parameters & maximum fee (native coin)
- EVM `nonce` + calldata hash OR Bitcoin selected outpoints + change output + `fee_sats`

Any edit after review invalidates the digest and **resets user approval**. The native signer (`rava-signer`) re-verifies the digest before signing.

## 3. EVM Transaction Construction & Fee Management

- **EIP-155 replay protection (`ENG-049`):** Always include `chainId` in signing payload.
- **Fee models (`ENG-050`):**
  - `ETH (1)` & `Polygon (137)`: `EIP-1559` type-2 (`maxFeePerGas`, `maxPriorityFeePerGas`). Note: `maxFeePerGas >= baseFeePerGas + maxPriorityFeePerGas` headroom.
  - `BSC (56)`: `legacy` (`gasPrice`) default—never assume `baseFeePerGas` exists.
- **Nonce reconciliation (`ENG-061`):** Reconcile local pending queue against `eth_getTransactionCount(addr, 'pending')`. Surface stuck-nonce cancellation/speed-up explicitly (same nonce, higher fee, explicit user review—never silent replacement).
- **Native Max-send (`ENG-062`):** `maxTransfer = nativeBalance - estimatedMaxFee` in `BigInt`; recompute when fee tier changes.
- **Token gas check (`ENG-051`):** Verify native coin balance covers gas independently of ERC-20 amount.
- **Fee anomaly warning (`ENG-063`):** Flag excessive fees (e.g., > 10% of transfer value or abnormal spike) before user confirms.

## 4. Bitcoin Transaction Construction & Fee Management

- **Explicit change output (`ENG-052`):** Always send remainder to internal change branch (`.../1/i`) unless explicitly absorbed as dust warning.
- **Coin selection:** Prefer confirmed UTXOs (`ENG-054`); warn clearly before spending unconfirmed outputs; avoid unnecessary fragmentation; prevent duplicate outpoints.
- **Exact `sat/vB` fee calculation:** Account for script-type input/output weights (P2PKH vs P2SH-P2WPKH vs P2WPKH vs P2TR) and round up `vsize = ceil(weight / 4)`.
- **Dust check (`ENG-053`):** Reject or warn on outputs below script-type dust limit.
- **RBF (`BIP-125`):** Track `sequence < 0xfffffffe` explicitly; replacement transactions must strictly satisfy relay fee rules and preserve user review.

## 5. Reconciliation After `UNKNOWN_BROADCAST`

1. Query chain RPC / indexer by the persisted deterministic `txHashOrId` across multiple healthy providers.
2. Check EVM nonce advancement (`latest` / `pending`) or BTC UTXO spent status.
3. Offer manual user-initiated status refresh or explicit **cancel/replace** (same nonce / RBF) **only after** user review—never auto-rebroadcast silently.
