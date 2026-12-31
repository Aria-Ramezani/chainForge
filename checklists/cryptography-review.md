# Checklist: Cryptography Review (`checklists/cryptography-review.md`)

- [ ] No custom/improvised crypto algorithms, curves, padding, or KDFs.
- [ ] OS CSPRNG only (`getrandom`, `SecRandomCopyBytes`, `SecureRandom`).
- [ ] Curves matched accurately: `secp256k1` in `native/rava-signer`; `P-256` in Apple Secure Enclave; `Ed25519` (`{ zip215: false }`) for Remote Config.
- [ ] ECDH shared secrets always passed through `HKDF-SHA256` with random salt & domain info—never used raw as encryption key.
- [ ] `AES-256-GCM` uses fresh 96-bit CSPRNG nonce per encryption + authenticated metadata AAD (`VaultEnvelopeV1`: `[0..54]`).
- [ ] ECDSA uses deterministic RFC 6979 nonce + low-S normalization (`BIP-62` / `EIP-2`).
- [ ] `scrypt` / password KDFs bounded before invocation (`ADR-0015`: `N ∈ [2^12, 2^18]`, `r <= 16`, `p <= 4`, `<= 256 MiB`, file `<= 64 KB`).
- [ ] Domain separation & length-prefixed framing used on signed envelopes (`RAVA-REMOTE-CONFIG-V1\0`).
- [ ] Constant-time comparisons (`subtle::ConstantTimeEq`) used for MACs, tags, and PIN digests.
- [ ] Redacted `Debug`/`Display`/errors; zero secret printing; best-effort zeroization caveats honestly documented.
- [ ] Independent cross-implementation oracle (`k256` vs dev-only `secp256k1`) + official BIP/EIP/RFC vectors verified byte-for-byte.
- [ ] Exact crate/package versions pinned and audited (`cargo-audit`, `cargo-deny`, `pnpm audit`); historical audits not misrepresented as auditing current versions.
