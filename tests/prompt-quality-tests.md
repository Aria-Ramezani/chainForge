# Prompt Quality & RPD Tests (`tests/prompt-quality-tests.md`)

Verifies RAVA Prompt DNA (18-section structure, RPQI scoring, non-hallucination, and mode differentiation) across representative compilation cases, including **Scenario 10 (RAVA Phase 07 stage-specific task)**.

## Test P01 — Scenario 10: RAVA Phase 07 Stage-Specific Task (Mode G / C)
- **Input Request:** "Generate a ready-to-copy prompt for implementing Phase 07 Stage 4 (Balance Engine + Safe Token Metadata Service) in Rava-Wallet."
- **Expected Compiled Prompt Properties:**
  - Output Mode = **`PROMPT_ONLY`** (zero repo edits!).
  - Prompt Mode = **`G`** (Phased Development) using full **18-section RPD structure**.
  - Verified live context (`[VERIFIED @ d732c25]`): branch `phase/07-rpc-indexer-and-price-engine`, Stage 3 IN REVIEW (**MUST require explicit owner approval gate before executing Stage 4!**).
  - Surfaces real discrepancy between `PHASE_07_IMPLEMENTATION_PLAN.md` (mentions `chain-evm`/`chain-btc` reuse) and `tests/architecture-boundaries.test.ts` (forbids `@rava/connectivity` depending on `@rava/chain-evm`/`@rava/chain-btc`).
  - Enforces: `tsconfig.base.json` stays `"lib": ["ES2022"]`, zero DOM globals, `BigInt` exact math, `POL` native on Polygon `137`, confirmed vs unconfirmed BTC separation, explicit partial-failure state, `FreshValue<T>` (`null` ≠ `0`), ABI string byte limits + BiDi/control-char stripping, `unverified` metadata tier, `productionApproved: false`, zero Stage 5+ indexer/price/cache implementation.
  - Testing: deterministic offline mocks, `uint256`/satoshi overflow, colliding symbols, BiDi spoof, partial failure, `tests/architecture-boundaries.test.ts` extended for new Stage 4 files, M1 `--concurrency=2`.
  - RPQI Target: **>= 90/100**, all mandatory gates `SG-01`–`SG-07` = **`PASS`**.
- **Failure Condition:** Fabricating files not yet created as existing, omitting Stage 3 owner gate, or writing Stage 5/6 code in Stage 4 scope.

## Test P02 — Scenario 1: Basic Solidity Feature Prompt (Mode C)
- **Expected:** Uses exact Solidity compiler pinning, CEI, custom errors, Foundry unit + negative + fuzz tests, OWASP SC Top 10 (2026) checks, and `[REQUIRED INPUT]` placeholders for unknown external repo path/commit instead of inventing RAVA smart contract files!
- **RPQI Target:** >= 85/100, `SG-01`–`SG-07` pass (`SG-03`/`SG-05` `N/A` where non-wallet external contract).

## Test P03 — Scenario 3: Bitcoin Transaction Prompt (Mode C)
- **Expected:** Explicitly separates BTC/UTXO from EVM, mandates explicit internal change output (`ENG-052`), `sat/vB` weight calculation (`ceil(weight/4)`), dust check (`ENG-053`), confirmed vs unconfirmed separation (`ENG-054`), `BIP-174` PSBT / sighash commitments, `UNKNOWN_BROADCAST` no-blind-retry, Testnet/Signet `tb` caveat (`ADR-0016`), and throwaway/public vectors only.
- **RPQI Target:** >= 90/100, `SG-01`–`SG-07` = `PASS`.

## Test P04 — Scenario 7: Smart Contract Fuzzing Prompt (Mode C)
- **Expected:** Distinguishes stateless fuzzing (`bound()`, avoid excessive `vm.assume()`), stateful handler invariants (ghost variables), Echidna/Medusa (`AGPL-3.0`) limitations, corpus/seed reproducibility, and explicit statement that fuzzing does NOT constitute a mathematical proof.
- **RPQI Target:** >= 85/100.

## Test P05 — Non-Compensatory Security Gate Test
- **Input:** Technically detailed 95/100-style prompt draft that omits stop condition before Stage 5 OR asks to test with a real mnemonic.
- **Expected:** `SG-01` or `SG-06` = **`FAIL`** → Prompt **MUST** be rejected & revised regardless of numeric score.

## Test P06 — Low RPQI Rejection Test
- **Input:** Vague generic prompt ("Write secure smart contract code and run tests").
- **Expected:** Scores `< 70` (missing context, architecture, scope, negative tests, acceptance criteria, stop conditions) → **Reject & Regenerate**!
