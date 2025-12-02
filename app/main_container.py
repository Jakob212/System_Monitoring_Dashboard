from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from .metrics import get_system_metrics

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="System Monitor - Linux", version="1.0.0")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/", response_class=HTMLResponse)
async def root():
    index_file = STATIC_DIR / "index.html"
    return index_file.read_text(encoding="utf-8")

@app.get("/api/metrics")
async def linux_metrics():
    """Return metrics for the Linux environment (inside Docker/WSL)."""
    return get_system_metrics()
