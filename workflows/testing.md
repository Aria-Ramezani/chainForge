# Workflow: Testing (`workflows/testing.md`)

1. **Map Tests to Risk & Requirements:** Trace each test to an `ENG-*`, `TH-*`, `ADR-*`, or invariant requirement.
2. **Select Appropriate Layers:** Follow [`../prompt-engine/TEST_PLANNER.md`](../prompt-engine/TEST_PLANNER.md) (unit, negative, official vector, parity, cross-oracle, property/fuzz, invariant, boundary, regression).
3. **Guarantee Determinism & Offline CI:** Inject clocks, RNG seeds, and `HttpTransportPort` mocks. Never rely on live external networks or wall-clock races in default CI.
4. **Throwaway Fixtures Only:** Use official public test vectors or clearly synthetic placeholders—zero real secrets or API keys.
5. **Respect Host Bounds:** Use `--concurrency=2` / bounded workers / `CARGO_BUILD_JOBS=2` on 8 GB M1.
6. **Run & Report Honestly:** Execute tests, record exact command + pass/fail counts + skipped/not-executed items with reason. If a test fails, fix the cause—never fabricate green results.
