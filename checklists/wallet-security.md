# Checklist: Wallet Security (`checklists/wallet-security.md`)

- [ ] Zero seed phrases, mnemonics, passphrases, private keys, or `xprv` enter JavaScript/Hermes, logs, telemetry, errors, snapshots, or network.
- [ ] `native/rava-signer` contains zero network crates, zero `unsafe`, zero `println!`/`eprintln!`/`dbg!`, and zero secret-exporting FFI fields.
- [ ] Wallet creation, import classification, seed reveal/export run strictly inside dedicated Native Secret UI (`FLAG_SECURE` Android / opaque blur overlay iOS).
- [ ] Keyboard learning, autofill, spellcheck, and predictive text disabled on native secret inputs.
- [ ] QR import frames stay in memory only (never saved to disk/gallery).
- [ ] Wallet lock state verified **natively** on every privileged bridge call (never trusting JS flags).
- [ ] Android `minSdk = 24`: StrongBox probed by capability with TEE fallback; `allowBackup="false"` + `dataExtractionRules` exclude vault.
- [ ] iOS `>= 15.1`: Secure Enclave **P-256 only** (ECDH → HKDF-SHA256 → AES-256-GCM); Keychain `kSecAttrAccessibleWhenPasscodeSetThisDeviceOnly`.
- [ ] Dual DEK wrap (biometric + PIN) prevents permanent lockout on biometric re-enrollment.
- [ ] Watch-only wallets tagged in domain AND rejected natively by signer.
- [ ] `xprv`/`yprv`/`zprv`/`tprv`/`uprv`/`vprv` explicitly rejected as `DeferredFormat` (`ADR-0015`).
- [ ] Crypto primitives wrapped in LTR isolation (`\u2066...\u2069`) inside RTL Persian UI.
- [ ] Best-effort zeroization documented honestly (never claimed as absolute immunity).
- [ ] Default telemetry stays `NoOpTelemetrySink` (`ADR-0010` / `OQ-012`).
