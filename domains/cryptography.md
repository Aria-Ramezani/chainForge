# Cryptography Engineering (`domains/cryptography.md`)

> **Golden Rule:** Never roll your own cryptographic algorithms, curves, padding schemes, or KDFs. Use maintained, peer-reviewed implementations verified against official test vectors and an independent oracle where feasible (`ADR-0013`).

## 1. Asymmetric Curves & Non-Confusion Rule (Critical for RAVA)

| Curve | Where Used | Security & Implementation Rule |
|---|---|---|
| **`secp256k1`** | Ethereum, BSC, Polygon, Bitcoin ECDSA & Schnorr (`BIP-340`) | Executed strictly inside **`native/rava-signer`** using pure-Rust `k256 0.14.0` (primary); `secp256k1 0.33.1` C-wrapper as **dev-only test oracle** (`ADR-0013`). |
| **`secp256r1` (NIST P-256)** | **Apple Secure Enclave** hardware keys | Hardware supports **P-256 only**—NEVER request `secp256k1` signing in Secure Enclave (`ENG-013`). Used solely for **key wrapping** via ECDH + HKDF-SHA256 + AES-256-GCM. |
| **`Ed25519` (RFC 8032)** | RAVA Signed Remote Config (`ADR-0017`) | Verified via `@noble/ed25519@3.3.0` + `@noble/hashes@2.5.1` with strict non-malleable `{ zip215: false }`, canonical non-small-order / torsion-free public key check (`Point.fromBytes(pk, false)`), and domain-separated length-prefixed framing (`RAVA-REMOTE-CONFIG-V1\0`). |

## 2. Signatures: Malleability, Nonces & Domain Separation

- **ECDSA Nonce `k`:** Always use **RFC 6979** deterministic nonces (or OS CSPRNG hedged nonces). Reusing or biasing `k` leaks the private key permanently!
- **Low-S Normalization (`BIP-62`, `EIP-2`):** Enforce `s <= n/2` when producing/verifying canonical ECDSA signatures to eliminate malleability.
- **Recovery ID (`v`/`yParity`):** Validate `v` bounds; never accept `ecrecover(...) == address(0)` as valid signer.
- **Domain Separation:** Always prefix/frame signed messages (e.g., `EIP-191`, `EIP-712`, `RAVA-REMOTE-CONFIG-V1\0` + uint32 BE lengths) to eliminate cross-protocol replay and field-smuggling attacks.
- **Key Rotation & Revocation:** Reject duplicate public keys across **all** states (including `revoked` vs `active`) to prevent alias shadowing (`RC-01`). Require `>= 1 active` + `>= 1 standby` when backup keys are enforced.

## 3. Symmetric Encryption, KDFs & Envelopes

- **AEAD:** `AES-256-GCM` with **fresh 96-bit CSPRNG nonce per encryption**—never reuse `(key, nonce)`. Bind metadata as **AAD** (`VaultEnvelopeV1` binds `[0..54]`: `magic("RAVA") || version(1) || security_level || vault_id || salt` per `ADR-0014`) to block downgrade, cross-vault swap, and security-level spoofing (`TEE` masquerading as `StrongBox`).
- **ECDH Key Derivation:** **NEVER use raw ECDH shared secret directly as an AES key.** Always run `HKDF-SHA256(ikm=shared_secret, salt=random_32B, info=domain_context || vaultId)` (`ENG-005`).
- **Password KDFs (`scrypt` / `pbkdf2` / `Argon2id`):** Enforce strict DoS bounds before invoking KDF on untrusted inputs! RAVA `ADR-0015` bounds Keystore v3 `scrypt`: `N ∈ [2^12, 2^18]`, `r <= 16`, `p <= 4`, total memory `<= 256 MiB`, file size `<= 64 KB`.
- **CSPRNG:** OS CSPRNG only (`getrandom`, `SecRandomCopyBytes`, `SecureRandom`). Never `Math.random()`, timestamps, or user typing alone.

## 4. Constant-Time Operations & Secret Hygiene

- Compare MACs, tags, PIN digests, and secret-dependent values in **constant time** (`subtle::ConstantTimeEq`). Avoid secret-dependent branching or indexing.
- **Best-effort zeroization:** `zeroize`/`Zeroizing` (Rust), `Arrays.fill` (Kotlin), `memset_s`/zeroing (Swift). **Never claim absolute RAM immunity**—OS paging, crash dumps, debuggers, speculative execution, and kernel compromise can still expose secrets.
- **Cross-implementation verification:** Compare independent implementations (e.g., pure-Rust `k256` vs C `libsecp256k1` test oracle) plus official BIP/EIP/RFC test vectors—byte-identical across Android and iOS (`ENG-015`).

## 5. Key Management & Storage Honesty

- Never silently rotate deterministic BIP-39 seeds (breaks user addresses). Rotate only local DEK/KEK wrapping layers on PIN/biometry/schema change (`ENG-011`).
- **Android Keystore (`minSdk 24`):** Probe StrongBox capability (`FEATURE_STRONGBOX_KEYSTORE` + catch `StrongBoxUnavailableException`), never infer from API version alone (`ENG-016`). Pair biometric-bound wrap with separate PIN-derived wrap so biometric re-enrollment never permanently locks out a PIN holder (`ENG-020`).
- **iOS Keychain:** Require `kSecAttrAccessibleWhenPasscodeSetThisDeviceOnly` (excluded from iCloud/backups). Handle unset passcode honestly without plaintext fallback (`ENG-028`).
