# License Register (`references/LICENSE_REGISTER.md`)

## 1. ChainForge Master Skill License

- **Skill:** **ChainForge** (`chainforge`)
- **Repository:** https://github.com/Aria-Ramezani/chainForge
- **License:** **MIT License** (see [`../LICENSE`](../LICENSE))
- **Copyright:** `Copyright (c) 2026 Ariya Ghorban Ramezan`
- **Authorship:** 100% independently authored synthesis referencing official standards, RAVA's own first-party repository/ADRs, and verified public metadata. Zero proprietary or copyleft text pasted verbatim.

## 2. External License Compliance Matrix

| Category | Examples | License | Can Copy Into MIT Skill? | Obligation If Referenced / Used Externally |
|---|---|---|---|---|
| **First-party RAVA** | `Rava-Wallet`, `RAVA_Development_Kit`, local `rava-*` skills | `MIT` | Yes (consistent license) | Keep copyright/license notice |
| **Permissive OSS** | `foundry`, `cargo-audit`, `cargo-deny`, `proptest`, `cargo-fuzz`, `Consensys/mythril`, `@noble/*`, `@scure/base` | `MIT` / `Apache-2.0` / `BSD-3-Clause` / `CC0-1.0` | Code/concepts OK with notice if copied | Preserve copyright, LICENSE, and NOTICE files where redistributed |
| **Weak File-Level Copyleft** | `uniffi 0.33.0` (RAVA conditional `OQ-017`) | `MPL-2.0` | Do **not** copy unmodified MPL files under MIT | Keep MPL-2.0 notice in `Rava-Wallet/NOTICE`; modifications to MPL files stay MPL-2.0 |
| **Library Copyleft / Rules Restriction** | `semgrep` CE engine (`LGPL-2.1`) & `semgrep-rules` (`Semgrep Rules License v1.0`) | `LGPL-2.1` / Rules v1.0 | No verbatim copy | Use CLI externally; respect SaaS/redistribution restrictions on rules |
| **Strong / Share-Alike Copyleft** | `OpenZeppelin/openzeppelin-skills` (`AGPL-3.0`), `trailofbits/skills` (`CC-BY-SA-4.0`), `crytic/slither`, `crytic/echidna`, `crytic/medusa`, `a16z/halmos` (`AGPL-3.0`), `Certora/CertoraProver`, `ethereum/solidity` (`GPL-3.0`) | `AGPL-3.0` / `GPL-3.0` / `CC-BY-SA-4.0` | **NO** | Reference/cite concepts or invoke CLI tools externally only; never bundle/copy verbatim into MIT skill |
| **Commercial / Proprietary** | Certora hosted SaaS, Semgrep Pro/Cloud, commercial RPC/price APIs | Proprietary ToS | **NO** | Never redistribute; verify `OQ-007` legal/ToS/redistribution terms before use |
| **Open Spec Format** | `agentskills/agentskills` (`SKILL.md` frontmatter schema) | `Apache-2.0` (code) / `CC-BY-4.0` (docs) | Format compliance only | Independently authored skill text |

## 3. RAVA-Wallet Dependency Notice Summary (Verified `d732c25`)

Mirrors `Rava-Wallet/NOTICE` (do not edit `NOTICE` from this skill):
- TypeScript: `@noble/hashes@2.5.1` (`MIT`), `@scure/base@2.5.1` (`MIT`), `@noble/ed25519@3.3.0` (`MIT`, SLSA v1 attested).
- Rust (`native/rava-signer`): `k256 =0.14.0` / RustCrypto / `zeroize` / `getrandom` / `thiserror` / `proptest` / `bip32` / `serde*` (`Apache-2.0 OR MIT`), `subtle =2.6.1` (`BSD-3-Clause`), `bip39 =3.0.0` & dev-only `secp256k1 =0.33.1` (`CC0-1.0`), `bech32 =0.12.0` (`MIT`), `unicode-normalization =0.1.26` (`(MIT OR Apache-2.0) AND Unicode-3.0`), conditional `uniffi =0.33.0` (`MPL-2.0`, not yet linked).
