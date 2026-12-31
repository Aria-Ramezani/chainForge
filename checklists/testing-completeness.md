# Checklist: Testing Completeness (`checklists/testing-completeness.md`)

- [ ] Tests mapped to requirements/threats (`ENG-*`, `TH-*`, `ADR-*`).
- [ ] Unit tests cover happy paths AND boundary values (`0`, `1`, `max`, `max+1`, empty, max-length).
- [ ] Negative/hostile tests verify explicit rejection without crashing or leaking secrets.
- [ ] Official test vectors / cross-platform parity vectors verified byte-for-byte where applicable.
- [ ] Architecture boundary tests pass (`tests/architecture-boundaries.test.ts` updated if new files added in `@rava/connectivity` or `native/rava-signer`).
- [ ] Bug fixes include a regression test that failed before the fix.
- [ ] Default CI tests are 100% deterministic and offline (mocks/injected clocks/seeds); live tests opt-in only.
- [ ] Zero real secrets, mnemonics, or API keys in fixtures or snapshots.
- [ ] Property-based / fuzz / invariant tests considered and executed where parser/math/state risk warrants.
- [ ] Exact commands, pass/fail counts, and `NOT EXECUTED` items (with reason) reported truthfully.
