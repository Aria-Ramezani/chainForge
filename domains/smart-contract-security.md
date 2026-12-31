# Smart Contract Security (`domains/smart-contract-security.md`)

Aligned with **OWASP Smart Contract Top 10 (2025 & 2026)**, primary EIP/ERC security semantics, and production post-mortem patterns. (Independently authored.)

## 1. OWASP Smart Contract Top 10: 2026 Checklist Map

| ID | Category | Primary Root Causes & What to Look For |
|---|---|---|
| **SC01:2026** | Access Control | Missing role/owner checks, unprotected `initialize`/`upgrade`/`mint`/`withdraw`, `tx.origin` auth, single-step ownership mistakes, wrong `msg.sender` across proxy/forwarder/ERC-2771. |
| **SC02:2026** | Business Logic | Broken state machines, invariant violations, share-inflation/first-depositor attacks (ERC-4626), incorrect fee accounting, missing deadline/slippage checks, flawed reward distribution. |
| **SC03:2026** | Price Oracle Manipulation | Spot AMM reserve pricing (`getReserves`), missing Chainlink staleness/roundId/answeredInRound/L2-sequencer-uptime checks, wrong decimal scaling, single-source oracle dependency. |
| **SC04:2026** | Flash Loan–Facilitated Attacks | Governance snapshot bypass, collateral/ratio manipulation within a single atomic tx, liquidity skew, callback assumption violations. |
| **SC05:2026** | Lack of Input Validation | Zero-address misses, unchecked array length parity, unbounded loops/batch sizes, arbitrary target/calldata injection (`target.call(data)`), unvalidated `chainId`/nonce/deadline. |
| **SC06:2026** | Unchecked External Calls | Ignored low-level `call`/`transfer`/`send` bool, non-standard ERC-20 return handling, returnbomb (excessive returndata copy), calling EOAs assuming contract execution. |
| **SC07:2026** | Arithmetic Errors (Rounding & Precision) | Divide-before-multiply, rounding in attacker's favor, decimal mismatch (`6` vs `8` vs `18`), phantom dust extraction, silent truncation in unsafe downcasts (`uint128(x)`). |
| **SC08:2026** | Reentrancy Attacks | Single-function, cross-function, cross-contract, **read-only reentrancy** (stale view price read mid-callback!), ERC-777/ERC-721/ERC-1155 hooks, native ETH `receive`/`fallback`. |
| **SC09:2026** | Integer Overflow & Underflow | Unsafe `unchecked {}` blocks, `assembly`/Yul wraparound, signed-to-unsigned casts (`int256`↔`uint256`), Solidity `<0.8.0` contracts without SafeMath. |
| **SC10:2026** | Proxy & Upgradeability | Storage slot collisions, uninitialized implementation contracts, missing `_authorizeUpgrade` guard, selector clashes, constructor vs initializer mix-up, broken `reinitializer` sequence. |

*Additional enduring classes (also in 2025 list & real incidents):*
- **Insecure Randomness:** `block.prevrandao`, `block.timestamp`, `blockhash` used for high-value fairness (use VRF + commit-reveal with explicit griefing analysis).
- **DoS & Griefing:** Unbounded loops, revert-on-receive push payouts, block gas limit exhaustion, dust/allowance front-running (`approve` race, `permit` front-run DoS).
- **Cryptography & Signatures:** Replay (missing nonce/`chainId`/`verifyingContract`), **signature malleability** (`s` vs `n-s`, missing low-S check), `ecrecover` returning `address(0)` accepted when `signer == address(0)`, EIP-712 struct-hash collisions (`encodePacked` ambiguity!).
- **MEV / Front-running / Sandwiching:** Missing `minAmountOut`, `deadline`, slippage caps, or predictable liquidation/arbitrage windows.
- **Cross-Chain & Bridge Verification:** Wrong source chain/domain ID, spoofed relayer/messenger, unverified Merkle root/finality, message replay across forks.

## 2. Genuine Vulnerability vs Theoretical Finding vs False Positive

Every candidate issue must pass a **3-part reality test** before reporting as High/Critical:

1. **Concrete Precondition:** Who can trigger it? (Anyone vs compromised trusted owner vs impossible state?) What capital/privilege is required?
2. **Reachable Execution Path:** Show exact function sequence, call graph, and state transitions—not just a grep hit.
3. **Measurable Impact:** Direct loss of funds, permanent lock, unauthorized privilege escalation, insolvency, or protocol halt—with quantified worst-case bounds.

Downgrade/reclassify honestly:
- **Centralization / Admin trust risk** (e.g., owner can set fee within bounds) → Informational / Trust Assumption unless unauthorized or unannounced.
- **Grep pattern blocked by upstream check or invariant** → **False Positive** (document why safe, do not inflate severity!).
- **Low-probability theoretical edge case requiring unreachable inputs** → Low / Informational with exact assumption stated.
