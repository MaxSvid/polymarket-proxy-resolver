# Understanding Polymarket Wallet Addresses (Signer vs. Proxy / Safe / Deposit)

Every Polymarket account has **two separate addresses** under the hood:
1. **Signer Address (EOA):** Signs permissions and approvals to authorize trades.
2. **Account Wallet (Proxy / Deposit / Safe):** A smart-contract vault on Polygon that actually holds the funds (`USDC.e` / `pUSD`) and outcome shares (`ERC-1155`).

When you paste an address into a tracker or API and see **$0** and **empty positions**, you almost always copied the **Signer Address** instead of the **Account Wallet** (or the tracker does not index Polymarket's ERC-1155 outcome tokens).

---

## The Vault & Key Analogy

Think of a Polymarket account like a bank safe-deposit box:

* **Signer Address (EOA) = The Key**
  * Standard wallet controlled by a private key (e.g., MetaMask, Rabby, or a key generated behind the scenes for Google/email logins).
  * Holds **no Polymarket funds** and **no outcome positions**.
  * Its only job is to cryptographically sign messages authorizing trades and withdrawals.
* **Account Wallet (Proxy / Deposit / Safe) = The Vault**
  * Smart contract deployed on Polygon specifically for that user.
  * Actually holds all collateral (`USDC.e` / `pUSD`) and `YES`/`NO` conditional outcome tokens (`ERC-1155`).

Polymarket uses this split to enable **gasless trading** (Polymarket's relayer pays Polygon gas fees after the signer approves) and atomic multi-step transactions.

---

## Side-by-Side Comparison

| Feature | Signer Address (EOA) | Account Wallet (Proxy / Deposit / Safe) |
| :--- | :--- | :--- |
| **What it is** | Standard wallet controlled by a private key | Smart contract deployed on Polygon |
| **Holds funds & positions?** | **No** (shows `$0` and no positions) | **Yes** (holds collateral + ERC-1155 shares) |
| **Polymarket naming** | Signer / EOA | **Deposit Wallet** (newer accounts), **Proxy Wallet** (legacy email/Google), or **Safe Wallet** (legacy MetaMask) |
| **Use it for** | Signing CLOB orders & authentication | Tracking bots, Data API queries, Polygonscan balances, deposits |

---

## Why Trackers Like DeBank Can Show `$0`

1. **You copied the Signer instead of the Account Wallet**
   * Pulling an address from a transaction's `from` field on Polygonscan or copying a raw MetaMask address usually gives you the **Signer**. Querying `data-api.polymarket.com/v2/positions?user=<addr>` or DeBank on a Signer returns empty.
2. **DeBank doesn't fully index Polymarket ERC-1155 shares**
   * Even when you paste the **correct** Account Wallet into DeBank, Polymarket positions are custom `ERC-1155` Conditional Tokens. General portfolio trackers often only display idle `USDC.e` cash. If 100% of the wallet's balance is deployed in open markets, DeBank can look empty while Polymarket-aware tools (using the Data API) show the full position value.

---

## How to Handle This in Your Code / Bot

Always resolve the input address to the underlying **Account Wallet (`proxyWallet`)** before querying positions or saving a wallet to your database.

### 1. Resolve Signer → Account Wallet (Gamma API)
```http
GET [https://gamma-api.polymarket.com/public-profile?address=0x](https://gamma-api.polymarket.com/public-profile?address=0x)...