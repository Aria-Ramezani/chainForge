# Risk Analyzer (`prompt-engine/RISK_ANALYZER.md`)

Evaluate every non-trivial task across all **9 mandatory risk categories** during Stage 4 of prompt compilation. Rate each relevant risk (`Critical`, `High`, `Medium`, `Low`, or `N/A`) and state a concrete rationale + mitigation.

| # | Category | Key Prompts to Evaluate | RAVA-Specific Signals |
|---|---|---|---|
| 1 | **Security** | Can untrusted input, auth bypass, reentrancy, injection, or lock bypass cause compromise? | `TH-005` secret UI, `TB-01`–`TB-07`, bridge validation, `redirectPolicy`, ABI/BiDi spoofing, prompt injection |
| 2 | **Privacy** | Does this leak addresses, balances, tx contents, IP correlation, API keys, or secrets? | `NoOpTelemetrySink` (`ADR-0010`), URL redaction (`ENG-080`, `TH-022`), IP+address disclosure (`TH-023`) |
| 3 | **Financial** | Can precision loss, unit confusion, fee error, missing change, or duplicate spend lose funds? | Float vs `BigInt`, `1 IRT = 10 IRR`, BTC missing change (`ENG-052`), `UNKNOWN_BROADCAST` blind retry (`ENG-058`) |
| 4 | **Cryptographic** | Does this affect RNG, curves, KDFs, AEAD nonces, signatures, domain separation, or zeroization? | `k256` vs oracle (`ADR-0013`), SE P-256 vs `secp256k1` (`ENG-013`), `VaultEnvelopeV1` AAD (`ADR-0014`), Ed25519 `{ zip215: false }`, `scrypt` bounds (`ADR-0015`) |
| 5 | **Compatibility** | Could this break Android `minSdk 24`, iOS `>= 15.1`, Hermes/`ES2022`, BSC legacy, or existing APIs? | `tsconfig.base.json` `lib: ["ES2022"]`, `PUSH0`/`TSTORE` on non-Cancun chains, Testnet/Signet `tb` prefix |
| 6 | **Architectural** | Does this violate package DAG, add hidden coupling, merge EVM/BTC, or breach offline Rust? | `@rava/connectivity` ⊥ `@rava/chain-evm`/`btc`, `native/rava-signer` zero network, `POL` ≠ `MATIC` |
| 7 | **Dependency / Supply-Chain** | New npm/Cargo dep, transitive bloat, archived upstream, copyleft license, script hooks? | `ignore-scripts=true`, `save-exact=true`, `deny.toml`, `wallet-core`/`manticore` archived, `MPL-2.0` `NOTICE` |
| 8 | **Operational / Legal** | Sanctions, vendor ToS, rate-limit storms, outage fallback, stale data, cache poisoning? | `OQ-007`, `productionApproved: false`, `429`/circuit breaker, `FreshValue<T>`, zero circumvention |
| 9 | **Regression** | Could this break existing passing suites, cross-platform vectors, or phase deliverables? | `shared-chain-vectors.json`, `VaultEnvelopeV1` parity, Phase 03–07 tests |

## Escalation Rule

- Any **`Critical`** or **`High`** risk MUST appear in Sections 9 (`SECURITY INVARIANTS`), 13 (`FAILURE AND NEGATIVE CASES`), 16 (`ACCEPTANCE CRITERIA`), and 18 (`STOP CONDITIONS`) of the compiled prompt.
- Any unresolved **`Critical`** architectural/legal conflict (e.g., secret egress, ADR break, `OQ-007` bypass) stops compilation of an execution prompt and forces an explicit conflict/refusal output.
