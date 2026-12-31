# Checklist: RPC & Connectivity Security (`checklists/rpc-security.md`)

- [ ] `tsconfig.base.json` stays `"lib": ["ES2022"]`; zero DOM globals (`fetch`, `XHR`, `axios`, `AbortController`, `TextEncoder`) in `@rava/connectivity`.
- [ ] `@rava/connectivity` has zero dependencies on `@rava/chain-evm` or `@rava/chain-btc`.
- [ ] HTTPS enforced in production (loopback `http://` only when explicitly flagged for dev); `redirectPolicy: 'error'` rejects `3xx`.
- [ ] Bounds enforced: `timeoutMs <= 10_000`, req `<= 128 KiB`, res `<= 1 MiB` (ceiling `4 MiB`, checked on `Content-Length` + streamed bytes), URL `<= 512`, `expectedContentTypes`.
- [ ] Granular error taxonomy classifies `DNS`, `TLS`, `TIMEOUT`, `TRANSPORT`, `RATE_LIMITED`, `POLICY_BLOCKED`, `CHAIN_MISMATCH`, `MALFORMED_RESPONSE`, `RESPONSE_TOO_LARGE`, `CIRCUIT_OPEN`, `CONFIG_INVALID`, `PROVIDER_DISAGREEMENT`.
- [ ] `CONFIG_INVALID` never retries or penalizes healthy providers; bounded failover (`<= 2` hops) + jittered backoff + `429`/`Retry-After` + circuit breaker.
- [ ] Strict JSON-RPC 2.0 envelope (no batch array, exact `id`, no dual `result`+`error`, method allowlist, canonical hex, identity echo checks).
- [ ] Bitcoin REST GET-only, strict path-segment regex, no query/fragment in base URL, genesis block hash verified.
- [ ] Remote config verifies Ed25519 `{ zip215: false }`, canonical non-small-order keys, no duplicate keys across all statuses, monotonic version anti-rollback, strict ISO UTC calendar dates, rotation rules.
- [ ] All URLs, paths, queries, `ws://`/`wss://`, `Basic`, `Authorization`, `X-API-Key`, and `key=` redacted; endpoint aliases only emitted.
- [ ] Every unreviewed provider stays `productionApproved: false` (`OQ-007`); zero embedded API keys; zero circumvention logic.
- [ ] Price Engine outage cannot block RPC/Balance/Send; `FreshValue<T>` never turns `stale`/`null` into `fresh`/`0`.
