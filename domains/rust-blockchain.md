# Rust Blockchain Engineering (`domains/rust-blockchain.md`)

Anchored to RAVA's `native/rava-signer` (`edition = "2024"`, `rust-version = "1.88"`, pinned toolchain `1.101.0`, `overflow-checks = true`, `panic = "abort"`, `lto = "thin"`, `strip = "symbols"`).

## 1. Ownership, Safety & Error Handling

- **Zero `unsafe` in production signer code** (`tests/architecture-boundaries.test.ts` enforces this on all `native/rava-signer/src/*.rs`).
- **Explicit error types (`thiserror`):** Typed, secret-free error enums. Never include mnemonics, keys, raw hex inputs, or passphrases in `Display`/`Debug` output or error strings!
- **Custom `Debug` redaction:** Implement redacted `Debug` (or wrapper newtypes with `ZeroizeOnDrop` + redacted `Debug`) on every secret-bearing struct. Never `#[derive(Debug)]` on secret containers.
- **No stdout/stderr macros:** Ban `println!`, `eprintln!`, `dbg!` inside signer crates.
- **Overflow hygiene:** Keep `overflow-checks = true` in release profile; prefer `checked_*` / `saturating_*` on all financial, length, KDF, and offset arithmetic.

## 2. Offline Boundary & Dependency Hygiene

- **Zero network crates** in `native/rava-signer`: no `reqwest`, `hyper`, `tokio`, `ureq`, `curl`, `isahc`.
- **No unrequested crypto crates:** Do not add `ed25519-dalek` to `native/rava-signer` when Remote Config Ed25519 lives in TS (`ADR-0017`).
- **Exact pins & `deny.toml`:** Pin `=x.y.z`, lock `Cargo.lock`, enforce `cargo audit` and `cargo deny check` (`yanked = "deny"`, `wildcards = "deny"`, `unknown-registry = "deny"`, `unknown-git = "deny"`).
- **License awareness:** Keep track of `MPL-2.0` (`uniffi 0.33.0`, conditional per `OQ-017` — document in `NOTICE`), `CC0-1.0` (`bip39`, dev-only `secp256k1`), `BSD-3-Clause` (`subtle`), `Unicode-3.0`.
- **Dev-only oracle rule (`ADR-0013`):** Keep C-backed `secp256k1` exclusively in `[dev-dependencies]`; never link it into production builds without ADR change.

## 3. FFI & Mobile Native Bindings (JNI / Swift / UniFFI)

- **Zero-secret FFI contract (`ffi_contract.rs`):** Never declare fields like `mnemonic`, `seed_phrase`, `private_key`, `entropy`, `passphrase`, or `raw_dek` across the FFI boundary. Return only opaque `vaultId`, public descriptors, `signedRawTxHex`, `txHashOrId`, and typed error codes.
- **Panic boundary safety:** Unwinding across C/JNI/Swift is UB! Catch panics (`std::panic::catch_unwind`) at every exported FFI entry point (when not using abort-only wrappers) and translate to typed error codes. Note `panic = "abort"` terminates the process rather than unwinding into foreign frames—explicitly document host crash vs error-return behavior.
- **Input validation at the boundary:** Bound byte slice lengths (`<= 64 KB` for Keystore JSON/unsigned tx), enforce valid UTF-8, reject null/dangling pointers, validate UUID v4 and enum allowlists before parsing.
- **Deterministic cross-platform parity:** Same Rust crate compiled for Android (`arm64-v8a` / `armeabi-v7a` once NDK `OQ-016` is unblocked) and iOS (`arm64`) asserting byte-identical output on shared test vectors.

## 4. Serialization & Parsing

- Parse untrusted JSON (`serde_json`) with strict size caps, depth awareness, and `#[serde(deny_unknown_fields)]` where schema-strict.
- Enforce `scrypt` bounds (`ADR-0015`) before allocation—never let attacker JSON trigger multi-GB allocations.
- Normalize Unicode **NFKD** for BIP-39 mnemonics and passphrases (`unicode-normalization`).

## 5. Testing & Supply-Chain Verification

- **Unit + Official Vectors:** BIP-32/39/44/49/84/86, EIP-155/1559, `VaultEnvelopeV1` cross-platform byte-exact test vectors (`Rust == Kotlin == Swift`).
- **Property-based tests (`proptest`):** Round-trip invariants, parser non-panicking, malformed-input rejection, arithmetic bounds.
- **Differential / Cross-oracle tests:** `k256` vs `secp256k1` signatures/public keys/recovery IDs.
- **Fuzzing (`cargo-fuzz` / `libFuzzer`):** Ideal for untrusted parsers (`keystore_v3`, `import_engine`, `address`, `envelope`). Requires nightly Rust or dedicated target; report honestly if not run locally.
- **8 GB M1 build tip:** Use `CARGO_BUILD_JOBS=2` to prevent OOM.
- **Commands:** `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test`, `cargo audit`, `cargo deny check`.
