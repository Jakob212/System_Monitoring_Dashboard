import os
from pathlib import Path
from typing import Any, Dict, Optional

import requests
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

from .metrics import get_system_metrics

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

LINUX_METRICS_URL = os.getenv("LINUX_METRICS_URL", "http://localhost:8001/api/metrics")

app = FastAPI(title="System Monitor Dashboard (Windows + Linux)", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", response_class=HTMLResponse)
async def root():
    index_file = STATIC_DIR / "index.html"
    return index_file.read_text(encoding="utf-8")


def fetch_linux_metrics() -> Optional[Dict[str, Any]]:
    try:
        resp = requests.get(LINUX_METRICS_URL, timeout=0.7)
        resp.raise_for_status()
        return resp.json()
    except Exception:
        return None


@app.get("/api/windows")
async def windows_only():
    return get_system_metrics()


@app.get("/api/linux")
async def linux_only():
    linux = fetch_linux_metrics()
    return {"available": linux is not None, "metrics": linux}


@app.get("/api/metrics")
async def combined_metrics():
    """
    Combined endpoint for the frontend:
    {
      "windows": {...},
      "linux": {...} or null
    }
    """
    windows = get_system_metrics()
    linux = fetch_linux_metrics()
    return {"windows": windows, "linux": linux}
