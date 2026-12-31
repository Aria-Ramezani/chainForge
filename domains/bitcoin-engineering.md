# Bitcoin Engineering (`domains/bitcoin-engineering.md`)

> Bitcoin/UTXO is a **strictly separate protocol domain** from EVM (`ADR-0007`, `ADR-0016`). Never merge UTXO and account models.

## 1. UTXO & Transaction Anatomy

- **Inputs (outpoints):** `(txid, vout, sequence, scriptSig / witness)`. `sequence < 0xfffffffe` signals **opt-in RBF (`BIP-125`)**; also encodes relative timelocks (`BIP-68`).
- **Outputs:** `(value_sats, scriptPubKey)`. Sum of inputs minus sum of outputs = **miner fee**.
- **CRITICAL — Explicit Change Output (`ENG-052`):** If you omit a change output back to the wallet's internal change chain (`.../1/i`), the **entire remainder is burned as miner fee**! Always verify change address derivation and enforce fee-sanity bounds.
- **Exact Satoshi Math (`ENG-044`):** `1 BTC = 100_000_000 satoshis`. Enforce non-negative safe integers `<= 2_100_000_000_000_000` (21M BTC) serialized as canonical base-10 strings. Zero floats.
- **Weight & Virtual Size (`vB`):** `weight = base_size * 3 + total_size`; `vsize = ceil(weight / 4)`. Fee rate is **`sat/vB`** (NOT `sat/byte` for SegWit/Taproot!).
- **Dust Limits (`ENG-053`):** Outputs below relay dust threshold (script-type-dependent, e.g., ~294 sats P2WSH / ~294–546 sats P2PKH / ~330 sats P2TR at 3 sat/vB) get rejected by standard relay nodes. Handle explicitly—never silently burn unexpected dust without warning.
- **Unconfirmed UTXOs (`ENG-054`):** Track confirmed vs unconfirmed balances **separately**—never silently sum them into one "spendable" number. Flag ancestor/CPFP/RBF risks when spending unconfirmed outputs.
- **Duplicate outpoint check:** Reject duplicate `(txid, vout)` entries from untrusted providers.

## 2. Script Types, BIPs & Address Formats

| Standard | Derivation Path (Mainnet) | Address Format | Script Type | Notes |
|---|---|---|---|---|
| **BIP-44** (Legacy) | `m/44'/0'/0'/0/i` | `1...` (Base58Check, `0x00`) | P2PKH | Higher fees; watch-only `xpub`. |
| **BIP-49** (Nested SegWit) | `m/49'/0'/0'/0/i` | `3...` (Base58Check, `0x05`) | P2SH-P2WPKH | Legacy compatibility; watch-only `ypub`. |
| **BIP-84** (Native SegWit) | `m/84'/0'/0'/0/i` | `bc1q...` (Bech32, `BIP-173`) | P2WPKH | **RAVA mainnet default** (`ADR-0015`); watch-only `zpub`. |
| **BIP-86** (Taproot) | `m/86'/0'/0'/0/i` | `bc1p...` (Bech32m, `BIP-350`) | P2TR | Key-path Schnorr (`BIP-340`/`341`); verify checksum rules (Bech32 vs Bech32m!). |

- **BIP-32 / BIP-39:** Apply Unicode **NFKD** normalization for mnemonics/passphrases (`ENG-010`). Reject invalid checksums without echoing secret input (`ENG-033`).
- **Extended public keys:** Watch-only `xpub`/`ypub`/`zpub` (mainnet) and `tpub`/`upub`/`vpub` (testnet) supported for Bitcoin only (`ADR-0015`). Private `xprv`/`yprv`/`zprv`/`tprv`/`uprv`/`vprv` explicitly deferred.
- **Testnet / Signet Caveat (`ADR-0016`):** Bitcoin Testnet3 and Signet share the `tb` Bech32 prefix on address encoding alone. Resolve the actual network on the **RPC/network plane** using consensus genesis block hashes:
  - Mainnet (`btc-mainnet`): `000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f`
  - Testnet3 (`btc-testnet`): `000000000933ea01ad0ee984209779baaec3ced90fa3f408719526f8d77f4943`
- **Network byte validation (`ENG-036`):** Strictly reject Mainnet WIF/address on Testnet and vice versa.

## 3. PSBT (`BIP-174` / `BIP-370`) & Signing Safety

- Use **PSBT** for multi-step/watch-only/hardware-wallet construction and inspection—never sign blind raw hashes without verifying **every** input's previous output (`witness_utxo` for SegWit, **full `non_witness_utxo` validation caveat** for legacy P2PKH fee-inflation attacks!).
- **SegWit/Taproot sighash rules:** `BIP-143` (SegWit v0) and `BIP-341` (Taproot key-path requires **all** input amounts and scriptPubKeys committed!).
- **Verify fee explicitly:** `fee = sum(all_input_values) - sum(all_output_values)`. Reject negative or abnormally high fees (`ENG-063`).
- **Taproot tweak safety:** Verify even-Y parity handling and key-path-only tweak per `BIP-86` (never omit Merkle root commitment rule if script-path is introduced later).

## 4. Read-Only Client & Mempool Semantics

- Esplora-style REST read paths (`BtcReadClient` in Phase 07 Stage 3): `/block-height/0`, `/blocks/tip/*`, `/block/:hash`, `/address/:addr/utxo`, `/tx/:txid`, `/address/:addr/txs`. **GET-only**, strict path-segment regex validation (prevent path injection!), no query/fragment in base URL, `redirectPolicy: 'error'`.
- **No hardcoded vendor URLs:** `mempool.space` free API / Blockstream Esplora / Blockchair etc. remain `productionApproved: false` until `OQ-007` legal/ToS/AGPLv3 review concludes.
- **Confirmation computation:** Return `null` when tx `status` is unknown or `blockHeight > tipHeight` (do not emit negative or fabricated confirmation counts).
