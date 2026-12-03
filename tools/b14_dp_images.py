"""Listing images + pins for the 2027 Digital Planner (batch 14): pages shown on a generic tablet drawn in CSS.
Usage: python3 b14_dp_images.py <pages_dir> <scenes_out> <images_out>
pages_dir holds p-NNN.png rendered from the Sunday-start PDF (pdftoppm -r 150)."""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright

PG, SC, IM = (pathlib.Path(a) for a in sys.argv[1:4])
SLUG = "2027-digital-planner"
(SC / SLUG).mkdir(parents=True, exist_ok=True); (IM / SLUG).mkdir(parents=True, exist_ok=True)
INK, SAGE, CLAY, SAND, BG = "#2b2f2a", "#6f8a6b", "#c47a53", "#ebe3d4", "#efe7da"


def img(n):
    return "data:image/png;base64," + base64.b64encode((PG / f"p-{n:03d}.png").read_bytes()).decode()


# page numbers in the Sunday-start PDF
COVER, INDEX, YEAR, GOALS, JAN, JANG, JANH, JANB, WEEK2, DAY = 1, 2, 3, 4, 8, 9, 10, 11, 57, 113
MAR = 8 + 2 * 4; READ, NOTES, STK1, STK2, STK4 = 474, 482, 499, 500, 502

CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: Poppins, sans-serif; color: {INK}; background: {BG}; position: relative; overflow: hidden; }}
.bg {{ position: absolute; inset: 0; background: radial-gradient(rgba(0,0,0,.05) 1.6px, transparent 2px) 0 0 / 34px 34px, radial-gradient(ellipse at 30% 20%, #f8f3ea, {BG} 70%); }}
.tab {{ position: absolute; background: #1d1f1d; border-radius: 4.2%/5.6%; padding: 2.6%; box-shadow: 0 50px 90px -30px rgba(40,30,20,.55), 0 10px 25px -10px rgba(40,30,20,.4), inset 0 0 0 2px #3a3d3a; }}
.tab img {{ display: block; width: 100%; border-radius: 1.2%/1.6%; }}
.tab::after {{ content: ""; position: absolute; left: 1.2%; top: 50%; width: .7%; aspect-ratio: 1; border-radius: 50%; background: #3c403c; transform: translateY(-50%); }}
.pen {{ position: absolute; height: 22px; border-radius: 11px; background: linear-gradient(#ffffff, #dcd8d0); box-shadow: 0 12px 20px -8px rgba(0,0,0,.4); }}
.pen::after {{ content: ""; position: absolute; right: -34px; top: 1px; border-left: 36px solid #cfcac0; border-top: 10px solid transparent; border-bottom: 10px solid transparent; }}
.k {{ font-size: 30px; letter-spacing: .3em; color: {CLAY}; font-weight: 600; }}
h1 {{ font-family: Lora, serif; font-weight: 700; line-height: 1; }}
.chips {{ display: flex; gap: 14px; flex-wrap: wrap; justify-content: center; }}
.chips span {{ background: #fff; border: 2px solid {INK}; border-radius: 99px; font-weight: 600; padding: 10px 24px; font-size: 26px; }}
.chips span.d {{ background: {INK}; color: #fff; }}
.seal {{ position: absolute; border-radius: 50%; background: {CLAY}; color: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; box-shadow: 0 20px 40px -15px rgba(0,0,0,.45); transform: rotate(-8deg); }}
.seal b {{ font-family: Lora, serif; font-size: 2.2em; line-height: 1; }}
.seal span {{ font-size: .62em; letter-spacing: .18em; font-weight: 600; margin-top: 4px; }}
.panel {{ position: absolute; background: #fff; border-radius: 30px; box-shadow: 0 30px 70px -40px rgba(0,0,0,.35); }}
ul.t {{ list-style: none; }} ul.t li {{ font-size: 34px; line-height: 1.3; padding: 13px 0 13px 68px; position: relative; border-bottom: 2px dashed rgba(0,0,0,.08); }}
ul.t li::before {{ content: ""; position: absolute; left: 0; top: 19px; width: 42px; height: 42px; border-radius: 50%; background: {SAGE}; }}
ul.t li::after {{ content: ""; position: absolute; left: 14px; top: 27px; width: 11px; height: 20px; border: solid #fff; border-width: 0 5px 5px 0; transform: rotate(45deg); }}
.call {{ position: absolute; background: {INK}; color: #fff; font-size: 30px; font-weight: 600; padding: 14px 26px; border-radius: 16px; box-shadow: 0 16px 30px -12px rgba(0,0,0,.45); }}
.ring {{ position: absolute; border: 6px solid {CLAY}; border-radius: 50%; }}
.brand {{ position: absolute; font-family: Lora, serif; font-size: 30px; font-weight: 700; color: {INK}; opacity: .75; }}
"""


def tab(n, x, y, w, rot=0, z=1):
    return f'<div class="tab" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}"><img src="{img(n)}"></div>'


def seal(x, y, d, big, small):
    return f'<div class="seal" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;font-size:{d / 6:.0f}px;z-index:20"><b>{big}</b><span>{small}</span></div>'


def shot(pg, W, H, body, path):
    pg.set_viewport_size({"width": W, "height": H})
    pg.set_content(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="width:{W}px;height:{H}px"><div class="bg"></div>{body}</body></html>')
    pg.wait_for_timeout(250); pg.screenshot(path=str(path))


CH = '<div class="chips"><span class="d">GoodNotes</span><span>Notability</span><span>Hyperlinked</span><span>Sun + Mon start</span></div>'

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page()
    # Etsy hero 2000x1600 (text inside the centre square x 200-1800)
    hero = (f'<div style="position:absolute;left:0;right:0;top:80px;text-align:center"><div class="k">HYPERLINKED · 500+ PAGES</div>'
            f'<h1 style="font-size:120px;margin-top:16px">2027 Digital Planner</h1><div style="margin-top:26px">{CH}</div></div>'
            + tab(DAY, 960, 560, 840, 4, 1) + tab(JAN, 200, 470, 1080, -3, 2)
            + '<div class="pen" style="left:1050px;top:1470px;width:560px;transform:rotate(-14deg);z-index:5"></div>'
            + seal(1580, 420, 250, "365", "DAILY PAGES")
            + '<div class="brand" style="left:200px;top:1500px">Purl &amp; Paper</div>')
    shot(pg, 2000, 1600, hero, SC / SLUG / "etsy-hero.png")
    # Pin A 1000x1500
    pa = (f'<div style="position:absolute;left:0;right:0;top:70px;text-align:center"><div class="k" style="font-size:24px">HYPERLINKED · GOODNOTES</div>'
          f'<h1 style="font-size:96px;margin-top:12px">2027 Digital<br>Planner</h1><div style="font-size:30px;margin-top:16px">Tap any date. Plan the whole year.</div></div>'
          + tab(YEAR, 70, 520, 860, -3, 1) + tab(DAY, 150, 960, 780, 3, 2)
          + seal(700, 400, 230, "500+", "PAGES"))
    shot(pg, 1000, 1500, pa, SC / SLUG / "pin-a.png")
    # Pin B
    pb = (tab(JAN, 60, 70, 880, -4, 1) + tab(WEEK2, 70, 500, 640, 5, 2) + tab(STK1, 350, 720, 600, -3, 3)
          + f'<div style="position:absolute;left:0;right:0;top:1300px;text-align:center;z-index:9"><h1 style="font-size:72px">Digital Planner 2027</h1>'
          f'<div style="font-size:28px;margin-top:10px">Monthly · weekly · daily · habit · budget · stickers</div></div>' + seal(760, 40, 200, "137", "STICKERS"))
    shot(pg, 1000, 1500, pb, SC / SLUG / "pin-b.png")
    # 2 features
    bullets = ["502 hyperlinked pages, landscape", "12 months: calendar, goals, habits, budget", "53 weekly spreads + 365 dated daily pages",
               "Year at a glance, goals, vision, year in pixels", "Reading, meals, fitness, savings, travel, projects, contacts", "16 note pages: lined, dot, grid, blank", "137 stickers on 4 sheets + transparent PNGs",
               "Sunday-start and Monday-start versions", "Works in GoodNotes, Notability, Noteshelf, Xodo"]
    f2 = (f'<div class="panel" style="left:90px;top:90px;width:1000px;bottom:90px;padding:50px 64px"><h1 style="font-size:70px;margin-bottom:24px">What\'s inside</h1>'
          f'<ul class="t">{"".join(f"<li>{x}</li>" for x in bullets)}</ul></div>'
          + tab(JANH, 1180, 80, 690, 3, 1) + tab(JANB, 1160, 560, 690, -3, 2) + tab(STK2, 1190, 1040, 660, 2, 3))
    shot(pg, 2000, 1600, f2, IM / SLUG / "2-features.png")
    # 3 detail: links
    f3 = (f'<div style="position:absolute;left:0;right:0;top:70px;text-align:center"><h1 style="font-size:84px">Every date is a link</h1>'
          f'<div style="font-size:36px;margin-top:14px">Month tabs, week strips and dates jump straight to the page you need</div></div>'
          + tab(JAN, 230, 300, 1540, 0, 1)
          + '<div class="ring" style="left:779px;top:782px;width:120px;height:120px;z-index:5"></div><div class="call" style="left:690px;top:680px;z-index:6">Tap a date → its day</div>'
          + '<div class="ring" style="left:1635px;top:399px;width:110px;height:110px;z-index:5"></div><div class="call" style="left:1240px;top:250px;z-index:6">Month tabs on every page</div>'
          + '<div class="ring" style="left:301px;top:655px;width:90px;height:170px;z-index:5"></div><div class="call" style="left:120px;top:860px;z-index:6">Tap a week → weekly spread</div>')
    shot(pg, 2000, 1600, f3, IM / SLUG / "3-detail.png")
    # 4 detail: daily + weekly
    f4 = (f'<div style="position:absolute;left:0;right:0;top:70px;text-align:center"><h1 style="font-size:84px">Weekly + daily, all dated</h1>'
          f'<div style="font-size:36px;margin-top:14px">53 weekly spreads and a page for every day of 2027</div></div>'
          + tab(WEEK2, 120, 360, 1040, -3, 1) + tab(DAY, 860, 640, 1040, 3, 2)
          + '<div class="pen" style="left:200px;top:1440px;width:520px;transform:rotate(8deg);z-index:5"></div>')
    shot(pg, 2000, 1600, f4, IM / SLUG / "4-detail.png")
    # 5 how it works
    steps = [("1", "Download", "Get the PDF right after you buy: Sunday or Monday start."), ("2", "Import", "Open it in GoodNotes, Notability, Noteshelf, Xodo or Samsung Notes."),
             ("3", "Tap + write", "Jump with the tabs and links, write with your stylus, add stickers.")]
    st = "".join(f'<div style="background:#fff;border-radius:30px;padding:70px 46px 80px;text-align:center;box-shadow:0 30px 70px -40px rgba(0,0,0,.4)"><b style="display:grid;place-items:center;width:110px;height:110px;margin:0 auto 30px;border-radius:50%;background:{CLAY};color:#fff;font-size:56px;font-family:Lora">{a}</b>'
                 f'<h3 style="font-family:Lora;font-size:56px;margin-bottom:14px">{bb}</h3><p style="font-size:36px;color:#5b6478;line-height:1.35">{c}</p></div>' for a, bb, c in steps)
    f5 = (f'<h1 style="position:absolute;left:0;right:0;top:150px;text-align:center;font-size:76px">How it works</h1>'
          f'<div style="position:absolute;left:110px;right:110px;top:400px;display:grid;grid-template-columns:repeat(3,1fr);gap:50px">{st}</div>'
          f'<p style="position:absolute;left:0;right:0;bottom:180px;text-align:center;font-size:36px;color:#5b6478">Digital download · nothing is shipped · works on iPad, Android tablets and computers</p>')
    shot(pg, 2000, 1600, f5, IM / SLUG / "5-how-it-works.png")
    b.close()
print("ok")
