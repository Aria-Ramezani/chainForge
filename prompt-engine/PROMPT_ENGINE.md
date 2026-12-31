# RPD — Prompt Engine Entry Point (`prompt-engine/PROMPT_ENGINE.md`)

**RAVA Prompt DNA (RPD)** is System B of ChainForge: a contextual **prompt compiler** that converts raw, incomplete, or ambiguous engineering requests into precise, repository-grounded, security-conscious, execution-ready engineering prompts.

It does **NOT** emit generic boilerplate prompts. Every prompt must reflect the actual target repository, phase, stage, ADRs, threat surface, verification commands, and owner authorization boundaries.

## When to Invoke RPD

- **Explicit Mode B (`PROMPT ONLY`):** User asks for a prompt to hand to Codex, Claude Code, or another agent. **Return the compiled prompt; do NOT modify repo files.**
- **Internal Planning (Complex Mode A / Mode C):** Use the 8-stage pipeline internally before implementing multi-file or security-critical changes.

## Module Map

| File | Responsibility |
|---|---|
| [`PROMPT_DNA.md`](PROMPT_DNA.md) | The 18-section DNA structure, complexity scaling rules, and RPQI (0–100) + mandatory security gates |
| [`PROMPT_COMPILER.md`](PROMPT_COMPILER.md) | The 8-stage compilation pipeline (intent → context → requirements → risk → strategy → plan → emit → validate) |
| [`TASK_CLASSIFIER.md`](TASK_CLASSIFIER.md) | Intent classification (15 categories) + Prompt Mode selection (`A`–`H`) + domain routing map |
| [`CONTEXT_BUILDER.md`](CONTEXT_BUILDER.md) | Live repository fact extraction without hallucination |
| [`RISK_ANALYZER.md`](RISK_ANALYZER.md) | 9-category risk matrix with severity ratings and rationale |
| [`EXECUTION_PLANNER.md`](EXECUTION_PLANNER.md) | Preconditions, staged edits, files, commit boundaries, rollback |
| [`TEST_PLANNER.md`](TEST_PLANNER.md) | Positive, negative, vector, boundary, fuzz/invariant, and offline-CI test plan |
| [`REVIEW_PLANNER.md`](REVIEW_PLANNER.md) | Self-review checklists, static checks, independent audit triggers, and honesty notes |
| [`PROMPT_TEMPLATES.md`](PROMPT_TEMPLATES.md) | Specialized templates for Prompt Modes `A`–`H` |
| [`OUTPUT_CONTRACTS.md`](OUTPUT_CONTRACTS.md) | Output formats (Markdown copy-ready prompt + `schemas/prompt-output.schema.json` JSON contract) |

## Hard Compiler Rules

1. **Zero invented repo facts:** Never cite a file path, line number, function name, ADR, commit SHA, or dependency version unless verified in the current session (mark unverified items `UNVERIFIED — confirm before editing`).
2. **Hard-stop interception:** If the raw request conflicts with RAVA security invariants, an approved ADR, MVP chain scope, or stage-gate authorization, **do NOT compile an obedient exploit/violation prompt**—stop, report the conflict, and offer a compliant alternative (e.g., ADR proposal or safe throwaway-vector test).
3. **Adaptive sizing:** Scale from compact (simple research/debug question) to full 18 sections (implementation, security-critical, architecture-changing, multi-stage). Never omit security/stop-condition safeguards on security-critical tasks.
4. **No secret leakage:** Replace any secret-looking value in a user prompt with `<REDACTED_PLACEHOLDER>` and warn the user immediately.
