"""Capture real screenshots of the running dashboard into docs/screenshots/.

1. python -m streamlit run app.py --server.port 8501      (in another terminal)
2. pip install playwright && playwright install chromium
3. python tools/capture_screenshots.py [base_url]
"""
from __future__ import annotations

import sys
from pathlib import Path
from urllib.parse import quote

from playwright.sync_api import sync_playwright

OUT = Path(__file__).resolve().parents[1] / "docs" / "screenshots"
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8501"
SHOTS = [
    ("dashboard.png", "Dashboard", "light"), ("light-mode.png", "Dashboard", "light"), ("dark-mode.png", "Dashboard", "dark"),
    ("analytics.png", "Analytics", "light"), ("analytics-dark.png", "Analytics", "dark"), ("explorer.png", "Problem explorer", "light"),
    ("architecture.png", "Architecture", "dark"), ("data-quality.png", "Data quality", "light"),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for name, page_name, theme in SHOTS:
            ctx = browser.new_context(viewport={"width": 1500, "height": 960}, device_scale_factor=1.5)
            page = ctx.new_page()
            page.goto(f"{BASE}/?page={quote(page_name)}&theme={theme}", wait_until="networkidle")
            page.wait_for_timeout(3500)
            if page.locator('[data-testid="stException"]').count():
                raise SystemExit(f"Streamlit exception on {page_name}")
            page.screenshot(path=str(OUT / name))
            print("saved", name)
            ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
