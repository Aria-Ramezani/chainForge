# Changelog

All notable changes to **ChainForge** (`chainforge`) are documented here. This project follows [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-31

### Added
- **Unified Master Entry Point (`SKILL.md`):** Single `agentskills.io`-compliant skill (`name: chainforge`, display name **ChainForge**) compatible with OpenAI Codex and Claude Code, with progressive selective routing and hard-stop governance.
- **System Core (`system/`):** 6 core files covering ChainForge principles, RAVA invariants, agent behavior, decision engine, engineering governance, security guardrails (incl. prompt-injection defense), and live context resolution anchored to `Rava-Wallet` `phase/07-rpc-indexer-and-price-engine` @ `d732c25` (Stage 3 in review).
- **Knowledge Domains (`domains/`):** 17 independently authored modules covering blockchain architecture, EVM, Solidity, smart contract security, auditing, cryptography, Rust blockchain, Bitcoin/UTXO, wallets, transactions, RPC infrastructure, indexing, token standards, ABI/bytecode, testing/fuzzing, formal verification, and advanced protocol engineering (incl. EIP-4337/7702 Final status, L2s, ZK).
- **Prompt DNA Compiler (`prompt-engine/`):** 11 modules implementing the 8-stage prompt compiler, 18-section DNA structure, Prompt Modes `A`–`H`, `RPQI` scoring rubric (0–100 + non-compensatory security gates `SG-01`–`SG-07`), templates, and output contracts.
- **Workflows (`workflows/`) & Checklists (`checklists/`):** 12 execution workflows and 8 review/gate checklists.
- **References (`references/`):** Verified official sources, tool catalog (incl. `trailofbits/manticore` archived `2026-06-24`, `a16z/halmos` `AGPL-3.0`, `Consensys/mythril` `MIT`, `Certora/CertoraProver` `GPL-3.0`), EIP/BIP/ERC/OWASP index (incl. OWASP SC Top 10 2025 & 2026), source provenance register, and license register.
- **Schemas (`schemas/`):** JSON Schema Draft 2020-12 definitions for engineering tasks, audit reports, and compiled prompt outputs.
- **Validation Suite (`tests/` & `scripts/`):** 15-scenario test specifications plus stdlib validator (`validate_skill.py`), safe non-destructive installer/parity checker (`install_skill.sh`), and SHA-pinned GitHub Actions CI (`.github/workflows/validate.yml`).

### Governance Notes
- Zero RAVA application files, approved ADRs, or Phase 07 commits modified.
- Zero existing skills in `~/.codex/skills/` or `~/.claude/skills/` overwritten.
- Zero AGPL/GPL/LGPL/CC-BY-SA text copied verbatim into this MIT-licensed skill.
