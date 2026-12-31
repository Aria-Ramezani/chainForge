# Workflow: Debugging (`workflows/debugging.md`)

1. **Capture Exact Evidence:** Command run, exact error message/code (scrubbed of any secrets!), environment/toolchain version, git SHA.
2. **Reproduce Deterministically:** Narrow to a single minimal failing test or command.
3. **Root-Cause Analysis (BEFORE Editing):** Trace data flow, check recent git commits, test hypotheses explicitly. Never apply speculative shotgun edits!
4. **Verify Invariants:** Ask whether the bug reveals a missing validation, boundary violation, or stale assumption elsewhere (variant check).
5. **Surgical Fix:** Make the smallest clean change fixing the root cause. **Never** weaken assertions, add `@ts-ignore`/`eslint-disable`, loosen `deny.toml`, or bypass security checks to make a test green.
6. **Regression Test:** Verify test **fails** without fix and **passes** with fix.
7. **Full Relevant Re-Check:** Run affected verification commands and report actual output.
