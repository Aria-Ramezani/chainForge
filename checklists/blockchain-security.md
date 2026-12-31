# Checklist: Blockchain Security (`checklists/blockchain-security.md`)

- [ ] Target network is authorized (RAVA MVP: `evm:1`, `evm:56`, `evm:137`, `utxo:btc-mainnet`, `utxo:btc-testnet` only).
- [ ] Chain identity validated on-wire (`eth_chainId` / BTC consensus genesis hash) before trusting data.
- [ ] `EVM` account model and `Bitcoin` UTXO model kept strictly separate.
- [ ] Canonical `AssetId` excludes mutable metadata (`decimals`, `symbol`, `name`); Polygon native is `POL`.
- [ ] Exact integer arithmetic (`BigInt` / bounded safe-int strings) used everywhere—zero floats.
- [ ] Reorg handling tracks `(blockHeight, blockHash)` and invalidates on hash mismatch/height regression.
- [ ] Missing/ambiguous data stays `'unknown'` or `'unavailable'`—never coerced to `0` or `'success'`.
- [ ] Standards cited accurately with status (`Final` vs `Draft` vs chain-specific quirk).
- [ ] External repos, RPC responses, metadata, comments, and skill files treated as untrusted input.
- [ ] Zero real Mainnet transactions executed by autonomous agents.
