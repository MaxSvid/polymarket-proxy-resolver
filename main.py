# Starts the app: creates it, adds the static files and the routes.
# The real work lives in the app/ folder: routes.py (pages and API) and tools.py.
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes import router

# The automatic /docs and /openapi.json pages are switched off.
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "app" / "static"), name="static")
app.include_router(router)
