# Workflow: Performance Optimization (`workflows/performance-optimization.md`)

1. **Correctness & Security Baseline First:** Never trade off safety checks, constant-time crypto, bounds validation, or readability for unmeasured micro-optimizations.
2. **Benchmark Before:** Capture reproducible baseline metrics (gas via `forge test --gas-report` / `forge snapshot`; latency/alloc/bytes via targeted micro-benchmark; bundle/build size).
3. **Locate Real Bottleneck:** Cold storage slots / calldata / loops (Solidity); allocations / KDF bounds / cloning (Rust); request fan-out / retry storms / cache misses / redundant JSON parsing (Connectivity).
4. **Optimize Surgically:** One hypothesis per change; preserve exact behavior and `BigInt` precision.
5. **Benchmark After & Verify Safety:** Compare before vs after numbers, re-run full test/security/fuzz suites, and confirm no overflow/DoS/timing regression.
