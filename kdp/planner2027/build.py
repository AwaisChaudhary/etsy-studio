"""2027 Weekly Planner (8.5 x 11, no bleed, B&W interior) + full-wrap colour cover.
Original layout; dates computed with Python's calendar module; US federal holidays computed by rule."""
import calendar, datetime as dt, json, pathlib
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color, black, white

OUT = pathlib.Path(__file__).parent
IN = 72
W, H = 8.5 * IN, 11 * IN
INNER, OUTER, TOP, BOT = 0.75 * IN, 0.5 * IN, 0.55 * IN, 0.55 * IN   # inner margin >= 0.375" (151-300 pp needs 0.5")
G = lambda v: Color(v, v, v)
YEAR = 2027
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

def nth_weekday(y, m, wd, n):
    d = dt.date(y, m, 1)
    d += dt.timedelta(days=(wd - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)
def last_weekday(y, m, wd):
    d = dt.date(y, m, calendar.monthrange(y, m)[1])
    return d - dt.timedelta(days=(d.weekday() - wd) % 7)
def observed(d):
    return d - dt.timedelta(days=1) if d.weekday() == 5 else d + dt.timedelta(days=1) if d.weekday() == 6 else d
def holidays(y):
    h = {
        observed(dt.date(y, 1, 1)): "New Year's Day",
        nth_weekday(y, 1, 0, 3): "Martin Luther King Jr. Day",
        nth_weekday(y, 2, 0, 3): "Presidents' Day",
        last_weekday(y, 5, 0): "Memorial Day",
        observed(dt.date(y, 6, 19)): "Juneteenth" + (" (observed)" if dt.date(y, 6, 19).weekday() >= 5 else ""),
        observed(dt.date(y, 7, 4)): "Independence Day" + (" (observed)" if dt.date(y, 7, 4).weekday() >= 5 else ""),
        nth_weekday(y, 9, 0, 1): "Labor Day",
        nth_weekday(y, 10, 0, 2): "Columbus Day",
        observed(dt.date(y, 11, 11)): "Veterans Day",
        nth_weekday(y, 11, 3, 4): "Thanksgiving",
        observed(dt.date(y, 12, 25)): "Christmas Day" + (" (observed)" if dt.date(y, 12, 25).weekday() >= 5 else ""),
    }
    ny = observed(dt.date(y + 1, 1, 1))
    if ny.year == y: h[ny] = "New Year's Day (observed)"
    return h
HOL = holidays(YEAR)

class Book:
    def __init__(self, path):
        self.c = canvas.Canvas(str(path), pagesize=(W, H))
        self.c.setTitle(f"{YEAR} Weekly Planner"); self.c.setAuthor("Steady Ground Press")
        self.n = 0
    def frame(self):
        """returns (x0, x1) honoring inner/outer margins: odd pages (recto) inner on left."""
        recto = (self.n % 2 == 0)  # page index 0 is page 1 (recto)
        return (INNER, W - OUTER) if recto else (OUTER, W - INNER)
    def end(self, folio=True):
        if folio and self.n > 1:
            self.c.setFont("Helvetica", 8); self.c.setFillColor(G(.45))
            x0, x1 = self.frame()
            self.c.drawCentredString((x0 + x1) / 2, 0.32 * IN, str(self.n + 1))
            self.c.setFillColor(black)
        self.c.showPage(); self.n += 1
    def title(self, text, sub=None, y=None):
        x0, x1 = self.frame(); y = y or H - TOP - 26
        self.c.setFont("Helvetica-Bold", 22); self.c.drawString(x0, y, text)
        if sub:
            self.c.setFont("Helvetica", 10); self.c.setFillColor(G(.35)); self.c.drawRightString(x1, y + 2, sub); self.c.setFillColor(black)
        self.c.setLineWidth(1.4); self.c.line(x0, y - 8, x1, y - 8)
        return y - 8
    def lines(self, x0, x1, ytop, ybot, gap=18, color=.75):
        self.c.setStrokeColor(G(color)); self.c.setLineWidth(.5)
        y = ytop - gap
        while y > ybot + 1:
            self.c.line(x0, y, x1, y); y -= gap
        self.c.setStrokeColor(black)
    def box(self, x, y, w, h, lw=.8, color=0):
        self.c.setStrokeColor(G(color)); self.c.setLineWidth(lw); self.c.rect(x, y, w, h); self.c.setStrokeColor(black)

def mini_month(b, x, y, w, m, year=YEAR):
    c = b.c; cell = w / 7
    c.setFont("Helvetica-Bold", 10); c.drawString(x, y, MON[m - 1])
    c.setFont("Helvetica", 6.5); c.setFillColor(G(.4))
    for i, d in enumerate("MTWTFSS"): c.drawCentredString(x + cell * (i + .5), y - 12, d)
    c.setFillColor(black); c.setFont("Helvetica", 7.5)
    for r, week in enumerate(calendar.Calendar(0).monthdayscalendar(year, m)):
        for i, d in enumerate(week):
            if d:
                hol = dt.date(year, m, d) in HOL if year == YEAR else False
                c.setFont("Helvetica-Bold" if hol else "Helvetica", 7.5)
                c.drawCentredString(x + cell * (i + .5), y - 24 - r * 11, str(d))

def build_interior():
    b = Book(OUT / "interior.pdf"); c = b.c
    # p1 title
    x0, x1 = b.frame()
    c.setFont("Helvetica-Bold", 120); c.drawCentredString((x0 + x1) / 2, H * .58, str(YEAR))
    c.setFont("Helvetica", 18); c.drawCentredString((x0 + x1) / 2, H * .58 - 40, "Weekly Planner")
    c.setFont("Helvetica", 10); c.setFillColor(G(.4)); c.drawCentredString((x0 + x1) / 2, H * .58 - 62, "January to December · Week on two pages · Monday start"); c.setFillColor(black)
    c.setFont("Helvetica", 11); c.drawString(x0 + 40, H * .26, "This planner belongs to"); c.setLineWidth(.6); c.line(x0 + 40, H * .26 - 28, x1 - 40, H * .26 - 28)
    c.drawString(x0 + 40, H * .26 - 58, "If found, please contact"); c.line(x0 + 40, H * .26 - 86, x1 - 40, H * .26 - 86)
    b.end(False)
    # p2 how to use
    yb = b.title("How this planner works"); x0, x1 = b.frame()
    tips = [("Year at a glance", "2027 and 2028 on one spread each, US federal holidays in bold."),
            ("Goals for 2027", "Write three to five goals and the first step for each. Review them at the end of every month."),
            ("Monthly pages", "A full calendar grid for each month, then a page for priorities, important dates, a 31-day habit tracker and notes."),
            ("Weekly pages", "Every week of 2027 on two pages, Monday to Sunday, with a weekly focus, to-do list and notes. Holidays are printed on their day."),
            ("Year in review", "At the back: a review page, birthdays, contacts and extra note pages.")]
    y = yb - 34
    for h, t in tips:
        c.setFont("Helvetica-Bold", 12); c.drawString(x0, y, h)
        c.setFont("Helvetica", 10.5); c.setFillColor(G(.25)); ly = y - 16; line = ""
        for w_ in t.split():
            if c.stringWidth(line + " " + w_, "Helvetica", 10.5) > x1 - x0:
                c.drawString(x0, ly, line.strip()); ly -= 14; line = ""
            line += " " + w_
        c.drawString(x0, ly, line.strip()); c.setFillColor(black); y = ly - 24
    c.setFont("Helvetica-Bold", 12); c.drawString(x0, y - 10, "US federal holidays in 2027"); y -= 32
    c.setFont("Helvetica", 10.5)
    for d, n in sorted(HOL.items()):
        c.drawString(x0, y, d.strftime("%a %d %b").replace(" 0", " ")); c.drawString(x0 + 110, y, n); y -= 16
    b.end()
    # p3-4 year at a glance 2027 / 2028
    for yr in (YEAR, YEAR + 1):
        yb = b.title(f"{yr} at a glance", "Holidays in bold" if yr == YEAR else None); x0, x1 = b.frame()
        cw = (x1 - x0 - 40) / 3
        for i in range(12):
            col, row = i % 3, i // 3
            mini_month(b, x0 + col * (cw + 20), yb - 30 - row * 165, cw, i + 1, yr)
        b.end()
    # p5 goals
    yb = b.title(f"My goals for {YEAR}"); x0, x1 = b.frame()
    bh = (yb - BOT - 30) / 5
    for i in range(5):
        top = yb - 16 - i * bh
        b.box(x0, top - bh + 10, x1 - x0, bh - 10, .6, .55)
        c.setFont("Helvetica-Bold", 10); c.drawString(x0 + 8, top - 16, f"Goal {i + 1}")
        c.setFont("Helvetica", 8.5); c.setFillColor(G(.4)); c.drawString(x0 + 8, top - bh + 26, "First step:"); c.drawString(x0 + (x1 - x0) / 2, top - bh + 26, "By when:"); c.setFillColor(black)
    b.end()
    # p6 blank-ish: important dates
    yb = b.title(f"Important dates in {YEAR}"); x0, x1 = b.frame()
    colw = (x1 - x0 - 16) / 2; rh = (yb - BOT - 20) / 6
    for i in range(12):
        col, row = i % 2, i // 2
        xx = x0 + col * (colw + 16); top = yb - 14 - row * rh
        c.setFont("Helvetica-Bold", 10); c.drawString(xx, top - 12, MON[i])
        b.lines(xx, xx + colw, top - 16, top - rh + 8, 16)
    b.end()
    # make sure monthly spreads start on a verso (left page): current n is 6 -> page 7 is recto. add one notes page.
    def notes_page(title="Notes"):
        yb = b.title(title); x0, x1 = b.frame(); b.lines(x0, x1, yb - 6, BOT + 10, 22); b.end()
    if b.n % 2 == 0: notes_page()
    first_monday = dt.date(YEAR, 1, 1) - dt.timedelta(days=dt.date(YEAR, 1, 1).weekday())
    weeks_by_month = {}
    d = first_monday
    while d.year <= YEAR and not (d.year == YEAR + 1):
        if d > dt.date(YEAR, 12, 31): break
        m = max(d, dt.date(YEAR, 1, 1)).month if d.year == YEAR else 1
        weeks_by_month.setdefault(m, []).append(d); d += dt.timedelta(weeks=1)
    for m in range(1, 13):
        # monthly spread: left = calendar grid, right = priorities + habit tracker
        yb = b.title(f"{MON[m - 1]} {YEAR}"); x0, x1 = b.frame()
        cal = calendar.Calendar(0).monthdayscalendar(YEAR, m); rows = len(cal)
        cw = (x1 - x0) / 7; top = yb - 22; ch = (top - BOT - 10) / rows
        c.setFont("Helvetica-Bold", 9)
        for i, dn in enumerate(DOW): c.drawCentredString(x0 + cw * (i + .5), yb - 16, dn.upper())
        for r, week in enumerate(cal):
            for i, dd in enumerate(week):
                xx, yy = x0 + i * cw, top - (r + 1) * ch
                b.box(xx, yy, cw, ch, .6, .3)
                if dd:
                    c.setFont("Helvetica-Bold", 11); c.drawString(xx + 4, yy + ch - 14, str(dd))
                    hol = HOL.get(dt.date(YEAR, m, dd))
                    if hol:
                        c.setFont("Helvetica", 6.2); c.setFillColor(G(.3))
                        words = hol.replace(" (observed)", " (obs.)").split(); line, ly = "", yy + ch - 24
                        for w_ in words:
                            if c.stringWidth(line + " " + w_, "Helvetica", 6.2) > cw - 8:
                                c.drawString(xx + 4, ly, line.strip()); ly -= 7.5; line = ""
                            line += " " + w_
                        c.drawString(xx + 4, ly, line.strip()); c.setFillColor(black)
                else:
                    c.setFillColor(G(.93)); c.rect(xx + .5, yy + .5, cw - 1, ch - 1, stroke=0, fill=1); c.setFillColor(black)
        b.end()
        yb = b.title(f"{MON[m - 1]} plan"); x0, x1 = b.frame(); half = (x1 - x0 - 16) / 2
        for k, lab in enumerate(["Top priorities", "Important dates"]):
            xx = x0 + k * (half + 16)
            c.setFont("Helvetica-Bold", 10); c.drawString(xx, yb - 20, lab)
            c.setFont("Helvetica", 10)
            for j in range(6):
                yy = yb - 44 - j * 20
                if k == 0: b.box(xx, yy - 2, 9, 9, .6)
                c.setStrokeColor(G(.75)); c.setLineWidth(.5); c.line(xx + (14 if k == 0 else 0), yy - 3, xx + half, yy - 3); c.setStrokeColor(black)
        # habit tracker
        days = calendar.monthrange(YEAR, m)[1]
        ht = yb - 44 - 6 * 20 - 22
        c.setFont("Helvetica-Bold", 10); c.drawString(x0, ht, "Habit tracker"); ht -= 10
        labw = 96; gw = (x1 - x0 - labw) / days
        c.setFont("Helvetica", 5.6)
        for i in range(days): c.drawCentredString(x0 + labw + gw * (i + .5), ht - 8, str(i + 1))
        for r in range(8):
            yy = ht - 12 - (r + 1) * 15
            c.setStrokeColor(G(.75)); c.setLineWidth(.5); c.line(x0, yy, x0 + labw - 6, yy)
            for i in range(days): b.box(x0 + labw + gw * i + .8, yy, gw - 1.6, 11, .4, .45)
        ny = ht - 12 - 9 * 15 - 18
        c.setFont("Helvetica-Bold", 10); c.drawString(x0, ny, "Notes and reflections")
        b.lines(x0, x1, ny - 4, BOT + 10, 20)
        b.end()
        # weekly spreads
        for wk in weeks_by_month.get(m, []):
            days7 = [wk + dt.timedelta(days=i) for i in range(7)]
            end = days7[-1]
            rng = f"{wk.strftime('%d %b').lstrip('0')} – {end.strftime('%d %b %Y').lstrip('0')}"
            iy, iw, _ = wk.isocalendar(); wlabel = f"Week {iw}" + ("" if iy == YEAR else f" ({iy})")
            for half_ in (0, 1):
                yb = b.title(wlabel if half_ == 0 else MON[days7[3].month - 1] + (f" {days7[3].year}" if days7[3].year != YEAR else ""), rng); x0, x1 = b.frame()
                if half_ == 0:
                    sel = days7[:3]; side = ("Weekly focus", 4)
                else:
                    sel = days7[3:]; side = None
                avail = yb - BOT - 14
                n_boxes = len(sel) + (1 if side else 0)
                bh = avail / n_boxes
                top = yb - 6
                for i, dd in enumerate(sel):
                    yy = top - (i + 1) * bh
                    b.box(x0, yy + 4, x1 - x0, bh - 6, .7, .25)
                    c.setFont("Helvetica-Bold", 12); c.drawString(x0 + 8, yy + bh - 20, dd.strftime("%A"))
                    c.setFont("Helvetica", 10); c.setFillColor(G(.35)); c.drawString(x0 + 8 + c.stringWidth(dd.strftime("%A"), "Helvetica-Bold", 12) + 8, yy + bh - 20, dd.strftime("%d %B").lstrip("0") + ("" if dd.year == YEAR else f" {dd.year}")); c.setFillColor(black)
                    hol = HOL.get(dd)
                    if hol: c.setFont("Helvetica-Oblique", 9); c.drawRightString(x1 - 8, yy + bh - 20, hol)
                    b.lines(x0 + 8, x1 - 8, yy + bh - 26, yy + 8, 19, .8)
                if side:
                    yy = top - n_boxes * bh
                    cw2 = (x1 - x0 - 12) / 2
                    for k, lab in enumerate(["Weekly focus", "To do"]):
                        xx = x0 + k * (cw2 + 12)
                        b.box(xx, yy + 4, cw2, bh - 6, .7, .25)
                        c.setFont("Helvetica-Bold", 10); c.drawString(xx + 8, yy + bh - 18, lab)
                        for j in range(int((bh - 34) // 19)):
                            ly = yy + bh - 38 - j * 19
                            if k == 1: b.box(xx + 8, ly - 1, 8, 8, .5)
                            c.setStrokeColor(G(.8)); c.setLineWidth(.5); c.line(xx + (22 if k == 1 else 8), ly - 2, xx + cw2 - 8, ly - 2); c.setStrokeColor(black)
                b.end()
    # back matter
    yb = b.title(f"{YEAR} in review"); x0, x1 = b.frame()
    qs = ["What went well this year?", "What am I proud of?", "What did I learn?", "What will I do differently in 2028?", "Three goals for 2028"]
    bh = (yb - BOT - 10) / len(qs)
    for i, q in enumerate(qs):
        t = yb - 10 - i * bh
        c.setFont("Helvetica-Bold", 11); c.drawString(x0, t - 14, q); b.lines(x0, x1, t - 18, t - bh + 6, 19)
    b.end()
    yb = b.title("Birthdays and anniversaries"); x0, x1 = b.frame()
    colw = (x1 - x0 - 16) / 2; rh = (yb - BOT - 20) / 6
    for i in range(12):
        col, row = i % 2, i // 2; xx = x0 + col * (colw + 16); top = yb - 14 - row * rh
        c.setFont("Helvetica-Bold", 10); c.drawString(xx, top - 12, MON[i]); b.lines(xx, xx + colw, top - 16, top - rh + 8, 16)
    b.end()
    for _ in range(2):
        yb = b.title("Contacts"); x0, x1 = b.frame(); rh = (yb - BOT - 10) / 8
        for i in range(8):
            t = yb - 8 - i * rh
            c.setFont("Helvetica", 8.5); c.setFillColor(G(.4))
            for j, lab in enumerate(["Name", "Phone", "Email", "Address"]):
                c.drawString(x0, t - 14 - j * 15, lab); c.setStrokeColor(G(.8)); c.line(x0 + 48, t - 16 - j * 15, x1, t - 16 - j * 15)
            c.setFillColor(black); c.setStrokeColor(black)
        b.end()
    while (b.n + 1) % 2 == 1 or b.n < 150:
        notes_page()
        if b.n >= 150 and b.n % 2 == 0: break
    c.save()
    return b.n

def build_cover(pages):
    spine = pages * 0.002252 * IN
    bleed = 0.125 * IN
    CW, CH = 2 * W + spine + 2 * bleed, H + 2 * bleed
    c = canvas.Canvas(str(OUT / "cover.pdf"), pagesize=(CW, CH))
    navy, teal, sun, cream = Color(.10, .16, .27), Color(.13, .52, .55), Color(.98, .74, .27), Color(.98, .96, .91)
    c.setFillColor(navy); c.rect(0, 0, CW, CH, stroke=0, fill=1)
    fx = bleed + W + spine  # front panel left
    # front: big stacked 2027 with week strips
    c.setFillColor(cream); c.rect(fx + 0.55 * IN, 0.55 * IN + bleed, W - 1.1 * IN, H - 1.1 * IN, stroke=0, fill=1)
    # 52 week ticks motif
    for i in range(53):
        col, row = i % 9, i // 9
        x = fx + 0.95 * IN + col * 0.73 * IN; y = bleed + H - 2.0 * IN - row * 0.42 * IN
        c.setFillColor(teal if i % 4 else sun); c.roundRect(x, y, 0.6 * IN, 0.24 * IN, 3, stroke=0, fill=1)
    c.setFillColor(navy); c.setFont("Helvetica-Bold", 150); c.drawCentredString(fx + W / 2, bleed + 3.35 * IN, str(YEAR))
    c.setFont("Helvetica-Bold", 36); c.drawCentredString(fx + W / 2, bleed + 2.55 * IN, "WEEKLY PLANNER")
    c.setFont("Helvetica", 15); c.setFillColor(Color(.25, .3, .38))
    c.drawCentredString(fx + W / 2, bleed + 2.1 * IN, "Dated week on 2 pages · Monthly calendars · Goals and habit trackers")
    c.setFont("Helvetica", 12); c.drawCentredString(fx + W / 2, bleed + 1.75 * IN, "January – December 2027 · Monday start · 8.5 x 11 in")
    c.setFont("Helvetica-Bold", 11); c.setFillColor(teal); c.drawCentredString(fx + W / 2, bleed + 0.95 * IN, "STEADY GROUND PRESS")
    # spine (text only if spine >= 0.25in)
    sx = bleed + W
    c.setFillColor(sun); c.rect(sx, 0, spine, CH, stroke=0, fill=1)
    if spine >= 0.25 * IN:
        c.saveState(); c.translate(sx + spine / 2 + 4, CH / 2); c.rotate(-90)
        c.setFillColor(navy); c.setFont("Helvetica-Bold", min(12, spine * .55)); c.drawCentredString(0, 0, f"{YEAR} WEEKLY PLANNER  ·  STEADY GROUND PRESS"); c.restoreState()
    # back
    bx = bleed
    c.setFillColor(cream); c.setFont("Helvetica-Bold", 22); c.drawString(bx + 0.8 * IN, bleed + H - 1.4 * IN, "Plan every week of 2027.")
    c.setFont("Helvetica", 12)
    lines = ["Every week of the year on two dated pages, Monday to Sunday,",
             "with room to write, a weekly focus and a to-do list.",
             "", "Inside:",
             "•  2027 and 2028 year-at-a-glance calendars",
             "•  12 monthly calendar grids with US holidays printed",
             "•  Monthly priorities, important dates and a 31-day habit tracker",
             "•  53 dated weekly spreads (28 Dec 2026 – 2 Jan 2028)",
             "•  Goals, birthdays, contacts, year-in-review and notes pages",
             "", f"8.5 x 11 inches · {pages} pages · white paper · matte cover"]
    y = bleed + H - 1.9 * IN
    for ln in lines: c.drawString(bx + 0.8 * IN, y, ln); y -= 19
    c.save()
    return CW / IN, CH / IN, spine / IN

if __name__ == "__main__":
    n = build_interior()
    cw, ch, sp = build_cover(n)
    json.dump({"pages": n, "cover_in": [round(cw, 4), round(ch, 4)], "spine_in": round(sp, 4)}, open(OUT / "build.json", "w"))
    print(n, cw, ch, sp)
