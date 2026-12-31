# Blockchain Architecture (`domains/blockchain-architecture.md`)

## 1. Core Architectural Layers

Reason across distinct protocol layers—never collapse them:
1. **Consensus:** Sybil resistance & ordering (`ETH` PoS Gasper; `BSC` PoSA; `Polygon PoS` Heimdall/Bor checkpoints; `BTC` PoW Nakamoto longest-chain-work).
2. **Execution:** Deterministic state transition (`EVM` account/storage VM vs `Bitcoin` Script + UTXO validation).
3. **Data Availability & Settlement:** Transaction/state commitment and finality anchor (L1 vs rollup L2 settlement guarantees).
4. **Networking & Mempool:** P2P gossip, local mempool eviction/replacement (`RBF`, gas-price ordering), non-consensus visibility.
5. **Access Plane (RPC / Indexer / Price):** Untrusted client-facing projections—never consensus authorities.

## 2. Finality, Forks & Reorgs

| Chain | Confirmation / Finality Model | Reorg Risk & Client Handling |
|---|---|---|
| **Ethereum (`evm:1`)** | Probabilistic pre-epoch → **Gasper `safe` / `finalized` checkpoints** (~2 epochs / ~12.8 min typical) | Do not treat 1-conf as irreversible; track `blockHash` and invalidate cached state on hash change. |
| **BNB Smart Chain (`evm:56`)** | PoSA fast block time + fast finality gadget | Still verify `blockHash` lineage; respect legacy fee market default. |
| **Polygon PoS (`evm:137`)** | Fast Bor blocks + Heimdall checkpoint finality | Local Bor reorgs occur; never treat 0–2 blocks as permanently final for high-value actions. |
| **Bitcoin (`utxo:btc-mainnet`)** | Probabilistic PoW (~10 min blocks; **~6 confs** conventional for high value) | Mempool txs can be replaced (`RBF`) or dropped; track `blockHash` + height regression; treat missing `status` as `'unknown'`. |

**Reorg rule:** Always store `(blockHeight, blockHash)` with confirmed records; if a subsequent fetch returns a different `blockHash` at the same height or lower tip height, mark affected entries invalidated and re-query from a common ancestor.

## 3. State Models: Account-Based vs UTXO

- **Account-based (EVM):** Mutable global balance + sequential account `nonce` + contract storage trie. Concurrency requires strict nonce tracking. Fees paid in native coin (`ETH`, `BNB`, `POL`) separate from ERC-20 token balance.
- **UTXO-based (Bitcoin):** Immutable unspent outputs `(txid, vout)` consumed atomically. No account nonce. Partial spends **require explicit change outputs** or the remainder is burned as miner fee! Parallel spends fail if they consume the same outpoint.

**RAVA Rule (`ADR-0007`, `ADR-0016`):** Keep `evm` and `utxo` as discriminated unions and separate modules—never force them into one generic balance/tx/adapter struct.

## 4. Nodes, Clients & RPC Separation

- **Execution client vs Consensus client** (post-Merge Ethereum): RPC serves execution state plus finalized/safe tags derived from consensus.
- **Archive vs Full vs Pruned nodes:** Historical state queries require archive nodes; standard full nodes prune older state tries.
- **JSON-RPC is NOT a history indexer:** Raw `eth_*` RPC cannot efficiently list all historical incoming transfers or ERC-20 logs for an arbitrary address without bounded block scanning or a separate indexer plane.
- **Separation of planes:** Keep **RPC** (chain state/broadcast), **Indexer** (tx history/discovery), and **Price Engine** (fiat quotes) isolated so failure in one plane never silently corrupts or blocks another.

## 5. L1 vs L2 Assumptions (Reference Only — Outside MVP)

When advising on L2s outside RAVA MVP: check sequencer centralization, forced-inclusion/escape-hatch exits, proof system maturity (optimistic 7-day challenge window vs ZK validity proofs), L1 data-availability fee component (EIP-4844 blobs), `chainId` collisions, and differences in `block.number`/`block.timestamp`/`PUSH0`/precompile semantics. Never add L2s to RAVA without an approved ADR.
