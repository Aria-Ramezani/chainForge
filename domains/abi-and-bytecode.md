# ABI & Bytecode Analysis (`domains/abi-and-bytecode.md`)

## 1. Solidity ABI Encoding Essentials

- **Function selector:** First 4 bytes of `keccak256("funcName(type1,type2,...)")`—canonical names only (e.g., `uint256`, NOT `uint`; no spaces).
  - Common read-only ERC-20 selectors:
    - `balanceOf(address)` → `0x70a08231`
    - `decimals()` → `0x313ce567`
    - `symbol()` → `0x95d89b41`
    - `name()` → `0x06fdde03`
    - `totalSupply()` → `0x18160ddd`
    - `allowance(address,address)` → `0xdd62ed3e`
  - Common write selectors (for wallet clear-signing decoding, NOT Phase 07 read-only execution!):
    - `transfer(address,uint256)` → `0xa9059cbb`
    - `approve(address,uint256)` → `0x095ea7b3`
    - `transferFrom(address,address,uint256)` → `0x23b872dd`
    - `permit(...)` → `0xd505accf`
- **32-byte word alignment:** Static types (`address`, `uint*`, `bool`, `bytesN`) occupy 32-byte slots; `address` is left-padded with **12 zero bytes** (validate those 12 upper bytes are `0x00` when decoding—do not ignore dirty high bits!).
- **Dynamic types (`string`, `bytes`, `T[]`):** Encoded via offset pointer → byte length → padded payload.
- **Bounds checking untrusted ABI output:**
  - Verify minimum length before slicing.
  - Validate offset fits within buffer length and does not overflow (`offset + 32 + length`).
  - Handle non-standard legacy `bytes32` return values for `name()`/`symbol()` (e.g., MKR-style) explicitly or reject cleanly.
  - Enforce maximum decoded string length (prevents memory DoS & UI overflow).
- **Encoding pitfall:** `abi.encodePacked` concatenates dynamic types **without lengths** → **hash collision risk** (`("ab","c") == ("a","bc")`). Use `abi.encode` for hashing/signatures!

## 2. Events & Log Decoding

- `topic[0]`: `keccak256` of canonical event signature (except `anonymous` events).
- `topic[1..3]`: Up to 3 `indexed` arguments (dynamic types are hashed, NOT stored raw!).
- `data`: ABI-encoded non-indexed arguments.
- **ERC-20 `Transfer(address,address,uint256)`** vs **ERC-721 `Transfer(address,address,uint256)`** share the **exact same `topic[0]`** (`0xddf252ad...`)! Distinguish by whether `tokenId` is in `topic[3]` (4 topics total = ERC-721) vs `value` in `data` (3 topics total = ERC-20).

## 3. Revert Data & Error Decoding

- `Error(string)` selector: `0x08c379a0`
- `Panic(uint256)` selector: `0x4e487b71` (e.g., `0x01` assert, `0x11` arithmetic over/underflow, `0x12` div-by-zero, `0x32` array OOB, `0x41` out of memory)
- Custom errors: 4-byte selector + ABI-encoded fields.
- **Returnbomb caution:** Malicious contracts can return megabytes of revert/return data to consume caller gas during copy; cap copy size in low-level calls and wallet RPC parsers!

## 4. Bytecode, Proxies & Clear-Signing Inspection

- **Creation bytecode** (runs `constructor`, returns runtime code) vs **runtime bytecode** (stored on-chain).
- **Immutable/constant verification:** `immutables` are embedded in runtime bytecode; verify source via **reproducible compilation** + metadata hash check (Sourcify / exact compiler match).
- **Proxy detection slots (`ERC-1967`):**
  - Implementation: `0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc`
  - Beacon: `0xa3f0ad74e5423aebfd80d3ef4346578335a9a72aeaee59ff6cb3582b35133d50`
  - Admin: `0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103`
- **EIP-7702 delegation designator:** Code beginning with `0xef0100 || 20-byte address` indicates an EOA delegated to contract code!
- **Selector clash awareness:** Two unrelated signatures can collide on 4 bytes—always verify full ABI/signature context during clear signing and proxy design.
- **Tools:** `cast 4byte` / `cast abi-decode` / `cast disassemble` / `solc --asm` / `forge inspect <Contract> storageLayout`.
