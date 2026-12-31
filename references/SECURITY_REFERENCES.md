# Security References (`references/SECURITY_REFERENCES.md`)

## 1. OWASP Smart Contract Top 10: 2026 vs 2025 Quick Diff

- **2026 (`SC01`–`SC10`):**
  1. `SC01:2026` Access Control Vulnerabilities
  2. `SC02:2026` Business Logic Vulnerabilities
  3. `SC03:2026` Price Oracle Manipulation
  4. `SC04:2026` Flash Loan–Facilitated Attacks
  5. `SC05:2026` Lack of Input Validation
  6. `SC06:2026` Unchecked External Calls
  7. `SC07:2026` Arithmetic Errors (Rounding & Precision)
  8. `SC08:2026` Reentrancy Attacks
  9. `SC09:2026` Integer Overflow and Underflow
  10. `SC10:2026` Proxy & Upgradeability Vulnerabilities *(promoted into Top 10!)*
- **2025 (`SC01`–`SC10`)** also explicitly listed `Insecure Randomness` (`SC09:2025`) and `Denial of Service` (`SC10:2025`)—ChainForge continues checking **both** alongside signatures/MEV/cross-chain bugs.

## 2. RAVA Internal Security Baseline (Single Source of Truth)

- `docs/phase-02/TRUST_BOUNDARIES.md` (`TB-01`–`TB-07`, `NativeVaultPort`, hardware rules)
- `docs/phase-02/THREAT_MODEL.md` (`TH-001`–`TH-024`, incl. **`TH-005` Critical** open)
- `docs/reference/MASTER_100_ENGINEERING_ISSUES.md` (`ENG-001`–`ENG-100`)
- `docs/phase-04/SECURITY_REVIEW.md`, `docs/phase-05/IMPORT_SECURITY_REVIEW.md`, `docs/phase-06/CHAIN_SECURITY_REVIEW.md`
- `docs/phase-07/STAGE_2_REPORT.md` (`RC-01`–`RC-10` remediations) & `STAGE_3_REPORT.md`
- `docs/compliance/` (`OQ-007` legal/sanctions/provider ToS research)
- `RAVA_Development_Kit/POLICY/{SECURITY_INVARIANTS,DEPENDENCY_POLICY,DATA_CLASSIFICATION}.md`

## 3. External Security Knowledge Bases (Reference Only — Independently Authored)

- Trail of Bits — Building Secure Contracts & Slither/Echidna guides
- ConsenSys Diligence — Smart Contract Security Best Practices
- Sigma Prime — Solidity security research
- Immunefi — Vulnerability taxonomy & post-mortem analyses
- OWASP MASVS v2.1 & ASVS 5.0.0
- OpenZeppelin Defender / Contracts security documentation
