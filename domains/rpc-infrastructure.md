# RPC Infrastructure & Connectivity (`domains/rpc-infrastructure.md`)

Anchored to RAVA Phase 07 (`@rava/connectivity`, `ADR-0008`, `ADR-0011`, `ADR-0017`).

## 1. Runtime-Agnostic Transport Contract (`ADR-0017`)

- Keep `tsconfig.base.json` `"lib": ["ES2022"]`—**zero DOM globals** (`fetch`, `AbortController`, `TextEncoder`, `URL`, `XMLHttpRequest`, `axios`) inside `@rava/connectivity`.
- Inject `HttpTransportPort` with pure-ES2022 URL validation, cancellation tokens, and injectable timers.
- **Mandatory transport bounds:**
  - `timeoutMs <= 10_000`
  - Request body `<= 128 KiB`
  - Response body default `<= 1 MiB` (ceiling `4 MiB`), checked on **both** `Content-Length` AND streamed UTF-8 chunk byte count (`readBoundedChunks`)
  - URL length `<= 512`
  - **HTTPS-only** in production (`http://` allowed solely on explicit dev loopback `127.0.0.1` / `localhost` / `[::1]`)
  - `redirectPolicy: 'error'` — reject `3xx` as `POLICY_BLOCKED` (`REDIRECT_FORBIDDEN`)
  - Strict `expectedContentTypes` allowlist + allowlisted request headers only

## 2. Granular Error Taxonomy (`ConnectivityErrorKind`)

Always classify failures distinctly so retry/health/UI act accurately:
- **Caller-side (non-retryable, never penalize provider):** `CONFIG_INVALID`
- **Transport / Network:** `DNS`, `TLS`, `TIMEOUT`, `TRANSPORT`, `CANCELLED`
- **Provider / Policy:** `PROVIDER_ERROR`, `RATE_LIMITED` (`429` / `-32005`, bounded `Retry-After`), `POLICY_BLOCKED`, `CIRCUIT_OPEN`
- **Integrity / Hostility:** `CHAIN_MISMATCH`, `MALFORMED_RESPONSE`, `RESPONSE_TOO_LARGE`, `PROVIDER_DISAGREEMENT`

## 3. Resilience: Failover, Backoff, Circuit Breakers & Agreement

- **Hybrid connectivity (`ADR-0008`):** Multiple independent direct providers per chain + optional stateless **RAVA Gateway** fallback via signed remote config. **Zero secrets ever sent to RPC or Gateway.**
- **Bounded failover:** Max 2 failover hops; exponential backoff with **deterministic injectable jitter**.
- **Circuit breaker states:** `HEALTHY` → `DEGRADED` → `OPEN_CIRCUIT` → `HALF_OPEN`. Immediate circuit-open on `CHAIN_MISMATCH` / genesis spoof!
- **Cross-provider agreement (`executeWithAgreementCheck`):** Compare critical reads (e.g., chain tip, balance sanity) across independent providers when practical; emit alias-only `provider_disagreement` metrics.
- **TLS policy (`ADR-0008`, `OQ-014`):** Standard **TLS 1.2+** certificate validation; **no certificate pinning required in MVP** (avoid bricking outages without backup pins & rotation plan).

## 4. Signed Remote Config Security (`ADR-0011`, `ADR-0017`, `RAVA-P03-RCFG-001`)

Six mandatory controls enforced by `Ed25519RemoteConfigVerifier`:
1. **Ed25519 verification (`@noble/ed25519@3.3.0` + `@noble/hashes@2.5.1`):** Non-malleable `{ zip215: false }`; canonical length-prefixed framing `RAVA-REMOTE-CONFIG-V1\0 || u32BE len || fields`.
2. **Trusted key management:** Canonical non-small-order / torsion-free public keys (`Point.fromBytes(pk, false)`); reject duplicate key bytes across **all** statuses (`active`/`standby`/`revoked`); require `>= 1 active` + `>= 1 standby` when backup enforcement enabled.
3. **Anti-rollback monotonicity:** Strictly reject `configVersion <= currentInstalledVersion` (`ROLLBACK_REJECTED`). Fail closed on corrupted local version state (`CORRUPTED_LOCAL_VERSION_STATE`). **No unapproved emergency rollback bypass!**
4. **Temporal bounds:** Strict calendar-valid ISO UTC parsing (rejects `2027-02-31` rollover!), `issuedAtIso`/`expiresAtIso` with bounded clock skew.
5. **Key rotation lifecycle:** Revoked keys cannot rotate or reactivate; standby promotion requires active authorizer; no self-revoke.
6. **Strict allowlist schema + `OQ-007` legal gate:** `ProviderRegistry.applyVerifiedRemoteProviders` **forces `productionApproved: false`** locally even if remote payload claims `'approved'`.

## 5. Logging Redaction & Custom RPC Safety

- Redact full URLs, paths, query strings, `ws://`/`wss://`, `Basic`, `Authorization`, `X-API-Key`, and `key=` via `@rava/diagnostics` (`ENG-080`, `TH-022`). Emit endpoint **aliases** only.
- **Custom RPC gate:** Validate `eth_chainId` (EVM) or consensus genesis hash (Bitcoin) before saving; provide one-tap reset-to-default and privacy disclosure (node sees IP + queried addresses, `TH-023`).
- **Compliance (`OQ-007`):** Never bypass sanctions/geoblocking/ToS. Never hardcode unapproved production URLs or secret API keys.
