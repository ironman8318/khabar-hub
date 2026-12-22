"""Opens every page like a reader on a small phone and fails if something is broken. Also saves pictures to look at.

Run after "python3 assemble.py && node pages.mjs":
    python3 tools/check_pages.py [folder for pictures]
"""
import json
import re
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent.parent
SITE = ROOT / "_site"
HUB = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))["url"]
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(SITE)))
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}/"
paths = [u[len(HUB):] for u in re.findall(r"<loc>(.*?)</loc>", (SITE / "sitemap.xml").read_text(encoding="utf-8"))]
bad = []


def look(page, where, name=None):
    width, headings = page.evaluate("[document.documentElement.scrollWidth, document.querySelectorAll('h1').length]")
    if width > page.viewport_size["width"]:
        bad.append(f"{where}: scrolls sideways ({width}px)")
    if headings != 1:
        bad.append(f"{where}: {headings} main headings")
    if SHOTS and name:
        page.screenshot(path=SHOTS / f"{name}.png", full_page=True)


if SHOTS:
    SHOTS.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    phone = browser.new_context(viewport={"width": 360, "height": 800})
    # Only our own files: fonts and the visitor counter are not needed to check the pages.
    phone.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
    page = phone.new_page()
    page.on("pageerror", lambda e: bad.append(f"{page.url}: {e}"))
    for path in paths:
        page.goto(base + path)
        page.wait_for_timeout(150)
        look(page, path or "front page", path.strip("/").replace("/", "_") or "front")
        # The sections inside each news site.
        for key in page.evaluate("Object.keys(window.SITE?.sections || {})"):
            page.goto(f"{base}{path}#{key}")
            page.wait_for_timeout(60)
            look(page, f"{path}#{key}")
    if SHOTS:
        wide = browser.new_context(viewport={"width": 1200, "height": 900}, color_scheme="dark")
        wide.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
        page = wide.new_page()
        for path in [x for x in paths if x.count("/") < 2]:
            page.goto(base + path)
            page.wait_for_timeout(1300)
            page.screenshot(path=SHOTS / f"desktop_dark_{path.strip('/') or 'front'}.png")
    browser.close()
if bad:
    sys.exit("\n".join(bad))
print(f"{len(paths)} pages OK on a small phone")
