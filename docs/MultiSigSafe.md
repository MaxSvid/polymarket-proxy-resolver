MultiSig: Safe

# What is a MultiSig / Safe Wallet?

**Safe** (formerly **Gnosis Safe**) is a smart-contract **MultiSig (multi-signature)** wallet on Ethereum and EVM-compatible chains like Polygon. Instead of being controlled by a single private key like MetaMask or Rabby, a Safe is a programmable vault on the blockchain governed by a list of **owners** and a **signature threshold**.

---

## 1. How a Safe MultiSig Works

* **M-of-N Approvals:** A Safe defines a list of authorized owner addresses (`N`) and a minimum number of signatures (`M`) required to execute any transaction.
  * *Example (Team Treasury):* A **3-of-5** Safe has 5 owners and requires at least 3 signatures before funds can move, so no single person can drain the wallet alone.
  * *Example (Solo Polymarket User):* A **1-of-1** Safe has 1 owner and requires just 1 signature.
* **Minimal Proxy Architecture:** Deploying a full smart contract for every user is expensive. Instead, Safe uses a factory (`GnosisSafeProxyFactory`) to deploy a lightweight **proxy contract** for each wallet that delegates its logic to a single shared `GnosisSafe` master contract.
* **On-Chain Signature Verification:** When a transaction is proposed, required owners sign an EIP-712 message off-chain. Once the threshold is met, those signatures are packed together, sorted by signer address, and submitted to `execTransaction`, which verifies every signature on-chain before moving funds or interacting with another contract.

---

## 2. Why You See `MultiSig: Safe` on Polymarket

When Polymarket creates a legacy **Safe Wallet** for a MetaMask or Rabby user, it typically deploys a **1-of-1 Safe** on Polygon:

| Role | Address | What It Does |
| :--- | :--- | :--- |
| **Owner / Signer (`N = 1`)** | Your personal EOA (MetaMask / Rabby) | Signs approvals off-chain. Holds no Polymarket positions. |
| **Threshold (`M = 1`)** | `1` | Only 1 signature is needed, so you still trade solo. |
| **Safe Vault (Proxy)** | Smart contract on Polygon | Holds collateral (`USDC.e` / `pUSD`) and `ERC-1155` outcome shares. |

### Why use a MultiSig contract for a single user?
* Separates **ownership/signing** (the key) from **custody** (the vault).
* Enables **gasless trading** via Polymarket's relayer.
* Allows **atomic batching** (multiple approvals or trades executed in one transaction).

---

## 3. How `resolve_wallets.py` Detects a Safe Owner

Because a Safe is a standardized smart contract, it exposes a public read-only function called **`getOwners()`**:

* **Function selector:** `0xa0e67e2b`
* **RPC call:** `eth_call` to the Safe contract address with `data: "0xa0e67e2b"`
* **Result:** Returns an ABI-encoded `address[]` array listing every connected owner EOA.

```python
# Function selector for Gnosis Safe: getOwners()
GET_OWNERS_SELECTOR = "0xa0e67e2b"