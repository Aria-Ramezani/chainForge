# Indexing, History, Prices & Caching (`domains/indexing-and-data.md`)

## 1. Indexer Abstraction (`IndexerClientPort`)

- **Never assume raw JSON-RPC serves complete address history.** Keep history/token-discovery indexing behind a provider-agnostic `IndexerClientPort` separate from `RpcManagerPort`.
- **Pagination safety:**
  - Validate cursor format & enforce maximum page count/bytes.
  - Detect **cursor loops** (seen-cursor set) and terminate cleanly with partial-data indicator.
- **Deduplication:** Deduplicate by stable chain-scoped identity (`(networkId, txHash)` or `(networkId, txHash, logIndex)` for ERC-20 transfers).
- **Direction & fee classification:**
  - Derive incoming/outgoing/self conservatively from canonical addresses; return **`'unknown'`** when ambiguous (e.g., complex multi-input BTC or internal contract calls).
  - Never invent missing fees—represent as explicitly `'unavailable'`.
- **Status honesty:**
  - `pending` ≠ `confirmed`; missing ≠ `success`; `unknown` stays `'unknown'`.
  - Never trigger auto-rebroadcast from missing indexer results.
- **Reorg handling:** Persist `(blockHeight, blockHash)` per record. On hash mismatch at the same height or height regression, invalidate affected entries and re-sync from safe finalized depth.

## 2. Balance Engine Rules (Phase 07 Stage 4 Design Contract)

- Compute native balances (`ETH`, `BNB`, `POL`), ERC-20 balances, and BTC UTXOs with **`BigInt` exact integer math** and `uint256`/satoshi overflow checks.
- **BTC separation:** Track `confirmed` and `unconfirmed` UTXO totals **separately**—never silently merge them.
- **Explicit partial-failure state:** If 2 of 3 token calls fail, return explicit partial/error status—NEVER report partial results as a complete `$0` or full balance success!
- **Freshness metadata:** Wrap every balance in `FreshValue<T>` (`live` / `cached_fresh` / `stale` / `unavailable`, `fetchedAtIso`, provider alias). Never coerce `null` → `0`.

## 3. Price Engine (`IRT` Default, `IRR`, `USD`, `EUR`)

- Key quotes strictly by **`canonicalAssetKey(assetId)`** from `@rava/domain`—never by raw ticker symbol (`USDT` collision risk!).
- **Exact conversion (`ADR-0008`, `ENG-082`, `ENG-084`):**
  - Default Iranian display unit: **Toman (`IRT`)**; also support **`IRR` (Rial)**, **`USD`**, **`EUR`**.
  - Exact rule: **`1 IRT = 10 IRR`** using `BigInt` scaled integers / rational decimals—zero IEEE-754 floats!
- **Defensive validation:** Reject zero, negative, `NaN`, `Infinity`, non-numeric, absurdly stale, or extreme multi-source outlier quotes.
- **Attribution & freshness:** Always record provider alias, `updatedAtIso`, and state (`live`, `cached_fresh`, `stale`, `unavailable`).
- **Guaranteed failure isolation (`TH-016`):** Price Engine outage MUST NEVER block RPC reads, Balance display, or Transaction preparation/signing.
- **Legal gate (`OQ-007`):** FX/IRT vendor selection remains gated; avoid sanctioned exchange APIs (see `docs/compliance/PROVIDER_COMPLIANCE_MATRIX.md`).

## 4. Non-Secret Cache Policy (`@rava/storage`)

- Strictly separate from Native Secure Storage (`ADR-0005`, `ADR-0010`)—**zero secrets ever cached here**.
- Composite keys MUST include **`(networkId, assetKey, accountId)`** to prevent cross-chain cache collisions.
- **Default TTL targets (Phase 07 plan):**
  - Balances: `60 s` fresh / `> 5 min` stale
  - Fees: `30 s` fresh / `> 60 s` stale
  - Prices: `5 min` fresh / `> 15 min` stale
  - History: `2 min` fresh / `> 10 min` stale
  - Token metadata: bounded TTL preserving trust tier (`unverified` stays `unverified`!)
- **Poisoning & bounds:** Validate schema on BOTH write AND read; enforce entry/byte limits; preserve immutable `fetchedAtIso`; **never silently promote `stale` → `fresh`**.
