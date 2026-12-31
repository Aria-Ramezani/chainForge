# Checklist: Transaction Safety (`checklists/transaction-safety.md`)

- [ ] Immutable `ReviewSnapshot` digest binds chainId, recipient, canonical `AssetId`, exact amount, max fee, and nonce/outpoints.
- [ ] Any edit after review invalidates digest and resets user approval.
- [ ] All 7 lifecycle states respected (`CREATED`, `SIGNED`, `BROADCAST`, `PENDING`, `CONFIRMED`, `FAILED`, `UNKNOWN_BROADCAST`).
- [ ] Broadcast timeout/drop/5xx maps strictly to `UNKNOWN_BROADCAST`—**`allowsBlindRetry` is ALWAYS `false`**.
- [ ] `SIGNED` state + deterministic `txHashOrId` durably persisted **before** calling broadcast RPC.
- [ ] Double-tap lock + idempotency key prevent duplicate submissions.
- [ ] EVM: `EIP-155` `chainId` bound; `BSC (56)` uses `legacy` fee default; native fee balance checked separately from ERC-20; Max-send subtracts max fee in `BigInt`; pending nonce reconciled.
- [ ] Bitcoin: explicit change output to internal branch (`.../1/i`); exact `sat/vB` fee (`ceil(weight / 4)`); dust threshold handled; confirmed vs unconfirmed UTXOs separated; duplicate `(txid, vout)` rejected; `BIP-125` RBF explicit.
- [ ] High-fee anomaly warning triggers before user confirms.
- [ ] Clear-signing warns on unknown contracts, unlimited `approve`, blind `EIP-712` hashes, and `EIP-7702` delegations.
- [ ] EIP-55 mixed-case checksum mismatch detected and rejected/warned; cross-chain address mismatch rejected.
