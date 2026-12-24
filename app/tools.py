# To add a new tool: write a script with a function that prints the result for one address,
# then add one entry here. It appears on the web page automatically (its printed text is shown as is;
# for labelled rows, add a small parser for its slug in app/static/index.html, see PARSERS).
from app.scripts import check_wallet, resolve_wallets

TOOLS = [
    {
        "key": "1",                      # the key you press in the browser to pick this tool
        "slug": "resolve-wallet",        # used in the web URL: /api/run/resolve-wallet/<address>
        "name": "Resolve wallet",
        "description": "proxy wallet <-> signer (EOA) owners",
        "run_one": resolve_wallets.print_resolution,  # prints the result for ONE address
    },
    {
        "key": "2",
        "slug": "check-wallet",
        "name": "Check wallet",
        "description": "profile, cash balances, open positions",
        "run_one": check_wallet.inspect_polymarket_wallet,
    },
]
