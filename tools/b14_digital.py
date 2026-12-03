"""2027 Digital Planner (batch 14, lane b): hyperlinked landscape PDF for GoodNotes, Notability, Noteshelf, Xodo, Samsung Notes etc.
Sunday-start and Monday-start versions. ~500 pages: cover, index + how to use, year at a glance (every date links to its day), 2027 goals,
word of the year + vision, year in pixels, birthdays, per month (calendar with linked dates + week links, goals & review, habit tracker, budget),
53 linked weekly spreads, 365 dated daily pages (prev/next day, week, month links), 8 life pages (reading, meals, fitness, savings, brain dump,
projects, travel, contacts), notes hub with 16 note pages (lined, dot, grid, blank), 4 sticker sheet pages.
Every page has the month tab bar + Year / Goals / Habits / Notes tabs. All artwork drawn here (CSS/SVG).
Usage: python3 b14_digital.py <out_dir>   (writes 2027-digital-planner-Sunday-Start.pdf + -Monday-Start.pdf)"""
import calendar, datetime as dt, sys, pathlib
sys.path.insert(0, ".")
import render
from b14_stickers import sticker_pages

render.SIZES["ipad"] = ("983px", "737px", "iPad")
Y = 2027
MON = list(calendar.month_name)[1:]
MAB = [m[:3].upper() for m in MON]
INK, SAGE, CLAY, SAND, PAPER, LINE, MUTE, BLUSH = "#2b2f2a", "#6f8a6b", "#c47a53", "#ebe3d4", "#faf7f1", "#ded6c7", "#9a9284", "#e9c9bb"
TABC = ["#c9d6e3", "#e9c9cf", "#d8e2c6", "#f1dcc0", "#cfe0d6", "#f0d0b8", "#d6d0e6", "#f2e2b6", "#e3c9b6", "#c9dcd2", "#d9c3c3", "#cbd5dc"]

CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 983px; overflow: hidden; }}
body {{ font-family: Poppins, sans-serif; color: {INK}; }}
a {{ color: inherit; text-decoration: none; }}
.page {{ width: 983px; height: 737px; position: relative; overflow: hidden; page-break-after: always; background: {PAPER}; contain: strict; }}
.serif {{ font-family: Lora, serif; }}
.tabs {{ position: absolute; right: 0; top: 18px; width: 54px; display: flex; flex-direction: column; gap: 2px; }}
.tabs a {{ display: block; height: 38px; border-radius: 9px 0 0 9px; font-size: 9.5px; font-weight: 600; letter-spacing: .08em; text-align: center; line-height: 38px; color: {INK}; }}
.tabs a.on {{ background: {INK} !important; color: #fff; margin-left: -6px; }}
.tabs a.x {{ background: {SAND}; font-size: 8px; letter-spacing: .04em; }}
.hd {{ position: absolute; left: 36px; right: 78px; top: 26px; height: 58px; display: flex; align-items: flex-end; justify-content: space-between; border-bottom: 1.5px solid {INK}; padding-bottom: 8px; }}
.hd .k {{ font-size: 9px; letter-spacing: .26em; color: {CLAY}; font-weight: 600; margin-bottom: 3px; }}
.hd .t {{ font-family: Lora, serif; font-weight: 700; font-size: 30px; line-height: 1; }}
.nav {{ display: flex; gap: 6px; align-items: center; }}
.nav a {{ font-size: 9px; font-weight: 600; letter-spacing: .1em; padding: 5px 10px; border-radius: 99px; background: {SAND}; }}
.nav a.ar {{ background: {INK}; color: #fff; padding: 5px 9px; }}
.bd {{ position: absolute; left: 36px; right: 78px; top: 100px; bottom: 26px; }}
.lab {{ font-size: 8.5px; letter-spacing: .18em; color: {SAGE}; font-weight: 600; }}
.box {{ border: 1px solid {LINE}; border-radius: 10px; background: #fff; padding: 9px 12px; }}
.ln {{ border-bottom: 1px solid {LINE}; }}
.chk {{ width: 10px; height: 10px; border: 1.3px solid {SAGE}; border-radius: 3px; flex: none; display: inline-block; }}
.row {{ display: flex; align-items: center; gap: 8px; border-bottom: 1px solid {LINE}; }}
table {{ border-collapse: collapse; width: 100%; table-layout: fixed; }}
td, th {{ border: 1px solid {LINE}; font-size: 9px; padding: 2px 5px; text-align: left; vertical-align: top; }}
th {{ background: {SAND}; font-size: 8px; letter-spacing: .12em; font-weight: 600; vertical-align: middle; color: {INK}; }}
.cal td {{ height: 92px; padding: 0; position: relative; background: #fff; }}
.cal td a.n {{ position: absolute; left: 0; top: 0; padding: 5px 7px; font-weight: 700; font-size: 12px; }}
.cal td.off {{ background: #f3efe7; }}
.cal td.off span {{ position: absolute; left: 7px; top: 5px; font-size: 11px; color: #c8bfae; }}
.cal th {{ text-align: center; }}
.cal td.wk {{ background: {SAND}; width: 30px; }}
.cal td.wk a {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; writing-mode: vertical-rl; transform: rotate(180deg); font-size: 8px; letter-spacing: .14em; font-weight: 600; color: {SAGE}; }}
.mini {{ font-size: 8px; text-align: center; }}
.mini td, .mini th {{ border: 0; padding: 3.5px 0; text-align: center; font-size: 10px; }}
.mini th {{ background: none; color: {CLAY}; font-size: 8px; }}
.mini a {{ display: block; }}
.dots {{ position: absolute; inset: 0; }}
*:not(.rnd) {{ border-radius: 0 !important; }}
.tabs a {{ border-left: 3px solid rgba(0,0,0,.08); }}
"""

SUN = None  # set per build: True = Sunday start


def tabs(active=None):
    out = ['<div class="tabs">']
    out.append(f'<a href="#year" class="x{" on" if active == "year" else ""}">2027</a>')
    for i, m in enumerate(MAB):
        out.append(f'<a href="#m{i + 1}" style="background:{TABC[i]}" class="{"on" if active == i + 1 else ""}">{m}</a>')
    for k, lab in (("goals", "GOALS"), ("habits", "HABIT"), ("notes", "NOTES")):
        out.append(f'<a href="#{k}" class="x{" on" if active == k else ""}">{lab}</a>')
    out.append("</div>")
    return "".join(out)


def head(t, k, nav=""):
    return f'<div class="hd"><div><div class="k">{k}</div><div class="t">{t}</div></div><div class="nav">{nav}</div></div>'


def page(pid, body, active=None):
    return f'<div class="page" id="{pid}">{body}{tabs(active)}</div>'


def did(d): return f"d{d:%m%d}"


def weeks():
    first = dt.date(Y, 1, 1)
    start = first - dt.timedelta(days=(first.weekday() + 1) % 7 if SUN else first.weekday())
    out = []
    while start <= dt.date(Y, 12, 31):
        out.append(start); start += dt.timedelta(days=7)
    return out


def week_of(d):
    for i, s in enumerate(WEEKS):
        if s <= d < s + dt.timedelta(days=7): return i + 1


def dnames(short=True):
    n = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    if SUN: n = n[-1:] + n[:-1]
    return [x.upper() if short else x for x in n]


def lines(n, h=24, extra=""):
    return "".join(f'<div class="ln" style="height:{h}px{extra}"></div>' for _ in range(n))


def checks(n, h=24):
    return "".join(f'<div class="row" style="height:{h}px"><span class="chk"></span></div>' for _ in range(n))


def dotgrid(w, h, step=19, col="#cfc6b5", r=0.9):
    return (f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0"><defs><pattern id="dp{step}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<circle cx="{step / 2}" cy="{step / 2}" r="{r}" fill="{col}"/></pattern></defs><rect width="{w}" height="{h}" fill="url(#dp{step})"/></svg>')


def gridlines(w, h, step=19, col="#e6dfd2"):
    return (f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0"><defs><pattern id="gp{step}" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<path d="M{step} 0 V{step} H0" fill="none" stroke="{col}" stroke-width="1"/></pattern></defs><rect width="{w}" height="{h}" fill="url(#gp{step})"/></svg>')


def month_grid(m):
    cal = calendar.Calendar(6 if SUN else 0).monthdatescalendar(Y, m)
    return cal


# ---------------- pages ----------------
def cover():
    sprig = "".join(f'<ellipse cx="{40 + i * 26}" cy="{-12 if i % 2 else 12}" rx="15" ry="6.5" fill="{SAGE}" opacity="{.55 + i * .06:.2f}" transform="rotate({-30 if i % 2 else 30} {40 + i * 26} {-12 if i % 2 else 12})"/>' for i in range(7))
    arch = (f'<svg width="420" height="520" viewBox="0 0 420 520" style="position:absolute;left:520px;top:110px">'
            f'<path d="M20 520 V210 A190 190 0 0 1 400 210 V520 Z" fill="{SAND}"/><path d="M60 520 V220 A150 150 0 0 1 360 220 V520 Z" fill="{BLUSH}" opacity=".7"/>'
            f'<circle cx="210" cy="250" r="70" fill="{CLAY}" opacity=".85"/><path d="M60 420 Q160 330 230 400 T360 380 V520 H60 Z" fill="{SAGE}" opacity=".75"/>'
            f'<path d="M60 460 Q170 400 250 450 T360 440 V520 H60 Z" fill="{INK}" opacity=".85"/></svg>')
    body = (arch + f'<svg width="240" height="60" viewBox="0 -30 240 60" style="position:absolute;left:80px;top:150px"><path d="M10 0 Q120 -6 230 0" stroke="{SAGE}" stroke-width="2" fill="none"/>{sprig}</svg>'
            f'<div style="position:absolute;left:84px;top:220px"><div class="lab" style="color:{CLAY}">DIGITAL PLANNER</div>'
            f'<div class="serif" style="font-size:130px;font-weight:700;line-height:.95;margin-top:10px">2027</div>'
            f'<div class="serif" style="font-size:26px;font-style:italic;margin-top:12px">Plan the year you want.</div>'
            f'<div style="font-size:11px;color:{MUTE};margin-top:18px;letter-spacing:.12em">{"SUNDAY" if SUN else "MONDAY"} START · HYPERLINKED · 500+ PAGES</div>'
            f'<a href="#index" class="rnd" style="display:inline-block;margin-top:34px;background:{INK};color:#fff;font-size:11px;font-weight:600;letter-spacing:.18em;padding:12px 26px;border-radius:99px">OPEN THE PLANNER →</a></div>'
            f'<div style="position:absolute;left:84px;bottom:40px;font-size:9px;letter-spacing:.24em;color:{MUTE}">PURL &amp; PAPER</div>')
    return page("cover", body)


def index_page():
    secs = [("Year at a glance", "#year"), ("2027 goals", "#goals"), ("Word of the year + vision", "#vision"), ("Year in pixels", "#pixels"), ("Birthdays + dates", "#bdays"),
            ("Habit trackers", "#habits"), ("Reading log", "#x-reading"), ("Meal planner", "#x-meals"), ("Fitness log", "#x-fitness"), ("Savings tracker", "#x-savings"),
            ("Brain dump", "#x-brain"), ("Project planner", "#x-project"), ("Travel planner", "#x-travel"), ("Contacts", "#x-contacts"), ("Notes (16 pages)", "#notes"), ("Sticker sheets", "#stickers")]
    months = "".join(f'<a href="#m{i + 1}" style="background:{TABC[i]};border-radius:8px;padding:9px 0;text-align:center;font-weight:600;font-size:11px">{m}</a>' for i, m in enumerate(MON))
    links = "".join(f'<a href="{h}" class="row" style="height:27px;font-size:11px;justify-content:space-between"><span>{t}</span><span style="color:{CLAY}">→</span></a>' for t, h in secs)
    how = [("Import", "Open the PDF in GoodNotes, Notability, Noteshelf, Xodo, Samsung Notes or any PDF app that keeps links."),
           ("Tap to jump", "Tap a month tab, a date, a week strip or any → link. Use the pills at the top right for Year / Month / Week and ← → days."),
           ("Write in pen mode", "Links work in read / hand mode. To duplicate a notes or habit page, use your app's page menu."),
           ("Stickers", "Lasso a sticker on the sticker sheets, copy, and paste it onto any page. PNG stickers are in the ZIP too.")]
    hw = "".join(f'<div style="margin-bottom:12px"><div style="font-weight:600;font-size:11px">{i + 1}. {a}</div><div style="font-size:10px;color:#5d5a52;line-height:1.45;margin-top:2px">{b}</div></div>' for i, (a, b) in enumerate(how))
    body = (head("Index", "2027 DIGITAL PLANNER", '<a href="#cover">COVER</a><a href="#year">YEAR</a>')
            + f'<div class="bd" style="display:grid;grid-template-columns:1.05fr 1fr 1fr;gap:22px">'
              f'<div><div class="lab" style="margin-bottom:8px">MONTHS</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:6px">{months}</div></div>'
              f'<div><div class="lab" style="margin-bottom:4px">SECTIONS</div>{links}</div>'
              f'<div class="box" style="background:{SAND};border:0"><div class="lab" style="margin-bottom:10px">HOW TO USE</div>{hw}</div></div>')
    return page("index", body)


def year_page():
    cells = []
    for m in range(1, 13):
        g = month_grid(m)
        th = "".join(f"<th>{d[0]}</th>" for d in dnames())
        trs = ""
        for wk in g:
            trs += "<tr>" + "".join(f'<td><a href="#{did(d)}">{d.day}</a></td>' if d.month == m else "<td></td>" for d in wk) + "</tr>"
        cells.append(f'<div><a href="#m{m}" class="serif" style="font-weight:700;font-size:14px;display:flex;justify-content:space-between;border-bottom:1.5px solid {TABC[m - 1]};padding-bottom:2px;margin-bottom:2px">{MON[m - 1]}<span style="font-size:9px;color:{CLAY}">→</span></a>'
                     f'<table class="mini"><tr>{th}</tr>{trs}</table></div>')
    body = head("2027 at a glance", "YEAR OVERVIEW · TAP ANY DATE", '<a href="#index">INDEX</a><a href="#goals">GOALS</a>') + f'<div class="bd" style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px 24px">{"".join(cells)}</div>'
    return page("year", body, "year")


def goals_page():
    areas = ["Health + body", "Mind + growth", "Money", "Career + work", "Home", "Family + friends", "Fun + adventure", "Giving back"]
    boxes = "".join(f'<div class="box" style="padding:8px 12px"><div class="lab" style="color:{CLAY}">{a.upper()}</div>{lines(6, 22)}</div>' for a in areas)
    body = (head("2027 goals", "THE YEAR AHEAD", '<a href="#year">YEAR</a><a href="#vision">VISION →</a>')
            + f'<div class="bd" style="display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr 0.9fr;gap:12px">{boxes}'
              f'<div class="box" style="grid-column:span 4;background:{SAND};border:0"><div class="lab">TOP 3 GOALS + FIRST STEP</div>'
              + "".join(f'<div class="row" style="height:27px"><b style="font-family:Lora;color:{CLAY};font-size:14px">{i}</b><span style="flex:1"></span><span style="font-size:8px;color:{MUTE};width:42%;border-left:1px solid {LINE};padding-left:8px">FIRST STEP</span></div>' for i in (1, 2, 3))
              + "</div></div>")
    return page("goals", body, "goals")


def vision_page():
    body = (head("Word of the year", "VISION · 2027", '<a href="#goals">← GOALS</a><a href="#pixels">PIXELS →</a>')
            + f'<div class="bd" style="display:grid;grid-template-columns:1fr 1.4fr;gap:16px">'
              f'<div style="display:flex;flex-direction:column;gap:12px"><div class="box" style="height:150px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:{SAND};border:0">'
              f'<div class="lab">MY WORD</div><div style="width:80%;border-bottom:2px solid {INK};height:54px"></div><div style="font-size:9px;color:{MUTE};margin-top:8px">because…</div></div>'
              f'<div class="box" style="flex:1"><div class="lab">IN 2027 I WANT TO FEEL</div>{lines(4, 24)}<div class="lab" style="margin-top:12px">I WILL LET GO OF</div>{lines(4, 24)}</div></div>'
              f'<div class="box" style="position:relative;overflow:hidden"><div class="lab" style="position:relative;z-index:2;background:#fff;display:inline-block;padding-right:6px">VISION BOARD · PASTE PHOTOS + STICKERS HERE</div>{dotgrid(640, 620)}</div></div>')
    return page("vision", body, "goals")


def pixels_page():
    th = "<th></th>" + "".join(f"<th style='text-align:center'>{m[0]}</th>" for m in MAB)
    trs = ""
    for d in range(1, 32):
        trs += f"<tr><td style='border:0;font-size:7px;color:{MUTE};text-align:right;padding:0 5px 0 0'>{d}</td>" + "".join(
            f"<td style='height:18.5px;{'background:#ece6da' if d > calendar.monthrange(Y, m)[1] else 'background:#fff'}'></td>" for m in range(1, 13)) + "</tr>"
    key = ["Amazing", "Good", "Okay", "Tired", "Sad", "Stressed"]
    kc = ["#e8b04b", "#a8c08c", "#c9d6e3", "#d6d0e6", "#9fb6cc", "#e39b86"]
    legend = "".join(f'<div class="row" style="height:30px"><span style="width:18px;height:18px;border-radius:5px;border:1px solid {LINE};background:{c}"></span><span style="font-size:10px">{k}</span></div>' for k, c in zip(key, kc))
    body = (head("Year in pixels", "ONE SQUARE A DAY", '<a href="#vision">← VISION</a><a href="#bdays">DATES →</a>')
            + f'<div class="bd" style="display:grid;grid-template-columns:1fr 210px;gap:24px"><table style="align-self:start">{"<tr style='height:20px'>" + th + "</tr>"}{trs}</table>'
              f'<div><div class="lab">KEY · COLOUR IN YOUR OWN</div>{legend}<div class="lab" style="margin-top:16px">TRACKING</div>{lines(1, 24)}<div style="font-size:9px;color:{MUTE};margin-top:8px;line-height:1.5">Mood, sleep, energy or steps: pick one thing and colour a square each night.</div></div></div>')
    return page("pixels", body, "goals")


def bdays_page():
    boxes = "".join(f'<div class="box" style="padding:6px 10px"><a href="#m{i + 1}" class="lab" style="color:{CLAY}">{m.upper()} →</a>{lines(4, 21)}</div>' for i, m in enumerate(MON))
    body = head("Birthdays + dates", "REMEMBER", '<a href="#pixels">← PIXELS</a><a href="#m1">JANUARY →</a>') + f'<div class="bd" style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px">{boxes}</div>'
    return page("bdays", body, "year")


def month_page(m):
    g = month_grid(m)
    th = '<th style="width:30px"></th>' + "".join(f"<th>{d}</th>" for d in dnames())
    h = {4: 146, 5: 117, 6: 97}[len(g)]
    trs = ""
    for wk in g:
        wn = week_of(wk[0]) or week_of(wk[-1])
        trs += f'<tr><td class="wk" style="height:{h}px"><a href="#w{wn}">WEEK {wn}</a></td>'
        for d in wk:
            trs += (f'<td style="height:{h}px"><a class="n" href="#{did(d)}" style="right:0;bottom:0">{d.day}</a></td>' if d.month == m
                    else f'<td class="off" style="height:{h}px"><span>{d.day}</span></td>')
        trs += "</tr>"
    prev = f'<a href="#m{m - 1}" class="ar">←</a>' if m > 1 else ""
    nxt = f'<a href="#m{m + 1}" class="ar">→</a>' if m < 12 else ""
    side = (f'<div style="display:flex;flex-direction:column;gap:10px"><div class="box"><div class="lab">FOCUS</div>{lines(2, 22)}</div>'
            f'<div class="box"><div class="lab">PRIORITIES</div>{checks(5, 23)}</div><div class="box" style="flex:1"><div class="lab">NOTES</div>{lines(5, 22)}</div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px"><a href="#mg{m}" class="box" style="font-size:9px;font-weight:600;text-align:center;background:{SAND};border:0">GOALS →</a>'
            f'<a href="#mh{m}" class="box" style="font-size:9px;font-weight:600;text-align:center;background:{SAND};border:0">HABITS →</a>'
            f'<a href="#mb{m}" class="box" style="font-size:9px;font-weight:600;text-align:center;background:{SAND};border:0;grid-column:span 2">BUDGET →</a></div></div>')
    body = (head(MON[m - 1], f"{MAB[m - 1]} {Y} · MONTH {m:02d}", f'<a href="#year">YEAR</a>{prev}{nxt}')
            + f'<div class="bd" style="display:grid;grid-template-columns:1fr 190px;gap:14px"><table class="cal" style="align-self:start"><tr style="height:24px">{th}</tr>{trs}</table>{side}</div>')
    return page(f"m{m}", body, m)


def month_goals(m):
    body = (head(f"{MON[m - 1]} goals", f"{MAB[m - 1]} {Y} · PLAN + REVIEW", f'<a href="#m{m}">← MONTH</a><a href="#mh{m}">HABITS →</a>')
            + f'<div class="bd" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px">'
              f'<div class="box"><div class="lab">GOALS THIS MONTH</div>{checks(7, 27)}<div class="lab" style="margin-top:12px">KEY DATES</div>{lines(5, 24)}</div>'
              f'<div class="box"><div class="lab">TO DO</div>{checks(17, 27)}</div>'
              f'<div style="display:flex;flex-direction:column;gap:12px"><div class="box" style="background:{SAND};border:0"><div class="lab">MONTH REVIEW</div>'
              + "".join(f'<div style="font-size:9px;color:#5d5a52;margin-top:8px">{q}</div>{lines(2, 20)}' for q in ("Best moment", "What I learned", "What I'll change next month"))
              + f'</div><div class="box" style="flex:1"><div class="lab">GRATEFUL FOR</div>{lines(6, 22)}</div></div></div>')
    return page(f"mg{m}", body, m)


def habit_page(m):
    n = calendar.monthrange(Y, m)[1]
    th = "<th style='width:150px'>HABIT</th>" + "".join(f"<th style='text-align:center;padding:2px 0;font-size:7px'>{d}</th>" for d in range(1, n + 1)) + "<th style='width:34px;font-size:7px;text-align:center'>DONE</th>"
    dot = '<svg width="11" height="11" style="display:block;margin:auto"><circle cx="5.5" cy="5.5" r="4.2" fill="none" stroke="#cfc6b5" stroke-width="1"/></svg>'
    trs = "".join("<tr><td style='height:31px;background:#fff'></td>" + "".join(f"<td style='padding:0;vertical-align:middle;background:#fff'>{dot}</td>" for _ in range(n)) + "<td style='background:#fff'></td></tr>" for _ in range(15))
    body = (head(f"{MON[m - 1]} habits", f"{MAB[m - 1]} {Y} · HABIT TRACKER", f'<a href="#mg{m}">← GOALS</a><a href="#m{m}">MONTH</a><a href="#mb{m}">BUDGET →</a>')
            + f'<div class="bd"><table><tr>{th}</tr>{trs}</table><div style="font-size:9px;color:{MUTE};margin-top:8px">Colour a circle each day you do it. Duplicate this page in your app for more habits.</div></div>')
    return page(f"mh{m}", body, "habits" if m == 0 else m)


def budget_page(m):
    def tbl(title, cols, n, w=None):
        ws = "".join(f'<col style="width:{x}">' for x in w) if w else ""
        return (f'<div class="box" style="padding:8px 10px"><div class="lab" style="margin-bottom:5px">{title}</div><table>{ws}<tr>{"".join(f"<th>{c}</th>" for c in cols)}</tr>'
                + "".join("<tr>" + "<td style='height:22px;background:#fff'></td>" * len(cols) + "</tr>" for _ in range(n)) + "</table></div>")
    summ = "".join(f'<div class="box" style="background:{SAND};border:0;padding:8px 10px"><div class="lab">{k}</div><div style="height:26px;border-bottom:1.5px solid {INK}"></div></div>' for k in ("INCOME", "SPENT", "SAVED", "LEFT"))
    body = (head(f"{MON[m - 1]} budget", f"{MAB[m - 1]} {Y} · MONEY", f'<a href="#mh{m}">← HABITS</a><a href="#m{m}">MONTH</a><a href="#x-savings">SAVINGS →</a>')
            + f'<div class="bd" style="display:grid;grid-template-columns:1fr 1fr 1.15fr;gap:12px;align-content:start">'
              f'<div style="display:flex;flex-direction:column;gap:12px">{tbl("INCOME", ["SOURCE", "DATE", "AMOUNT"], 6, ["48%", "22%", "30%"])}<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">{summ}</div></div>'
              f'{tbl("BILLS", ["BILL", "DUE", "AMOUNT", "PAID"], 16, ["40%", "18%", "26%", "16%"])}'
              f'{tbl("SPENDING", ["DATE", "WHAT", "CATEGORY", "AMOUNT"], 16, ["16%", "36%", "26%", "22%"])}</div>')
    return page(f"mb{m}", body, m)


def week_page(i, s):
    days = [s + dt.timedelta(days=k) for k in range(7)]
    m = days[0].month if days[0].year == Y else 1
    if days[0].year != Y: m = 1
    boxes = ""
    for d in days:
        inyr = d.year == Y
        hdr = (f'<a href="#{did(d)}" style="display:flex;justify-content:space-between;align-items:baseline"><span class="lab" style="color:{CLAY}">{d:%a}'.upper() + f'</span><span class="serif" style="font-weight:700;font-size:15px">{d.day} <span style="font-size:9px;color:{MUTE};font-family:Poppins">{d:%b} →</span></span></a>') if inyr else \
              f'<div style="display:flex;justify-content:space-between;color:#bdb4a3"><span class="lab" style="color:#bdb4a3">{d:%a}'.upper() + f'</span><span style="font-size:12px">{d.day} {d:%b} {d.year}</span></div>'
        boxes += f'<div class="box" style="padding:7px 10px">{hdr}{lines(5, 21)}</div>'
    boxes += (f'<div class="box" style="background:{SAND};border:0;padding:7px 10px"><div class="lab">THIS WEEK</div>{checks(6, 21)}</div>')
    mm = days[3].month if days[3].year == Y else (1 if days[3].year < Y else 12)
    prev = f'<a href="#w{i - 1}" class="ar">←</a>' if i > 1 else ""
    nxt = f'<a href="#w{i + 1}" class="ar">→</a>' if i < len(WEEKS) else ""
    rng = f"{days[0]:%b} {days[0].day} – {days[-1]:%b} {days[-1].day}"
    body = (head(f"Week {i}", f"{rng.upper()} · {Y}", f'<a href="#m{mm}">{MAB[mm - 1]}</a>{prev}{nxt}')
            + f'<div class="bd" style="display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr;gap:10px">{boxes}</div>')
    return page(f"w{i}", body, mm)


def day_page(d):
    n = d.timetuple().tm_yday
    sched = "".join(f'<div class="row" style="height:29px"><span style="font-size:8.5px;color:{MUTE};width:34px">{(h - 1) % 12 + 1}{"am" if h < 12 else "pm"}</span></div>' for h in range(6, 23))
    prev = f'<a href="#{did(d - dt.timedelta(days=1))}" class="ar">←</a>' if n > 1 else ""
    nxt = f'<a href="#{did(d + dt.timedelta(days=1))}" class="ar">→</a>' if d < dt.date(Y, 12, 31) else ""
    drops = "".join(f'<svg width="17" height="21" viewBox="0 0 17 21"><path d="M8.5 1 C4 8 2 11 2 14 a6.5 6.5 0 0 0 13 0 C15 11 13 8 8.5 1Z" fill="none" stroke="{SAGE}" stroke-width="1.3"/></svg>' for _ in range(8))
    faces = "".join(f'<svg width="22" height="22" viewBox="0 0 22 22"><circle cx="11" cy="11" r="9.5" fill="none" stroke="{CLAY}" stroke-width="1.2"/><circle cx="8" cy="9" r="1" fill="{CLAY}"/><circle cx="14" cy="9" r="1" fill="{CLAY}"/><path d="{p}" stroke="{CLAY}" stroke-width="1.2" fill="none" stroke-linecap="round"/></svg>'
                    for p in ("M7 13 Q11 17 15 13", "M7 13.5 Q11 15.5 15 13.5", "M7 14 H15", "M7 15 Q11 13 15 15", "M7 16 Q11 12 15 16"))
    wn = week_of(d)
    body = (head(f"{d:%A}", f"{d:%B} {d.day}, {Y} · DAY {n} OF 365".upper(), f'<a href="#w{wn}">WEEK {wn}</a><a href="#m{d.month}">{MAB[d.month - 1]}</a>{prev}{nxt}')
            + f'<div class="bd" style="display:grid;grid-template-columns:1fr 1fr 0.85fr;gap:14px">'
              f'<div class="box"><div class="lab">SCHEDULE</div>{sched}</div>'
              f'<div style="display:flex;flex-direction:column;gap:12px"><div class="box" style="background:{SAND};border:0"><div class="lab">TOP 3</div>'
              + "".join(f'<div class="row" style="height:28px"><b style="font-family:Lora;color:{CLAY}">{k}</b></div>' for k in (1, 2, 3))
              + f'</div><div class="box" style="flex:1"><div class="lab">TO DO</div>{checks(10, 27)}</div></div>'
              f'<div style="display:flex;flex-direction:column;gap:12px"><div class="box" style="flex:1"><div class="lab">NOTES</div>{lines(7, 25)}</div>'
              f'<div class="box"><div class="lab">WATER</div><div style="display:flex;gap:5px;margin-top:6px">{drops}</div></div>'
              f'<div class="box"><div class="lab">MOOD</div><div style="display:flex;gap:7px;margin-top:6px">{faces}</div></div>'
              f'<div class="box"><div class="lab">GRATEFUL FOR</div>{lines(2, 22)}</div></div></div>')
    return page(did(d), body, d.month)


def extra_pages():
    out = []
    def tablepage(pid, title, kick, cols, n, w, nav):
        ws = "".join(f'<col style="width:{x}">' for x in w)
        trs = "".join("<tr>" + "<td style='height:27px;background:#fff'></td>" * len(cols) + "</tr>" for _ in range(n))
        return page(pid, head(title, kick, nav) + f'<div class="bd"><table>{ws}<tr>{"".join(f"<th>{c}</th>" for c in cols)}</tr>{trs}</table></div>')
    nav = '<a href="#index">INDEX</a>'
    out.append(tablepage("x-reading", "Reading log", "BOOKS · 2027", ["#", "TITLE", "AUTHOR", "STARTED", "FINISHED", "PAGES", "RATING ☆☆☆☆☆"], 20, ["5%", "33%", "20%", "10%", "10%", "8%", "14%"], nav))
    days = dnames(False)
    mt = "".join(f"<tr><th style='height:79px;width:70px'>{dd.upper()}</th>" + "<td style='background:#fff'></td>" * 4 + "</tr>" for dd in days)
    out.append(page("x-meals", head("Meal planner", "WEEK OF ________", nav) + f'<div class="bd" style="display:grid;grid-template-columns:1fr 220px;gap:14px"><table style="align-self:start"><tr style="height:24px"><th style="width:70px"></th><th>BREAKFAST</th><th>LUNCH</th><th>DINNER</th><th>SNACKS</th></tr>{mt}</table>'
                    f'<div class="box"><div class="lab">GROCERY LIST</div>{checks(19, 25)}</div></div>'))
    out.append(tablepage("x-fitness", "Fitness log", "MOVE · 2027", ["DATE", "WORKOUT", "TIME", "DISTANCE / REPS", "HOW I FELT"], 20, ["12%", "36%", "12%", "20%", "20%"], nav))
    coins = "".join(f'<div class="rnd" style="border:1px solid {LINE};border-radius:50%;aspect-ratio:1;display:flex;align-items:center;justify-content:center;font-size:8px;color:{MUTE};background:#fff">{k}</div>' for k in range(1, 101))
    out.append(page("x-savings", head("Savings tracker", "SAVE FOR ________", nav) + f'<div class="bd" style="display:grid;grid-template-columns:1fr 240px;gap:16px"><div style="display:grid;grid-template-columns:repeat(10,1fr);gap:5px;width:560px;align-content:start">{coins}</div>'
                    f'<div style="display:flex;flex-direction:column;gap:10px"><div class="box" style="background:{SAND};border:0"><div class="lab">GOAL</div><div style="height:30px;border-bottom:1.5px solid {INK}"></div><div class="lab" style="margin-top:10px">BY</div><div style="height:26px;border-bottom:1.5px solid {INK}"></div></div>'
                    f'<div class="box" style="flex:1"><div class="lab">EACH CIRCLE = $____</div><div style="font-size:9px;color:{MUTE};margin-top:6px;line-height:1.5">Colour a circle every time you save. 100 circles = your goal.</div><div class="lab" style="margin-top:12px">DEPOSITS</div>{lines(8, 23)}</div></div></div>'))
    out.append(page("x-brain", head("Brain dump", "EMPTY YOUR HEAD", nav) + f'<div class="bd box" style="overflow:hidden">{dotgrid(880, 620)}</div>'))
    out.append(page("x-project", head("Project planner", "PROJECT ________", nav) + f'<div class="bd" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px">'
                    f'<div class="box"><div class="lab">GOAL + WHY</div>{lines(4, 24)}<div class="lab" style="margin-top:12px">DEADLINE</div>{lines(1, 24)}<div class="lab" style="margin-top:12px">RESOURCES</div>{lines(7, 24)}</div>'
                    f'<div class="box"><div class="lab">STEPS</div>' + "".join(f'<div class="row" style="height:27px"><span class="chk"></span><span style="flex:1"></span><span style="font-size:8px;color:{MUTE};border-left:1px solid {LINE};padding-left:6px;width:52px">DUE</span></div>' for _ in range(17)) + '</div>'
                    f'<div class="box"><div class="lab">NOTES</div>{lines(18, 24)}</div></div>'))
    out.append(page("x-travel", head("Travel planner", "TRIP TO ________", nav) + f'<div class="bd" style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px">'
                    f'<div class="box"><div class="lab">DATES + BOOKINGS</div>{lines(8, 24)}<div class="lab" style="margin-top:12px">BUDGET</div>{lines(7, 24)}</div>'
                    f'<div class="box"><div class="lab">ITINERARY</div>{lines(18, 24)}</div><div class="box"><div class="lab">PACKING LIST</div>{checks(18, 24)}</div></div>'))
    out.append(tablepage("x-contacts", "Contacts", "PEOPLE + PLACES", ["NAME", "PHONE", "EMAIL", "ADDRESS / NOTES"], 18, ["24%", "20%", "26%", "30%"], nav))
    # notes hub + 16 notes
    kinds = [("lined", "Lined"), ("dot", "Dot grid"), ("grid", "Grid"), ("blank", "Blank")]
    hub = "".join(f'<div class="box"><div class="lab" style="color:{CLAY}">{lab.upper()}</div>' + "".join(f'<a href="#n-{k}{j}" class="row" style="height:30px;font-size:11px;justify-content:space-between"><span>{lab} page {j}</span><span style="color:{CLAY}">→</span></a>' for j in range(1, 5)) + "</div>" for k, lab in kinds)
    out.append(page("notes", head("Notes", "16 NOTE PAGES · DUPLICATE ANY IN YOUR APP", nav) + f'<div class="bd" style="display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:auto 1fr;gap:12px">{hub}<div class="box" style="grid-column:span 4"><div class="lab">QUICK NOTES</div>{lines(13, 26)}</div></div>', "notes"))
    for k, lab in kinds:
        for j in range(1, 5):
            if k == "lined": inner = lines(24, 25)
            elif k == "dot": inner = dotgrid(880, 620)
            elif k == "grid": inner = gridlines(880, 620)
            else: inner = ""
            out.append(page(f"n-{k}{j}", head(f"{lab} notes", f"NOTES · PAGE {j}", f'<a href="#notes">← NOTES</a>') + f'<div class="bd" style="overflow:hidden;position:absolute">{inner}</div>', "notes"))
    return out


def build(out_dir, sunday):
    global SUN, WEEKS
    SUN = sunday; WEEKS = weeks()
    pages = [cover(), index_page(), year_page(), goals_page(), vision_page(), pixels_page(), bdays_page()]
    # all-habits hub: anchor 'habits' -> January habit page alias
    for m in range(1, 13):
        pages += [month_page(m), month_goals(m), habit_page(m), budget_page(m)]
    pages = [p.replace('id="mh1"', 'id="mh1"><a id="habits"></a', 1) if False else p for p in pages]
    pages += [week_page(i + 1, s) for i, s in enumerate(WEEKS)]
    d = dt.date(Y, 1, 1)
    while d.year == Y:
        pages.append(day_page(d)); d += dt.timedelta(days=1)
    pages += extra_pages()
    pages += [page("stickers" if i == 0 else f"stk{i}", head("Sticker sheet", f"COPY + PASTE · SHEET {i + 1} OF 4", '<a href="#index">INDEX</a>') + f'<div class="bd">{sp}</div>', None)
              for i, sp in enumerate(sticker_pages())]
    # habits tab -> January habit tracker
    pages = [p.replace('href="#habits"', 'href="#mh1"') for p in pages]
    name = f"2027-digital-planner-{'Sunday' if sunday else 'Monday'}-Start.pdf"
    out = pathlib.Path(out_dir) / name
    render.render(CSS, pages, "ipad", str(out))
    print(out, len(pages), "pages", out.stat().st_size // 1024, "KB")
    return out


if __name__ == "__main__":
    o = pathlib.Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=True)
    for s in (True, False): build(o, s)
