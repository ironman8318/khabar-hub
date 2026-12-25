"""Draws the picture shown when a link is shared (one per site) and the browser tab icon.

Run it after changing a site's name, headline or drawing, or the brand name in site.json:
    pip install playwright && playwright install chromium && python tools/share_images.py
"""
import base64
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent.parent
OUT = ROOT / "sites/shared/site/share"
HUB = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))["name"]
FACE = '@font-face{{font-family:"{}";font-weight:{};src:url(data:font/woff2;base64,{})}}'
FONTS = "".join(FACE.format(name, weight, base64.b64encode((ROOT / "tools/fonts" / file).read_bytes()).decode()) for name, weight, file in
                (("Baloo 2", 800, "baloo-2-latin-800-normal.woff2"), ("Mukta", 700, "mukta-latin-700-normal.woff2")))
PAGE = """<!doctype html><meta charset="utf-8"><style>{fonts}
*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;background:{ground};color:{deep};display:grid;grid-template-columns:660px 1fr;gap:20px;padding:56px 0 0 64px;overflow:hidden;font-family:"Baloo 2",sans-serif;font-weight:800}}
.n{{font-size:44px;line-height:1.1}}h1{{font-size:{size}px;line-height:1.04;margin-top:26px;text-wrap:balance}}.b{{position:absolute;left:64px;bottom:44px;font:700 30px Mukta,sans-serif}}
.a{{align-self:end;padding-right:30px}}.a svg{{display:block;width:100%}}</style><div><p class="n">{name}</p><h1>{h1}</h1></div><div class="a">{art}</div><p class="b">{foot}</p>"""


def site(folder):
    s = (ROOT / f"sites/{folder}/site/index.html").read_text(encoding="utf-8")
    home = (ROOT / "sites/home/site/index.html").read_text(encoding="utf-8")
    if folder == "home":
        return "#ffb61e", "#2a0f2e", HUB, "Only the news that affects you", re.search(r'(<svg viewBox="0 0 440 300".*?</svg>)', s, re.S)[1]
    if folder == "money-rules":
        return "#ffb61e", "#2a0f2e", "My money rules", "Tax, PF, UPI and card changes that affect you", re.search(r'href="./money/"[^>]*>(<svg.*?</svg>)', home, re.S)[1].replace("#ffb61e", "#fff3d6")  # the icon's yellow would vanish on this ground
    if folder == "my":
        return "#ffb61e", "#2a0f2e", "My feed", "Everything you picked, in one place", re.search(r'(<svg viewBox="0 0 440 300".*?</svg>)', home, re.S)[1]
    text = lambda key: re.search(rf"{key}:(['\"])(.*?)\1", s)[2]
    return re.search(r"--ground:(#\w+)", s)[1], re.search(r"--deep:(#\w+)", s)[1], text("name"), text("h1"), re.search(r"\nart:`(.*?)`", s, re.S)[1]


OUT.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1200, "height": 630})
    for entry in json.loads((ROOT / "sites.json").read_text(encoding="utf-8")):
        if entry.get("assets"):
            continue
        ground, deep, name, h1, art = site(entry["folder"])
        page.set_content(PAGE.format(fonts=FONTS, ground=ground, deep=deep, name=name, h1=h1, art=art, size=84 if len(h1) < 34 else 72, foot="" if entry["path"] == "" else HUB))
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(1500)  # lets the drawing finish its entrance
        page.screenshot(path=OUT / f"{entry['path'] or 'home'}.png")
    icon = browser.new_page(viewport={"width": 192, "height": 192})
    icon.set_content('<body style="margin:0"><svg viewBox="0 0 96 96" width="192" height="192"><rect width="96" height="96" rx="22" fill="#ffb61e"/><rect x="18" y="16" width="48" height="60" rx="5" fill="#fff"/><path d="M26 28h32" stroke="#2a0f2e" stroke-width="7"/><path d="M26 42h32M26 64h16" stroke="#c9b3cd" stroke-width="5"/><rect x="22" y="48" width="40" height="11" rx="3" fill="#cf1f3c"/><circle cx="60" cy="58" r="17" fill="#ffffff66" stroke="#2a0f2e" stroke-width="7"/><path d="M73 71l12 13" stroke="#2a0f2e" stroke-width="10" stroke-linecap="round"/></svg>')
    icon.screenshot(path=OUT.parent / "icon.png", omit_background=True)
    browser.close()
