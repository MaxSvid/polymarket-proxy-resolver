import contextlib
import io
import threading
from pathlib import Path

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.scripts import check_wallet
from app.tools import TOOLS

router = APIRouter()

# The tools print with print(), and stdout is shared by the whole process,
# so only one tool may run at a time or two users' output would mix.
print_lock = threading.Lock()


@router.get("/")
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")


@router.get("/api/tools")
def list_tools():
    # Send the names only; the functions can't be sent as JSON.
    return [{k: t[k] for k in ("key", "slug", "name", "description")} for t in TOOLS]


@router.get("/api/run/{slug}/{address}")
def run_tool(slug: str, address: str):
    tool = next((t for t in TOOLS if t["slug"] == slug), None)
    if tool is None:
        raise HTTPException(404, "Unknown tool")
    if not check_wallet.is_valid_address(address):
        raise HTTPException(400, "Invalid address. Expected 0x followed by 40 hex characters.")

    # The tool's function prints its result, so catch what it prints
    # into a string instead of showing it on screen.
    output = io.StringIO()
    try:
        with print_lock, contextlib.redirect_stdout(output):
            tool["run_one"](address.strip())
    except Exception as e:
        raise HTTPException(502, f"Could not load wallet data: {e}")
    return {"tool": tool["name"], "address": address, "output": output.getvalue()}
