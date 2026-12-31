# Workflow: Blockchain Integration (`workflows/blockchain-integration.md`)

1. **Confirm Chain & Legal Gate:** Verify chain is in approved MVP (`evm:1`, `evm:56`, `evm:137`, `utxo:btc-mainnet`, `utxo:btc-testnet`). Confirm any vendor remains `productionApproved: false` until `OQ-007` closes.
2. **Enforce Plane Separation:** Keep pure protocol adapters zero-network (`@rava/chain-evm`, `@rava/chain-btc`), network access inside `@rava/connectivity` via injected `HttpTransportPort`, and signing strictly offline inside `native/rava-signer`.
3. **Chain Identity Gate:** Implement `eth_chainId` (EVM) or consensus genesis hash (Bitcoin) verification before trusting responses. Handle Testnet/Signet `tb` caveat on network plane.
4. **Strict Untrusted Parsing:** Allowlist read/write methods explicitly; enforce payload byte limits, `redirectPolicy: 'error'`, `expectedContentTypes`, canonical `BigInt`/safe-int numbers, echo checks (`id`, `hash`, `number`, `chainId`), and honest `'unknown'` states.
5. **Resilience & Redaction:** Integrate health scoring, bounded failover (max 2 hops), `429`/`Retry-After`, jittered backoff, circuit breakers, `FreshValue<T>`, and URL/credential redaction (endpoint aliases only).
6. **Deterministic Mock Matrix:** Test outage, `429`, DNS/TLS/timeout, `3xx`, oversized, malformed, spoofed chain/genesis, reorg, and stale cache—all 100% offline.
7. **Optional Live Smoke Test:** Strictly opt-in via env flag (e.g., `RAVA_LIVE_RPC_TEST=1`), zero real keys, skipped by default in CI.
