import re
import sys
from datetime import datetime, timezone
import requests

GAMMA_API = "https://gamma-api.polymarket.com"
DATA_API = "https://data-api.polymarket.com"
POLYGON_RPCS = [
    "https://polygon.drpc.org",
    "https://polygon-bor-rpc.publicnode.com",
    "https://rpc-polygon.blockmachine.io",
]

# 6-decimal ERC-20 collateral contracts on Polygon
PUSD_CONTRACT = "0xC011a7E12a19f7B1f670d46F03B03f3342E82DFB"
USDC_E_CONTRACT = "0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174"


def is_valid_address(address: str) -> bool:
    return bool(re.fullmatch(r"0x[a-fA-F0-9]{40}", address.strip()))


def format_timestamp(raw_ts: str | None) -> str:
    if not raw_ts:
        return "Unknown"
    try:
        dt = datetime.fromisoformat(raw_ts.replace("Z", "+00:00"))
        return dt.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    except ValueError:
        return str(raw_ts)


def resolve_wallet(address: str) -> dict:
    """Checks if the input address is the proxy/account wallet or a signer/EOA."""
    resp = requests.get(
        f"{GAMMA_API}/public-profile",
        params={"address": address},
        timeout=10,
    )
    if resp.status_code != 200:
        return {
            "input": address,
            "proxy_wallet": address,
            "is_same_as_proxy": True,
            "profile": None,
        }

    profile = resp.json()
    proxy_wallet = profile.get("proxyWallet") or address
    return {
        "input": address,
        "proxy_wallet": proxy_wallet,
        "is_same_as_proxy": address.lower() == proxy_wallet.lower(),
        "profile": profile,
    }


def get_erc20_balance(wallet_address: str, contract_address: str, decimals: int = 6) -> float:
    """Reads an ERC-20 token balance on Polygon via eth_call with RPC fallbacks."""
    clean_addr = wallet_address.lower().replace("0x", "").zfill(64)
    data = "0x70a08231" + clean_addr
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "eth_call",
        "params": [{"to": contract_address, "data": data}, "latest"],
    }
    last_error = None
    for url in POLYGON_RPCS:
        try:
            resp = requests.post(url, json=payload, timeout=10)
            resp.raise_for_status()
            body = resp.json()
            if "error" in body:
                last_error = RuntimeError(f"{url}: {body['error']}")
                continue
            result_hex = body.get("result", "0x0")
            if not result_hex or result_hex == "0x":
                return 0.0
            return int(result_hex, 16) / (10 ** decimals)
        except Exception as e:
            last_error = e
            continue
    raise RuntimeError(f"All Polygon RPC endpoints failed. Last error: {last_error}")


def get_positions(proxy_wallet: str, status: str = "OPEN", limit: int = 100) -> list:
    """Fetches positions from Polymarket Data API v2 using cursor pagination."""
    all_positions = []
    cursor = None

    while True:
        params = {"user": proxy_wallet, "status": status, "limit": limit}
        if cursor:
            params["cursor"] = cursor

        resp = requests.get(f"{DATA_API}/v2/positions", params=params, timeout=10)
        if not resp.ok:
            try:
                err_body = resp.json()
                err_msg = err_body.get("error", resp.text)
            except ValueError:
                err_msg = resp.text
            raise RuntimeError(f"{resp.status_code} {resp.reason}: {err_msg}")
        body = resp.json()

        rows = body.get("data", []) if isinstance(body, dict) else body
        all_positions.extend(rows)

        pagination = body.get("pagination", {}) if isinstance(body, dict) else {}
        if not pagination.get("has_more") or not pagination.get("next_cursor"):
            break
        cursor = pagination["next_cursor"]

    return all_positions


def extract_position_values(p: dict) -> tuple[float, float]:
    """Handles both camelCase and snake_case field names from Polymarket API."""
    size = float(p.get("size") or p.get("shares") or p.get("balance") or 0)
    cur_value = float(
        p.get("currentValue")
        or p.get("current_value")
        or p.get("value")
        or 0
    )
    return size, cur_value


def inspect_polymarket_wallet(address: str) -> None:
    print(f"\nInspecting: {address}")
    print("-" * 70)

    info = resolve_wallet(address)
    proxy = info["proxy_wallet"]
    profile = info["profile"]

    if profile:
        name = profile.get("name") or profile.get("pseudonym") or "Unknown"
        created_at = format_timestamp(profile.get("createdAt"))
        print(f"Profile      : {name}")
        print(f"Created      : {created_at}")
        if info["is_same_as_proxy"]:
            print("Address Type : Proxy / Account Wallet (holds funds & positions)")
        else:
            print("Address Type : Signer / EOA (holds NO Polymarket positions)")
            print(f"Linked Proxy : {proxy}")
    else:
        print("Profile      : Not found on Gamma API (querying address directly)")

    # Cash Balances (pUSD + USDC.e on Polygon)
    total_cash = 0.0
    try:
        pusd_balance = get_erc20_balance(proxy, PUSD_CONTRACT, decimals=6)
        usdc_e_balance = get_erc20_balance(proxy, USDC_E_CONTRACT, decimals=6)
        total_cash = pusd_balance + usdc_e_balance
        print(f"pUSD Cash    : ${pusd_balance:,.2f}")
        print(f"USDC.e Cash  : ${usdc_e_balance:,.2f}")
        print(f"Total Cash   : ${total_cash:,.2f}")
    except Exception as e:
        print(f"Cash Balance : Error reading RPC ({e})")

    # Positions (Active vs Total All-Time)
    try:
        open_rows = get_positions(proxy, status="OPEN")
        active_positions = []
        for p in open_rows:
            size, cur_value = extract_position_values(p)
            if size > 0 or cur_value > 0:
                active_positions.append((p, size, cur_value))

        # Fetch closed positions solely for the all-time count
        try:
            closed_rows = get_positions(proxy, status="CLOSED")
            closed_count = len(closed_rows)
        except Exception:
            closed_count = 0

        total_positions_all_time = len(active_positions) + closed_count
        print(
            f"Total Pos.   : {total_positions_all_time} all-time "
            f"({len(active_positions)} active, {closed_count} closed)"
        )
        print("-" * 70)

        if not active_positions:
            print("  No active open positions.")
            print(f"Total Account Value (Cash + Positions): ${total_cash:,.2f}")
            return

        total_pos_value = 0.0
        for i, (p, size, cur_value) in enumerate(active_positions, start=1):
            title = p.get("title") or p.get("market") or p.get("conditionId", "Unknown")
            outcome = p.get("outcome", "")
            total_pos_value += cur_value
            print(f"  {i:>2}. [{outcome}] {title[:52]}")
            print(f"      Shares: {size:,.2f} | Current Value: ${cur_value:,.2f}")

        print("-" * 70)
        print(f"Total Position Value : ${total_pos_value:,.2f}")
        print(f"Total Account Value  : ${total_cash + total_pos_value:,.2f} (Cash + Positions)")
    except Exception as e:
        print(f"Positions    : Error fetching Data API v2 ({e})")


def main() -> None:
    if len(sys.argv) > 1:
        addr = sys.argv[1].strip()
        if not is_valid_address(addr):
            print("Invalid address format. Expected 0x followed by 40 hex characters.")
            sys.exit(1)
        inspect_polymarket_wallet(addr)
        return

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