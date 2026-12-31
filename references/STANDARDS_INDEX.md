# Standards Index (`references/STANDARDS_INDEX.md`)

Always distinguish **Final**, **Draft / Review**, **Stagnant**, and **chain-specific quirks**. Verified `2026-12-31`.

## 1. Ethereum Standards (EIP / ERC)

| Standard | Title | Status | RAVA / Engineering Note |
|---|---|---|---|
| **EIP-2** | Homestead Hard-fork (low-S signatures) | Final | Enforce canonical `s <= n/2` (`ENG-007`). |
| **EIP-55** | Mixed-case checksum address encoding | Final | Mandatory validation on mixed-case EVM inputs (`ENG-048`). |
| **EIP-155** | Simple replay attack protection (`chainId`) | Final | Mandatory on all EVM signatures (`ENG-049`). |
| **EIP-191** | Signed data standard (prefix `0x19`) | Final | Domain-separated personal signing; warn on blind hex. |
| **EIP-712** | Typed structured data hashing & signing | Final | Always bind `chainId` + `verifyingContract`; clear-sign decoded structs. |
| **EIP-1153** | Transient storage opcodes (`TLOAD`/`TSTORE`) | Final (Cancun) | Verify target chain EVM support before using! |
| **EIP-1559** | Fee market change (type-2 tx) | Final | `ETH (1)` & `Polygon (137)` yes; **`BSC (56)` defaults to `legacy`!** |
| **EIP-1967** | Standard proxy storage slots | Final | Implementation / Beacon / Admin slot detection. |
| **EIP-2612** | Permit extension for ERC-20 | Final | Verify `nonce`, `deadline`, `DOMAIN_SEPARATOR`, front-run DoS. |
| **EIP-2930** | Optional access lists | Final | Type-1 tx gas tuning; no security bypass. |
| **EIP-4337** | Account Abstraction (alt mempool) | Final (`2026-06-02`) | Outside RAVA MVP; requires ADR. |
| **EIP-4844** | Shard blob transactions | Final (Dencun) | Relevant to L2 DA fee context (outside RAVA MVP). |
| **EIP-7702** | Set code for EOAs (Pectra) | Final | Outside RAVA MVP; high delegation-phishing risk (`chain_id = 0`). |
| **ERC-20** | Fungible token standard | Final | Non-standard bool/fee-on-transfer/rebasing quirks; identity excludes `symbol`/`decimals`. |
| **ERC-165** | Standard interface detection | Final | Verify external `supportsInterface` claims skeptically. |
| **ERC-721 / ERC-1155** | NFT / Multi-token | Final | `safeTransferFrom` callback reentrancy; untrusted URI media. |
| **ERC-4626** | Tokenized vaults | Final | First-depositor share inflation + rounding direction checks. |
| **ERC-7201** | Namespaced storage layout | Final | Preferred collision-safe pattern for upgradeable proxies. |

## 2. Bitcoin & Key-Derivation Standards (BIP / SLIP)

| Standard | Title | Status | RAVA Note |
|---|---|---|---|
| **BIP-32** | Hierarchical Deterministic Wallets | Final | `xpub`/`ypub`/`zpub`/`tpub`/`upub`/`vpub` BTC watch-only; `xprv` family deferred (`ADR-0015`). |
| **BIP-39** | Mnemonic code for deterministic keys | Final | Unicode NFKD normalization (`ENG-010`); no echo on invalid checksum (`ENG-033`). |
| **BIP-44** | Multi-account hierarchy | Final | EVM default `m/44'/60'/0'/0/i`; BTC legacy `m/44'/0'/0'/0/i`; gap limit `20` (`50` max). |
| **BIP-49** | Derivation for P2WPKH-nested-in-P2SH | Final | BTC `3...` addresses. |
| **BIP-62** | Dealing with malleability | Withdrawn/Replaced (low-S convention widely enforced) | Enforce low-S ECDSA normalization canonically. |
| **BIP-84** | Derivation for native SegWit (P2WPKH) | Final | **RAVA BTC mainnet default** (`bc1q...`). |
| **BIP-86** | Derivation for Taproot (P2TR) | Final | Key-path Schnorr (`bc1p...`). |
| **BIP-125** | Opt-in Replace-By-Fee (RBF) | Final | `sequence < 0xfffffffe`; explicit user review on replacement. |
| **BIP-143** | SegWit v0 transaction digest | Final | Commits input value in sighash. |
| **BIP-173 / BIP-350** | Bech32 / Bech32m encoding | Final | Strictly match SegWit v0 (Bech32) vs v1+ Taproot (Bech32m)! Testnet/Signet share `tb` prefix (`ADR-0016`). |
| **BIP-174 / BIP-370** | PSBT v0 / v2 | Final / Proposed | Verify all input UTXO values & scriptPubKeys before signing. |
| **BIP-340 / BIP-341** | Schnorr signatures / Taproot rules | Final | Commits all input amounts & scripts. |
| **SLIP-0044** | Registered coin types | Active Registry | `0'` BTC, `60'` EVM default (`ADR-0015`). Always verify before hardcoding! |

## 3. Cryptography & Security Standards

- **RFC 6979:** Deterministic ECDSA nonce generation (`ENG-008`).
- **RFC 8032:** Ed25519 signatures (RAVA Remote Config enforces non-malleable `{ zip215: false }`, `ADR-0017`).
- **RFC 5869:** HKDF (`HKDF-SHA256` after SE P-256 ECDH, `ADR-0005`).
- **NIST SP 800-38D:** AES-GCM (96-bit fresh CSPRNG nonce + AAD, `ADR-0014`).
- **OWASP Smart Contract Top 10:** `2025` baseline & **`2026` revision** (`SC01`–`SC10`).
- **OWASP ASVS `5.0.0`** (released `2025-05-30`, supersedes `4.0.3`).
- **OWASP MASVS `v2.1` / MASTG** (mobile wallet security verification).
