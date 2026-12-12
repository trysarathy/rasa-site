"""Screenshots of the real Rasa app (the web preview in app-preview/) for 'shot' slides.

usage: python3 tools/app_shots.py shots.json
shots.json = [{"query": "kopi", "dish": "Kopi", "mods": ["O (no milk)", "Kosong (no sugar)"], "out": "assets/app/kopi.png"}, ...]
"dish" is the exact name shown in search results; "mods" are the chip labels without the +/- number.
Leave "mods" empty for the dish as most people order it.
"""
import json, re, subprocess, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PROFILE = {"goal": "lose", "sex": "female", "age": 24, "heightCm": 160, "weightKg": 62, "targetKg": 56,
           "cuisines": ["sg", "my"], "eatOut": "daily", "units": "metric"}

srv = subprocess.Popen([sys.executable, "-m", "http.server", "8766"], cwd=ROOT / "app-preview",
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=3)
        pg.goto("http://localhost:8766/")
        pg.evaluate("p=>{localStorage.setItem('rasa.profile',JSON.stringify(p));localStorage.setItem('rasa.logs','[]')}", PROFILE)
        pg.reload(); pg.wait_for_timeout(2000)
        if pg.get_by_text("Try the free preview").count():
            pg.get_by_text("Try the free preview").click(); pg.wait_for_timeout(800)
        for s in json.load(open(sys.argv[1])):
            pg.get_by_text("+ Log food").click(); pg.wait_for_timeout(400)
            pg.get_by_placeholder(re.compile("^Search")).fill(s["query"]); pg.wait_for_timeout(400)
            pg.get_by_text(s["dish"], exact=True).first.click(); pg.wait_for_timeout(400)
            for m in s.get("mods", []):
                pg.get_by_text(re.compile("^" + re.escape(m))).first.click(); pg.wait_for_timeout(200)
            out = Path(s["out"]) if s["out"].startswith("/") else ROOT / s["out"]; out.parent.mkdir(parents=True, exist_ok=True)
            pg.screenshot(path=str(out))
            print("saved", s["out"], "|", pg.inner_text("body").split("\n")[3:6])
            pg.get_by_text("‹ Back").click(); pg.wait_for_timeout(300)
            pg.get_by_text("Cancel").click(); pg.wait_for_timeout(300)
        b.close()
finally:
    srv.terminate()
