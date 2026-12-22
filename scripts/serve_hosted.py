"""Build the Yahoo panel if needed, then serve the simulator UI and API.

Used by the hosted app. Local development can keep using `alphasim serve`.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
DATASET = "yfinance_nse"


def _prepare() -> None:
    os.environ.setdefault("ALPHASIM_HOME", str(ROOT))
    sys.path.insert(0, str(BACKEND))
    current = ROOT / "data" / "panels" / DATASET / "CURRENT"
    if current.exists():
        return
    from alphasim.cli import main

    print(f"Building {DATASET} panels", flush=True)
    main(["data", "build", "--dataset", DATASET])


def main() -> None:
    _prepare()
    dist = ROOT / "frontend" / "dist" / "index.html"
    if not dist.exists():
        raise SystemExit("frontend/dist is missing. Run the frontend build first.")
    import uvicorn

    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8710"))
    uvicorn.run("alphasim.api.app:app", host=host, port=port)


if __name__ == "__main__":
    main()
