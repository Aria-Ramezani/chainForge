# Workflow: Refactoring (`workflows/refactoring.md`)

1. **Confirm Behavior Lock:** Ensure existing tests cover the module before changing structure; add characterization tests first if gaps exist.
2. **Preserve External Contracts & Boundaries:** No silent changes to public exports, serialization formats (`VaultEnvelopeV1`, `ReviewSnapshot`, remote-config framing), package DAG, or `ES2022` config.
3. **Small Reversible Steps:** Separate pure refactor commits from behavior changes or bug fixes.
4. **Zero Drive-By Additions:** Do not introduce new dependencies, rename public APIs unnecessarily, or touch unrelated modules.
5. **Verify Parity:** Confirm exact test suites, boundary checks, typechecks, and byte-exact vector parity remain green.
