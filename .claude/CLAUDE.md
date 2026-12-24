# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A small FastAPI web app that runs Polymarket wallet scripts in the browser. The page looks like a terminal: pick a tool, paste a wallet address, read the printed result. Python >=3.13 (`pyproject.toml`, managed with `uv`). Only dependencies: `fastapi[standard]` and `requests`. Keep it that way: no Pydantic models, Jinja2, JS/CSS frameworks.

Domain concept: a Polymarket account has a **Signer (EOA)** that holds nothing and an **Account Wallet** (Proxy / Deposit / Safe contract on Polygon) that holds funds and positions. See `README.md` and `docs/`.

## Run

- Local: `uv run fastapi dev` → http://127.0.0.1:8000 (finds `main.py` by itself)
- A script alone: `uv run python -m app.scripts.check_wallet [address]` or `uv run python -m app.scripts.resolve_wallets`

No test suite or linter. Scripts make live network calls.

## Structure

```
main.py          starts the app only: creates it, adds static files and routes
app/
  routes.py      GET /, GET /api/tools, GET /api/run/{slug}/{address}
  tools.py       the TOOLS list (one entry per tool)
  scripts/       the user's original wallet scripts (check_wallet.py, resolve_wallets.py)
  static/        index.html (whole page: HTML + CSS + JS), logo.svg, favicon.svg
pyproject.toml   dependencies (fastapi[standard], requests)
Dockerfile       leftover from the Fly.io plan; not needed for FastAPI Cloud
```

## Architecture

- `app/scripts/`: the user's original scripts. Do not change their logic or their own `main()` unasked. Each has a function that PRINTS the result for one address (`inspect_polymarket_wallet`, `print_resolution`).
- `app/tools.py`: the `TOOLS` list. Each entry has `key`, `slug`, `name`, `description`, `run_one`.
- `main.py` (repo root): only starts the app (no logic). Routes are in `app/routes.py`.
- `app/routes.py`: the run endpoint calls the tool's `run_one` and captures its `print()` output with `redirect_stdout` under a lock (stdout is process-wide, so scans run one at a time).
- No login: the app is open to anyone who can reach it. `/docs` and openapi are disabled (in `main.py`).
- `app/static/index.html`: the whole page. Colours from the PolyPings design tokens; all dynamic text goes in via `textContent`.

## Add a tool

Write a script in `app/scripts/` with a function that prints the result for one address, then add one entry to `TOOLS` in `app/tools.py`. It appears on the web page automatically (menu line, number key, `/api/run/<slug>/<address>`) and its printed text is shown as is. For labelled rows, add a parser for its slug to `PARSERS` in `app/static/index.html`; the page reads the lines the script prints, so changing a script's print format means updating its parser.

External services: Gamma API (`public-profile`), Data API (`/v2/positions`), Polygon JSON-RPC (`POLYGON_RPCS` fallback list, duplicated in both scripts: change both).

## Known tech debt

- `get_positions` fetches every page sequentially: a wallet with ~8,000 open rows (e.g. `0x…dEaD`) takes ~30s, slow for the browser and near typical proxy timeouts.
- `extract_position_values` looks for `size`/`shares`/`balance`, but Data API v2 rows use `current_size`, so shares always show 0.00 (values are fine, via `current_value`).
- The print lock means one scan at a time per server.
