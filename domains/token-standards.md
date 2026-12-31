# Token Standards (`domains/token-standards.md`)

> Always treat on-chain token metadata (`name`, `symbol`, `decimals`, logos) as **untrusted attacker-controlled input** (`ENG-045`, `TH-012`).

## 1. Canonical Token Identity (`ADR-0016`)

- **RAVA identity rule:** `(family, networkId, normalizedContractAddress)`—**excludes `decimals`, `symbol`, and `name`**.
- **Native vs wrapped/ERC-20 distinction:** Polygon PoS (`evm:137`) native gas token is **`POL`**, NOT legacy ERC-20 `MATIC`. BSC (`evm:56`) BEP-20 uses the ERC-20 interface with native **`BNB`**.

## 2. Core Standards & Quirks

| Standard | Status | Key Behaviors & Pitfalls |
|---|---|---|
| **ERC-20** (incl. BEP-20) | **Final** | **Non-standard returns:** USDT/older tokens omit `bool` return on `transfer`/`approve`/`transferFrom`. **Approve race condition:** prefer `increaseAllowance`/`decreaseAllowance` or set-to-0-then-N. **Fee-on-transfer:** received delta < `amount`. **Rebasing:** balance changes without `Transfer` event. **Pausable / Blocklistable:** transfers may revert unexpectedly. **Multiple entrypoints / proxies:** same underlying balance via two addresses. **Low/high decimals:** `6` (USDC/USDT), `8` (WBTC), `18` (most)—never assume 18! |
| **ERC-2612 (`permit`)** | **Final** | Gasless EIP-712 approval; verify `nonce`, `deadline`, chain-fork-safe `DOMAIN_SEPARATOR`, and handle front-run griefing (tx calling `permit` reverts if attacker front-runs it on-chain first!). |
| **ERC-721** (NFT) | **Final** | `safeTransferFrom` triggers `onERC721Received` **callback → reentrancy vector!** `tokenURI` is untrusted (SSRF/XSS/SVG script risk in wallets). |
| **ERC-1155** (Multi-token) | **Final** | `safeTransferFrom` / `safeBatchTransferFrom` invoke `onERC1155Received` / `onERC1155BatchReceived` hooks (**reentrancy!**). Watch duplicate IDs in batch arrays. |
| **ERC-4626** (Tokenized Vault) | **Final** | **First-depositor / inflation attack** (donate assets to skew share price and round victim shares to 0)—mitigate with virtual shares/offsets (`_decimalsOffset`) or dead shares. Check rounding directions: `previewDeposit`/`previewRedeem` round down; `previewMint`/`previewWithdraw` round up. |
| **ERC-777** | **Final** (deprecated usage) | `tokensToSend` / `tokensReceived` hooks on **every** transfer—classic source of ERC-20-incompatible reentrancy! |
| **ERC-165** | **Final** | Interface detection via `supportsInterface(bytes4)` (never trust external claim blindly). |
| **ERC-7201** | **Final** | Namespaced storage layout formula eliminating proxy storage collisions. |

## 3. Safe Token Metadata Handling in Wallets

When reading `name()`, `symbol()`, `decimals()` via `eth_call`:
1. Confirm target address actually has deployed contract bytecode (`eth_getCode !== '0x'`) before saving a custom token (`ENG-046`).
2. Bound return data length strictly (reject oversized ABI strings / returnbombs).
3. Reject/strip **ASCII control chars** (`0x00–0x1F`, `0x7F`) and **Unicode BiDi overrides/isolates** (`\u202A–\u202E`, `\u2066–\u2069`, `\u200E–\u200F`) used in phishing spoofs!
4. Validate `decimals` is a bounded uint8 integer (e.g., `<= 36`, warn outside `0..18`).
5. Display untrusted custom/discovered tokens explicitly as **`unverified`** with truncated checksummed contract address alongside ticker.
6. Flag phishing-pattern names/tickers mimicking URLs or well-known stablecoins without curated verification.
