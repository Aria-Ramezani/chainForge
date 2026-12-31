# Solidity Engineering (`domains/solidity-engineering.md`)

> Note: RAVA Wallet's mobile core does **not** ship custom smart contracts in MVP. Use this module when developing, reviewing, or auditing EVM smart contracts or contract integrations.

## 1. Compiler & Build Hygiene

- **Pin exact pragma** (e.g., `pragma solidity 0.8.28;`) for deployable contracts; use bounded ranges (`^0.8.20`) only for reusable libraries if required.
- **Record exact build manifest:** `solc` version, `evmVersion` (beware `PUSH0` / `MCOPY` / `TSTORE` compatibility across L2s and BSC/older forks!), optimizer runs, `viaIR` flag, metadata hash setting, and commit SHA for reproducible bytecode verification.
- **Warnings as errors** in CI where compatible. Never silence compiler warnings without written rationale.

## 2. Data Locations & Storage Discipline

- **`storage`:** Persistent 32-byte slots; cold `SLOAD` (~2100 gas) vs warm (~100 gas); `SSTORE` zero→non-zero (~20,000 gas). Pack adjacent smaller types (`uint128`, `uint128`, `address`, `uint96`) deliberately when frequently read/written together.
- **`memory`:** Volatile per-call linear byte array; beware quadratic memory expansion DoS on unbounded loops/arrays.
- **`calldata`:** Immutable, cheapest for external read-only array/struct/string parameters.
- **`transient` storage (`EIP-1153`, Cancun+):** Cleared per transaction; verify target chain EVM version support before using `tstore`/`tload` (e.g., for reentrancy locks). Watch nested multicall/reentrancy semantics.

## 3. Contract Architecture Patterns

- **Checks-Effects-Interactions (CEI):** Validate preconditions → mutate all internal state → perform external calls. Consider `ReentrancyGuard` / transient guard for complex multi-contract state graphs.
- **Custom errors > `require(string)`:** Cheaper deployment and runtime gas; strongly typed revert selectors (`error InsufficientBalance(uint256 available, uint256 required);`).
- **Pull over Push payments:** Prefer user-initiated withdrawal (`claim()`) over looping payouts to untrusted recipients (eliminates DoS & reentrancy vectors).
- **Explicit Access Control:** Least-privilege RBAC (`AccessControl` / `AccessControlDefaultAdminRules`) or 2-step ownership transfer (`Ownable2Step`). Document every privileged role, timelock, pause boundary, and emergency capability.
- **Events for all state-changing admin/value actions:** Index key query fields (max 3 indexed per event). Remember dynamic indexed types (`string`, `bytes`) hash to `keccak256`.
- **Safe arithmetic & scaling:** Solidity `>=0.8.0` has checked arithmetic by default, **NOT** rounding-direction safety! Always check division-before-multiplication precision loss and `unchecked {}` blocks rigorously. Choose rounding direction explicitly to favor protocol solvency (round down shares/payouts, round up debt/deposits).
- **Safe external token calls:** Use `SafeERC20`-style wrappers for non-standard tokens (missing bool return like USDT, `false` return instead of revert). Account for fee-on-transfer and rebasing tokens if arbitrary tokens are supported.

## 4. Inheritance, Libraries & Proxy Upgradeability

- **Inheritance (C3 linearization):** Keep hierarchy shallow and explicit; override resolution must be verified. Watch shadowed state variables and `super` call ordering.
- **Libraries:** Internal functions inline at compile time; external libraries require linking and `DELEGATECALL` semantics (cannot be `selfdestruct` safely in older EVMs).
- **Proxies (Transparent / UUPS / Beacon / Diamond):**
  - **Storage layout safety:** Never reorder, retype, or remove existing state variables. Append only, or use **ERC-7201 namespaced storage** slots to prevent collisions across upgrades and inheritance edits.
  - **Initialization:** Protect implementation constructors with `_disableInitializers()`. Protect `initialize()` with `initializer` modifier and explicit `reinitializer(v)` on upgrades. Confirm authorization on `_authorizeUpgrade` (UUPS).
  - **No `immutable`/`constructor` assumptions** for proxy state—constructor sets implementation code only, not proxy storage!
  - **Upgrade verification:** Run automated storage-layout diff checks before every upgrade.

## 5. Gas Optimization Discipline

- **Correctness and security first—never sacrifice clarity or safety for minor gas savings.**
- Measure gas before and after (`forge test --gas-report` / `forge snapshot`).
- High-leverage safe wins: custom errors, `calldata` params, caching storage reads in local variables, packing frequently co-accessed fields, avoiding unbounded array iteration, `immutable` / `constant` values.
