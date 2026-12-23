import requests

GAMMA_API = "https://gamma-api.polymarket.com"
POLYGON_RPCS = [
    "https://polygon.drpc.org",
    "https://polygon-bor-rpc.publicnode.com",
    "https://rpc-polygon.blockmachine.io",
]

# Function selector for Gnosis Safe: getOwners()
GET_OWNERS_SELECTOR = "0xa0e67e2b"


def rpc_call(method: str, params: list) -> str:
    payload = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    last_error = None
    for url in POLYGON_RPCS:
        try:
            resp = requests.post(url, json=payload, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            if "error" in data:
                last_error = RuntimeError(f"{url}: {data['error']}")
                continue
            return data.get("result", "0x")
        except Exception as e:
            last_error = e
            continue
    raise RuntimeError(f"All Polygon RPC endpoints failed. Last error: {last_error}")


def is_contract(address: str) -> bool:
    """Returns True if the address has deployed bytecode on Polygon."""
    code = rpc_call("eth_getCode", [address, "latest"])
    return bool(code and code != "0x")


def get_safe_owners(safe_address: str) -> list[str]:
    """
    Calls getOwners() on a Gnosis Safe contract on Polygon.
    Returns a list of owner EOA addresses, or an empty list if not a Safe.
    """
    try:
        raw_hex = rpc_call(
            "eth_call",
            [{"to": safe_address, "data": GET_OWNERS_SELECTOR}, "latest"],
        )
        if not raw_hex or raw_hex == "0x":
            return []

        data = raw_hex[2:]
        # ABI decoding for address[]:
        # word 0 (0:64)   -> offset (usually 0x20)
        # word 1 (64:128) -> array length
        # word 2+         -> 32-byte padded addresses
        if len(data) < 128:
            return []

        count = int(data[64:128], 16)
        owners = []
        for i in range(count):
            start = 128 + (i * 64)
            word = data[start : start + 64]
            if len(word) == 64:
                owners.append("0x" + word[24:])
        return owners
    except Exception:
        return []


def resolve_full_wallet_info(address: str) -> dict:
    """Maps an address to both its Polymarket proxyWallet and owner EOA(s)."""
    result = {
        "input": address,
        "proxy_wallet": address,
        "profile_name": None,
        "is_proxy_contract": False,
        "owner_eoas": [],
    }

    # 1. Forward lookup via Gamma API
    resp = requests.get(
        f"{GAMMA_API}/public-profile",
        params={"address": address},
        timeout=10,
    )
    if resp.status_code == 200:
        profile = resp.json()
        result["proxy_wallet"] = profile.get("proxyWallet") or address
        result["profile_name"] = profile.get("name") or profile.get("pseudonym")

    proxy = result["proxy_wallet"]

    # 2. If the input differed from proxyWallet, the input itself is likely the signer
    if address.lower() != proxy.lower():
        result["owner_eoas"].append(address)

    # 3. Check if proxyWallet is a contract and query Safe owners
    result["is_proxy_contract"] = is_contract(proxy)
    if result["is_proxy_contract"]:
        safe_owners = get_safe_owners(proxy)
        for owner in safe_owners:
            if owner.lower() not in [o.lower() for o in result["owner_eoas"]]:
                result["owner_eoas"].append(owner)

    return result


def print_resolution(address: str) -> None:
    info = resolve_full_wallet_info(address)

    print("\n--- Resolution Result ---")
    print(f"Input Address   : {info['input']}")
    print(f"Profile Name    : {info['profile_name'] or 'Not found'}")
    print(f"Proxy Wallet    : {info['proxy_wallet']}")
    print(f"Is Contract?    : {info['is_proxy_contract']}")

    if info["owner_eoas"]:
        print(f"Connected EOA(s): {', '.join(info['owner_eoas'])}")
    else:
        print(
            "Connected EOA(s): Not exposed via getOwners() "
            "(likely a Magic/email/Deposit proxy wallet — check Polygonscan)"
        )


def main() -> None:
    print("Polymarket Proxy Resolver (type 'q' or press Ctrl+C to exit)")
    while True:
        try:
            addr = input("\nEnter any Polymarket address: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting.")
            break

        if addr.lower() in {"q", "quit", "exit"}:
            print("Exiting.")
            break

        if not (addr.startswith("0x") and len(addr) == 42):
            print("Invalid address format. Expected 0x followed by 40 hex characters.")
            continue

        print_resolution(addr)


if __name__ == "__main__":
    main()
