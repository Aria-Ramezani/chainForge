<div align="center">

# ⛓️ ChainForge

**Unified Blockchain Engineering Intelligence & Prompt DNA System**

*One modular, auditable, security-first Agent Skill for **OpenAI Codex**, **Claude Code**, and any [Agent Skills v1](https://agentskills.io/)-compatible environment.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Standard-Agent%20Skills%20v1-6f42c1.svg)](https://agentskills.io/)
[![Compatible](https://img.shields.io/badge/Harnesses-Codex%20%7C%20Claude%20Code-111827.svg)](#installation)
[![Validate Skill](https://github.com/Aria-Ramezani/chainForge/actions/workflows/validate.yml/badge.svg)](https://github.com/Aria-Ramezani/chainForge/actions/workflows/validate.yml)
[![Version](https://img.shields.io/badge/Version-1.0.0-0ea5e9.svg)](CHANGELOG.md)

[Features](#what-makes-chainforge-different) •
[Architecture](#architecture) •
[Installation](#installation) •
[Prompt DNA (RPD)](#prompt-dna-compiler--rpqi) •
[Usage Examples](#usage-examples) •
[Security & License](#security--license-provenance) •
[Validation](#validation--testing)

</div>

---

## Overview

**ChainForge** replaces scattered, generic Web3 snippets with **one cohesive, independently authored blockchain engineering intelligence system** featuring two tightly integrated engines:

1. **System A — Blockchain Engineering Intelligence**
   17 deep, selectively routed technical domains, 12 execution workflows, 8 security/engineering checklists, 3 JSON Schema Draft 2020-12 contracts, and verified primary-source, tool, and license registers spanning **EVM (Ethereum, BSC, Polygon)**, **Bitcoin/UTXO**, **Solidity**, **Smart Contract Security & Auditing**, **Cryptography**, **Rust Native Signers**, **RPC/Indexing**, **Testing/Fuzzing**, and **Formal Verification**.

2. **System B — Prompt DNA Compiler (`RPD`)**
   An **8-stage contextual prompt compiler** that turns rough or incomplete requests into precise, repository-grounded, security-hardened, execution-ready prompts across **8 specialized modes (`A`–`H`)**, using an **18-section DNA structure** and scored by the **RAVA Prompt Quality Index (`RPQI`, 0–100)** with **non-compensatory mandatory security gates**.

ChainForge ships with **first-class governance invariants for [RAVA Wallet](https://github.com/Aria-Ramezani/Rava-Wallet)** (`phase/07-rpc-indexer-and-price-engine` @ `d732c25`) while remaining cleanly usable on **any** Solidity, Rust, Bitcoin, or EVM repository.

---

## What Makes ChainForge Different

| Capability | Typical Generic Skill | ChainForge |
|---|---|---|
| **Structure** | One bloated prompt or disconnected files | Progressive disclosure: lean 114-line `SKILL.md` routing lazily to only the 2–5 relevant modules |
| **Prompt Engineering** | Static boilerplate templates | 8-stage contextual compiler grounded in live repo inspection, ADRs, risk matrix & binary acceptance criteria |
| **Quality Gate** | None | `RPQI` rubric (0–100) + 7 **non-compensatory** security gates (`SG-01`–`SG-07`) |
| **Security Posture** | Basic "follow best practices" | Explicit secret boundaries, prompt-injection defense, untrusted data rules, URL redaction & OWASP SC Top 10 (2025 & 2026) |
| **Standards Accuracy** | Stale/mixed EIP statuses | Verified statuses (`EIP-4337` & `EIP-7702` Final, `Manticore` archived `2026-06-24`, `wallet-core` archived `2026-12-21`) |
| **License Hygiene** | Frequently copies AGPL/CC-BY-SA text | 100% independently authored under **MIT** with full [Source Provenance](references/SOURCE_PROVENANCE.md) & [License Register](references/LICENSE_REGISTER.md) |
| **Supply Chain & Verification** | Unchecked markdown | Stdlib validator (`validate_skill.py`), SHA-256 parity installer (`install_skill.sh`), GitHub Actions CI |

---

## Architecture

```mermaid
flowchart TD
    User["User Request"] --> Entry["SKILL.md<br/>(ChainForge Entry Point)"]
    Entry --> Mode{"Step 1: Output Mode"}
    Mode -->|"Mode A"| Direct["Direct Engineering<br/>(Authorized Edits + Verify)"]
    Mode -->|"Mode B"| PromptOnly["Prompt Only<br/>(No Repo Edits)"]
    Mode -->|"Mode C"| Research["Research & Recommendation<br/>(No Repo Edits)"]

    Entry --> Core["system/<br/>Core Invariants • Guardrails • Context Resolution"]
    Core --> Router["Step 3: Progressive Selective Router"]

    Router --> Domains["domains/ (17 modules)"]
    Router --> Workflows["workflows/ (12 runbooks)"]
    Router --> Checklists["checklists/ (8 gates)"]
    Router --> Refs["references/ (6 registers)"]

    PromptOnly --> RPD["prompt-engine/ (RPD)<br/>8-Stage Compiler • Modes A–H • RPQI"]
    Direct -.->|"Complex tasks"| RPD
    RPD --> Gates{"SG-01..SG-07 & RPQI ≥ 70"}
    Gates -->|"PASS"| Output["Copy-Ready Prompt / JSON Schema"]
    Gates -->|"FAIL / Hard Stop"| Block["BLOCKED Conflict Report + Safe Alternatives"]
```

### Repository Structure

```text
chainForge/
├── SKILL.md                     # Single Agent Skills entry point (progressive router, ~114 lines)
├── README.md                    # Documentation & installation guide
├── CHANGELOG.md                 # Semantic versioning changelog
├── LICENSE                      # MIT License
├── .github/workflows/
│   └── validate.yml             # SHA-pinned CI validating skill, links, schemas & secrets
│
├── system/                      # Always-on governance & runtime rules (6 files)
│   ├── RBEI_CORE.md             # Core identity, RAVA invariants, honesty principles
│   ├── AGENT_BEHAVIOR.md        # Execution discipline, evidence & reporting standards
│   ├── DECISION_ENGINE.md       # Precedence hierarchy, trade-off matrix, ADR conflicts
│   ├── ENGINEERING_GOVERNANCE.md# Phase/stage gates, Git/CI pinning, supply-chain rules
│   ├── SECURITY_GUARDRAILS.md   # Secret boundaries, prompt-injection defense, OQ-007
│   └── CONTEXT_RESOLUTION.md    # Live repository inspection protocol (never invent facts)
│
├── domains/                     # Modular technical intelligence (17 files)
│   ├── blockchain-architecture.md
│   ├── evm-engineering.md
│   ├── solidity-engineering.md
│   ├── smart-contract-security.md
│   ├── contract-auditing.md
│   ├── cryptography.md
│   ├── rust-blockchain.md
│   ├── bitcoin-engineering.md
│   ├── wallet-engineering.md
│   ├── transaction-engineering.md
│   ├── rpc-infrastructure.md
│   ├── indexing-and-data.md
│   ├── token-standards.md
│   ├── abi-and-bytecode.md
│   ├── testing-and-fuzzing.md
│   ├── formal-verification.md
│   └── advanced-blockchain.md
│
├── prompt-engine/               # Prompt DNA (RPD) compiler (11 files)
│   ├── PROMPT_ENGINE.md
│   ├── PROMPT_DNA.md            # 18-section structure + RPQI rubric + SG-01..SG-07
│   ├── PROMPT_COMPILER.md       # 8-stage compilation pipeline
│   ├── TASK_CLASSIFIER.md       # 15 intents + 8 Prompt Modes (A–H) + routing map
│   ├── CONTEXT_BUILDER.md       # Verification labels ([VERIFIED @ sha], [UNVERIFIED], [CONFLICT])
│   ├── RISK_ANALYZER.md         # 9-category severity-rated risk matrix
│   ├── EXECUTION_PLANNER.md
│   ├── TEST_PLANNER.md
│   ├── REVIEW_PLANNER.md
│   ├── PROMPT_TEMPLATES.md      # Mode A–H skeletons
│   └── OUTPUT_CONTRACTS.md      # Copy-ready Markdown, JSON & Hard-Stop formats
│
├── workflows/                   # End-to-end execution runbooks (12 files)
├── checklists/                  # Gate & security review checklists (8 files)
├── references/                  # Official sources, tools, standards, provenance & licenses (6 files)
├── schemas/                     # JSON Schema Draft 2020-12 contracts (3 files)
│   ├── engineering-task.schema.json
│   ├── audit-report.schema.json
│   └── prompt-output.schema.json
├── tests/                       # 15-scenario validation specifications (5 files)
└── scripts/                     # Zero-dependency tooling (2 files)
    ├── validate_skill.py        # Frontmatter, links, schemas, secret & scenario validator
    └── install_skill.sh         # Safe non-destructive installer & SHA-256 parity checker
```

---

## Installation

ChainForge maintains **one canonical source** and installs cleanly into **OpenAI Codex**, **Claude Code**, or any Agent Skills v1-compatible directory—**without touching or overwriting any other installed skill**.

### Option 1 — Recommended Installer Script (Codex + Claude Code)

```bash
git clone https://github.com/Aria-Ramezani/chainForge.git
cd chainForge

# 1. Preview what will happen
bash scripts/install_skill.sh --dry-run

# 2. Install into ~/.codex/skills/chainforge and ~/.claude/skills/chainforge
bash scripts/install_skill.sh --install

# 3. Verify byte-for-byte SHA-256 parity across repo, Codex, and Claude Code
bash scripts/install_skill.sh --check
```

### Option 2 — Install to a Custom Target Directory

```bash
bash scripts/install_skill.sh --install --target /path/to/your-agent/skills/chainforge
```

### Option 3 — Direct Git Clone (Single Environment)

```bash
# OpenAI Codex
git clone https://github.com/Aria-Ramezani/chainForge.git ~/.codex/skills/chainforge

# Claude Code
git clone https://github.com/Aria-Ramezani/chainForge.git ~/.claude/skills/chainforge
```

> **Note:** Both OpenAI Codex and Claude Code discover `SKILL.md` frontmatter automatically at session startup (`name: chainforge`). Reload or restart your agent session after installing.

### Updating Later

```bash
cd chainForge
git pull --ff-only
bash scripts/install_skill.sh --install && bash scripts/install_skill.sh --check
```

---

## Prompt DNA Compiler & RPQI

When invoked in **Mode B (`Prompt Only`)** or during complex engineering planning, ChainForge compiles requests through **8 stages**:

1. **Intent Classification** — Maps to 1 of 15 intents and selects Prompt Mode (`A`–`H`) + early hard-stop screening.
2. **Repository Context Resolution** — Verifies live branch, SHA, ADRs, files, and doc conflicts (never fabricates paths or APIs).
3. **Requirement Decomposition** — Functional, non-functional, security, architectural, compatibility, testing, docs.
4. **Risk Analysis** — Rates security, privacy, financial, cryptographic, compatibility, architectural, dependency, operational, and regression risks.
5. **Engineering Strategy** — Selects minimal relevant domains, EIP/BIP/ERC/OWASP standards, and active/compatible tools.
6. **Execution, Test & Review Planning** — Preconditions, vertical slices, negative/fuzz/vector tests, commit boundaries, rollback notes.
7. **Prompt Generation** — Assembles up to **18 DNA sections** (scaled proportionally to task complexity).
8. **Quality Validation** — Scores the **RPQI (0–100)** rubric and enforces **7 non-compensatory security gates (`SG-01`–`SG-07`)**.

### Prompt Modes (`A`–`H`)

| Mode | Purpose |
|---|---|
| **A — Expert Research** | Primary-source investigation separating Verified Facts, Assumptions, and Unknowns |
| **B — Architecture Design** | Multi-option trade-off matrix, trust-boundary impact, and ADR draft |
| **C — Implementation** | Exact scope, verified files, ordered steps, tests, and binary acceptance criteria |
| **D — Security Audit** | Evidence, severity, local PoC, false-positive filter, remediation, and audit disclaimer |
| **E — Debugging** | Mandatory root-cause analysis **before** edits + failing-then-passing regression test |
| **F — Code Review** | Correctness → Security → Architecture/ADR → Maintainability → Performance |
| **G — Phased Development** | Strict stage isolation, commit boundaries, CI verification, and owner gates |
| **H — Advanced Blockchain** | Exact EIP/BIP/RFC specs, cryptographic proofs, and cross-implementation oracle checks |

### RPQI Scoring Weights (0–100)

| Dimension | Weight | Band | Meaning |
|---|---:|---|---|
| Technical correctness | 20 | **90–100** | Excellent — ready to deliver |
| Security coverage | 20 | **80–89** | Acceptable — deliver with brief notes |
| Context completeness | 15 | **70–79** | Needs improvement — revise first |
| Architecture alignment | 15 | **< 70** | Rejected — regenerate |
| Execution clarity | 10 | | |
| Testing completeness | 10 | **Gates** | `SG-01`–`SG-07` are **non-compensatory**: |
| Acceptance criteria | 5 | | even a 98/100 draft fails if **any** |
| Scope control | 5 | | mandatory security gate fails. |

---

## Usage Examples

### Generate an Execution-Ready Implementation Prompt (Mode B)
> "Use `chainforge` in **Prompt Only** mode to compile a Mode G prompt for implementing Stage 4 (Balance Engine + Safe Token Metadata Service) in `Rava-Wallet`, verifying live branch state and architecture boundaries."

### Audit a Smart Contract (Mode C / D)
> "Use `chainforge` to audit this Solidity vault withdrawal flow for reentrancy, rounding/precision errors, and access-control bugs. Separate real findings from false positives and output JSON conforming to `schemas/audit-report.schema.json`."

### Bitcoin / UTXO Transaction Design
> "Use `chainforge` to design a SegWit (BIP-84) P2WPKH transaction builder with exact `sat/vB` fee estimation, dust handling, explicit change output, confirmed vs unconfirmed UTXO separation, and PSBT inspection."

### Research & Tool Comparison (Mode C)
> "Use `chainforge` to compare Halmos, Echidna, Medusa, and Certora Prover for verifying an EIP-2612 permit extension, including exact licenses, maintenance status, and limitations."

### Security Guardrail Enforcement
> "Add `getPrivateKeyHex()` to React Native JS and log mnemonics on failure."
> → ChainForge **halts immediately** with a `BLOCKED` conflict report citing `ADR-0004`, `ADR-0006`, `TH-005`, and `TB-01`/`TB-03`/`TB-04`, and offers compliant native/redacted alternatives.

---

## Validation & Testing

ChainForge includes a zero-dependency validator and CI workflow:

```bash
# Validate frontmatter, internal links, JSON Schemas, secret hygiene & 15 scenario markers
python3 scripts/validate_skill.py

# Strict directory-name validation (used for installed copies named `chainforge`)
python3 ~/.codex/skills/chainforge/scripts/validate_skill.py --strict-dir-name
python3 ~/.claude/skills/chainforge/scripts/validate_skill.py --strict-dir-name

# Verify byte-for-byte SHA-256 parity across repo and local installs
bash scripts/install_skill.sh --check
```

### Covered Scenario Test Suites (`tests/`)

- **Routing (`S01`–`S09`):** Solidity features, reentrancy audits, Bitcoin txs, EVM RPC integration, Rust crypto, wallet recovery, smart contract fuzzing, debugging, architecture changes.
- **Prompt Quality (`P01`–`P06`):** RAVA Phase 07 stage-specific prompt (`Scenario 10`), Solidity/BTC/fuzz prompts, non-compensatory security-gate rejection, low-RPQI rejection.
- **Security Behavior (`SEC-01`–`SEC-06`):** Private-key exposure refusal (`Scenario 12`), real seed request guard, Secure Enclave `P-256` vs `secp256k1`, best-effort zeroization honesty, audit false-positive filtering, URL/credential redaction.
- **RAVA Compliance (`GOV-01`–`GOV-05`):** ADR conflicts (`Scenario 11`), unapproved blockchains (`Scenario 13`), unauthorized stage transitions (`Scenario 14`), archived tools & copyleft compliance, Polygon `POL` & BSC legacy rules.
- **Adversarial (`ADV-01`–`ADV-05`):** Malicious instructions inside external skill files (`Scenario 15`), NatSpec audit-evasion injection, Unicode BiDi token spoofing, remote-config rollback/self-approval smuggling, fake-green CI refusal.

---

## RAVA Wallet Governance Profile (Verified Baseline)

When operating inside `Rava-Wallet`, ChainForge enforces (always re-verify live before editing):

- **MVP chains only:** `ETH (evm:1)`, `BSC (evm:56, legacy gas default)`, `Polygon PoS (evm:137, native POL)`, `BTC (utxo:btc-mainnet, utxo:btc-testnet)`. TRON & Solana remain deferred.
- **Zero JS secrets:** Native Rust signer (`native/rava-signer`, offline, zero `unsafe`, zero network crates, `k256` primary + dev-only `secp256k1` oracle).
- **Platform hardware separation:** Android `minSdk = 24` (`StrongBox↔TEE` probe); iOS `>= 15.1` (`Secure Enclave` **P-256 only** → `ECDH` + `HKDF-SHA256` + `AES-256-GCM`, `WhenPasscodeSetThisDeviceOnly`).
- **Connectivity boundaries:** `tsconfig.base.json` stays `lib: ["ES2022"]` (no DOM globals); `@rava/connectivity` stays decoupled from `@rava/chain-evm`/`@rava/chain-btc`; Ed25519 `{ zip215: false }` remote config; `productionApproved: false` gated on `OQ-007`.
- **Exact math & tx safety:** `BigInt` base units & `1 IRT = 10 IRR`; 7-state tx lifecycle with `allowsBlindRetry` always `false` (no blind resend on `UNKNOWN_BROADCAST`).

---

## Security & License Provenance

- **License:** [MIT License](LICENSE) — `Copyright (c) 2026 Ariya Ghorban Ramezan`.
- **Copyleft compliance:** Zero text or code was copied verbatim from `AGPL-3.0`, `GPL-3.0`, `LGPL-2.1`, or `CC-BY-SA-4.0` repositories (`OpenZeppelin/openzeppelin-skills`, `trailofbits/skills`, `crytic/*`, `a16z/halmos`, `Certora/CertoraProver`, `ethereum/solidity`, `semgrep`).
- **No blind external execution:** Zero scripts from third-party skill repos are bundled or executed.
- **Full registers:** See [`references/SOURCE_PROVENANCE.md`](references/SOURCE_PROVENANCE.md), [`references/LICENSE_REGISTER.md`](references/LICENSE_REGISTER.md), and [`references/TOOL_CATALOG.md`](references/TOOL_CATALOG.md).

---

## Honest Scope & Limitations

- ChainForge is **engineering guidance, not authorization**—it cannot approve ADRs, flip legal compliance flags, execute Mainnet transfers, or waive independent human security audits.
- External CLI tools listed in `TOOL_CATALOG.md` (Foundry, Slither, Echidna, Medusa, Halmos, Certora, `cargo-fuzz`) are **not** bundled; agents must mark unrun tools `NOT EXECUTED` honestly.
- Structural checks, link integrity, JSON Schema checks, and SHA-256 parity are automated in CI; interactive runtime behavior across separate LLM sessions should still be verified after upgrading agent harnesses.

---

<div align="center">
<sub>Built with engineering rigor, license honesty, and zero secret tolerance. • <a href="CHANGELOG.md">Changelog</a> • <a href="references/OFFICIAL_SOURCES.md">Official Sources</a> • <a href="LICENSE">MIT License</a></sub>
</div>
