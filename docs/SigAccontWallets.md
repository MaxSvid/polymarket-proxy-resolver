# Polymarket Wallet Architecture: Signer vs. Account Wallets

Every Polymarket account separates **who authorizes trades** from **who holds the money and positions**. Confusing these two addresses—or overlooking how Polymarket evolved from legacy Proxy/Safe contracts to Deposit Wallets—is the main reason portfolio trackers show `$0` or empty positions.

---

## 1. The Core Split: Signer vs. Account Wallet

* **Signer Address (EOA — the "key"):** A standard externally owned account (MetaMask, Rabby, or a key managed behind the scenes for email/Google login). It generally holds **no Polymarket collateral and no outcome tokens**. Its job is to sign cryptographic approvals authorizing trades and relayer batches.
* **Account Wallet (Smart Contract — the "vault"):** A per-user smart contract deployed on Polygon that actually holds collateral (`pUSD` on V2 / legacy `USDC.e`) and all `YES`/`NO` conditional outcome tokens (`ERC-1155`). Separating the two allows Polymarket's relayer to pay gas for gasless trading, bundle approvals into a single surface, and isolate trading authority (such as session keys) from ownership.

---

## 2. The Three Account Wallet Types

Which smart-contract wallet an account uses is chronological—based on when the account wallet was deployed—rather than a user setting:

| Wallet Type | When It Applies | How It's Signed | Relayer Type | Session Keys |
| :--- | :--- | :--- | :--- | :--- |
| **Deposit Wallet** | Current default for account wallets deployed on or after **May 4, 2026** | `signatureType = 3` (`POLY_1271`), ERC-7739-wrapped signature | `WALLET` (`WALLET-CREATE` to deploy) | Supported (beta) |
| **Proxy Wallet** | Legacy accounts created via Magic Link or Google auth | `signatureType = 1`, standard EIP-712 | `PROXY` | Not supported |
| **Safe Wallet** | Legacy accounts created with an external signer (MetaMask, Rabby) | `signatureType = 2`, standard EIP-712 | `SAFE` | Not supported |

*(Note: Deposit Wallets deployed on or after **June 29, 2026** use a beacon-proxy pattern instead of the earlier UUPS-based ERC-1967 pattern, which affects deterministic `CREATE2` address derivation.)*

---

## 3. Why DeBank Often Shows `$0` While Polymarket-Aware Tools Show Positions

1. **Wrong address pasted:** Pasting a **Signer (EOA)** into DeBank returns `$0` and no Polymarket positions because all funds and shares sit inside the smart-contract Account Wallet, not on the signer. Tools like Predicts.guru query Polymarket's Data API, which tracks the account wallet directly.
2. **Custom `ERC-1155` indexing gaps:** Even when you paste the **correct Account Wallet**, Polymarket outcome shares are custom `ERC-1155` Conditional Tokens. General portfolio trackers often do not price or index them—showing only idle collateral cash. If most of a wallet's value is locked in open prediction-market shares, DeBank can look empty while Polymarket-aware tools show the full portfolio.
3. **Collateral migration (`USDC.e` → `pUSD`):** Following the Polymarket V2 migration, trading collateral moved to **`pUSD`** (Polymarket USD, a 6-decimal ERC-20 backed by USDC). Checkers that only read legacy `USDC.e` balances can miss uninvested `pUSD` sitting in the vault.

---

## 4. How to Find the Original / Connected Address

| Direction | How to Find It | Notes |
| :--- | :--- | :--- |
| **Signer → Account Wallet** *(Forward lookup)* | `GET https://gamma-api.polymarket.com/public-profile?address=0x...` | Returns profile metadata including `proxyWallet`. If the input differs from `proxyWallet`, the input was a signer. |
| **Safe Wallet → Owner EOA** *(Reverse lookup)* | Call `getOwners()` (selector `0xa0e67e2b`) on the contract via Polygon RPC. | Works directly for legacy Gnosis Safe wallets (MetaMask/Rabby). |
| **Deposit / Proxy Wallet → Signer** *(Reverse lookup)* | Inspect the contract's deployment transaction / internal transactions on Polygonscan, or verify a candidate signer via `CREATE2` derivation. | Needed because Deposit and legacy Proxy wallets typically do not expose `getOwners()` on-chain. |

---

## 5. Recommended Workflow with This Repo

1. **Resolve the address type first:**
   ```powershell
   uv run resolve_wallets.py