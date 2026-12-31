# Wallet Engineering (`domains/wallet-engineering.md`)

## 1. Non-Custodial Security Architecture

RAVA's wallet model (`docs/phase-02/TRUST_BOUNDARIES.md`):
- **TB-01 (RN UI):** Non-secret intents & display state only. **Zero** seeds/private keys in JS/Hermes.
- **TB-02 (TS Domain & Tx Engine):** Deterministic unsigned tx drafts, exact `BigInt` math, immutable `ReviewSnapshot` digest.
- **TB-03 (`native/rava-signer`):** Ephemeral native key bytes → signs → `zeroize` → returns **`signedRawTxHex` + `txHashOrId` + public descriptors only**.
- **TB-04 (Native Vault & Secret UI):** OS hardware keystore + native create/import/reveal screens (`FLAG_SECURE` on Android; opaque blur overlay + screenshot warning on iOS; auto-dismiss & lock on `onPause`/`sceneWillResignActive`).
- **Lock-state enforcement (`ENG-022`):** Every privileged bridge method verifies lock state **inside native code**—never trust JS booleans.

## 2. Creation, Import, Discovery & Recovery

- **Creation:** OS CSPRNG inside native/Rust boundary → BIP-39 (`12`/`24` words, optional passphrase) → native backup verification quiz. If skipped, persist `backupStatus: 'not_backed_up'` and surface persistent reminder (`ENG-041`).
- **Universal Import (`ADR-0015`):**
  - **100% offline classification** inside native/Rust—never send unrecognized import text to any backend (`ENG-031`).
  - Disable keyboard learning, spellcheck, autofill, predictive text on native secret inputs (`ENG-040`).
  - QR import processed strictly in memory—never save frames to gallery/temp cache (`ENG-042`).
  - Ambiguous 64-hex private key → require explicit user chain selection (`ENG-032`).
  - Duplicate wallet detection → compare canonical public fingerprint; never silently overwrite (`ENG-038`).
  - Invalid words/checksum → typed error category (`invalid_word`, `bad_checksum`) **without echoing input** (`ENG-033`).
  - Optional BIP-39 passphrase → warn explicitly that losing it causes permanent fund loss (`ENG-034`).
  - `xprv`/`yprv`/`zprv`/`tprv`/`uprv`/`vprv` explicitly rejected as `DeferredFormat`.
- **Account Discovery:** Bounded gap-limit scan (`20` default / `50` max per `ADR-0015`) across BIP-44/49/84/86 paths for Bitcoin (`ENG-035`, `ENG-055`) so users don't see an "empty wallet" after migrating from another wallet app.
- **Watch-Only Wallets (`ENG-039`):** Mark `isWatchOnly: true` in domain AND reject signing requests natively inside `rava-signer` (defense in depth beyond hiding Send UI).
- **Device Loss & Migration:** Because vaults are `ThisDeviceOnly` / `allowBackup="false"`, moving devices requires BIP-39 mnemonic (+ optional passphrase) restoration. State this honestly during onboarding.

## 3. Asset Discovery, Untrusted Metadata & Display Safety

- **Canonical `AssetId` (`ADR-0016`):** `(family, networkId, normalizedContractAddress)` for ERC-20—**excludes `decimals`, `symbol`, and `name`**!
- **Untrusted metadata:** External token `name`/`symbol`/`decimals` are attacker-controlled. Enforce byte/char caps, strip/reject **control characters and Unicode BiDi overrides** (`\u202A–\u202E`, `\u2066–\u2069`, `\u200E–\u200F`), verify bytecode presence, and mark unknown tokens **`unverified`**.
- **RTL/LTR Localization (FA/EN):** Wrap addresses, hashes, amounts, tickers, and derivation paths with Unicode LTR isolation (`\u2066...\u2069`) via `@rava/i18n` `isolateLtr()` so Persian RTL never scrambles crypto strings!
- **Honest fiat display:** Default Iranian unit **`IRT` (Toman)**; also `IRR` (Rial), `USD`, `EUR`. Exact `1 IRT = 10 IRR` `BigInt` math. Show source + timestamp + freshness (`live`/`cached_fresh`/`stale`/`unavailable`); never turn `null` into `$0`.

## 4. Signing UX & Clear-Signing Confirmation

- Every signing request binds to an immutable **`ReviewSnapshot` digest** locked at confirmation screen (`ENG-057`): chain (`chainId`), recipient, asset identity (contract address, not just ticker!), exact amount, max fee, calldata summary/warning, and expiry/nonce.
- Warn loudly on: unknown contracts, unlimited ERC-20 `approve` (`type(uint256).max`), `EIP-712` blind hashes, `EIP-7702` delegation authorizations, high-fee anomalies (`ENG-063`), and EIP-55 checksum mismatches (`ENG-048`).
- **Account Abstraction note:** If smart accounts (`EIP-4337`) or EOA delegation (`EIP-7702`) are ever proposed post-MVP, require dedicated ADR + clear-signing specification before implementation.
