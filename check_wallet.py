import re
import sys
import requests

GAMMA_API = "https://gamma-api.polymarket.com"
DATA_API = "https://data-api.polymarket.com"
POLYGON_RPC = "https://polygon-rpc.com"
USDC_E_CONTRACT = "0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174"


def is_valid_address(address: str) -> bool:
    return bool(re.fullmatch(r"0x[a-fA-F0-9]{40}", address.strip()))


def resolve_wallet(address: str) -> dict:
    """Checks if the input address is the proxy/account wallet or a signer/EOA."""
    resp = requests.get(
        f"{GAMMA_API}/public-profile",
        params={"address": address},
        timeout=10,
    )
    if resp.status_code != 200:
        return {"input": address, "proxy_wallet": address, "is_same_as_proxy": True, "profile": None}

    profile = resp.json()
    proxy_wallet = profile.get("proxyWallet") or address
    return {
        "input": address,
        "proxy_wallet": proxy_wallet,
        "is_same_as_proxy": address.lower() == proxy_wallet.lower(),
        "profile": profile,
    }


def get_usdc_balance(wallet_address: str) -> float:
    """Reads raw USDC.e balance on Polygon via eth_call (no web3 dependency)."""
    clean_addr = wallet_address.lower().replace("0x", "").zfill(64)
    data = "0x70a08231" + clean_addr
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "eth_call",
        "params": [{"to": USDC_E_CONTRACT, "data": data}, "latest"],
    }
    resp = requests.post(POLYGON_RPC, json=payload, timeout=10)
    result_hex = resp.json().get("result", "0x0")
    return int(result_hex, 16) / 1e6


def get_positions(proxy_wallet: str, status: str = "OPEN", limit: int = 50) -> list:
    """Fetches positions from Polymarket Data API v2 using cursor pagination."""
    all_positions = []
    cursor = None

    while True:
        params = {"user": proxy_wallet, "status": status, "limit": limit}
        if cursor:
            params["cursor"] = cursor

        resp = requests.get(f"{DATA_API}/v2/positions", params=params, timeout=10)
        resp.raise_for_status()
        body = resp.json()

        rows = body.get("data", []) if isinstance(body, dict) else body
        all_positions.extend(rows)

        pagination = body.get("pagination", {}) if isinstance(body, dict) else {}
        if not pagination.get("has_more") or not pagination.get("next_cursor"):
            break
        cursor = pagination["next_cursor"]

    return all_positions


def inspect_polymarket_wallet(address: str) -> None:
    print(f"\nInspecting: {address}")
    print("-" * 70)

    info = resolve_wallet(address)
    proxy = info["proxy_wallet"]
    profile = info["profile"]

    if profile:
        name = profile.get("name") or profile.get("pseudonym") or "Unknown"
        print(f"Profile      : {name}")
        if info["is_same_as_proxy"]:
            print("Address Type : Proxy / Account Wallet (holds funds & positions)")
        else:
            print("Address Type : Signer / EOA (holds NO Polymarket positions)")
            print(f"Linked Proxy : {proxy}")
    else:
        print("Profile      : Not found on Gamma API (querying address directly)")

    try:
        usdc_balance = get_usdc_balance(proxy)
        print(f"USDC.e Cash  : ${usdc_balance:,.2f}")
    except Exception as e:
        print(f"USDC.e Cash  : Error reading RPC ({e})")

    try:
        positions = get_positions(proxy, status="OPEN")
        print(f"Open Pos.    : {len(positions)}\n")

        if not positions:
            print("  No open positions found.")
            return

        total_value = 0.0
        for i, p in enumerate(positions, start=1):
            title = p.get("title") or p.get("market") or p.get("conditionId", "Unknown")
            outcome = p.get("outcome", "")
            size = float(p.get("size") or 0)
            cur_value = float(p.get("currentValue") or 0)
            total_value += cur_value
            print(f"  {i:>2}. [{outcome}] {title[:52]}")
            print(f"      Shares: {size:,.2f} | Current Value: ${cur_value:,.2f}")

        print("-" * 70)
        print(f"Total Position Value: ${total_value:,.2f}")
    except Exception as e:
        print(f"Positions    : Error fetching Data API v2 ({e})")


def main() -> None:
    # Support passing an address directly: python check_wallet.py 0x...
    if len(sys.argv) > 1:
        addr = sys.argv[1].strip()
        if not is_valid_address(addr):
            print("Invalid address format. Expected 0x followed by 40 hex characters.")
            sys.exit(1)
        inspect_polymarket_wallet(addr)
        return

    # Interactive terminal loop
    print("Polymarket Wallet Inspector (type 'q' or press Ctrl+C to exit)")
    while True:
        try:
            addr = input("\nEnter wallet address: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting.")
            break

        if addr.lower() in {"q", "quit", "exit"}:
            print("Exiting.")
            break

        if not is_valid_address(addr):
            print("Invalid address format. Expected 0x followed by 40 hex characters.")
            continue

        inspect_polymarket_wallet(addr)


if __name__ == "__main__":
    main()