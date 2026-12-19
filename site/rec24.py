# 19 Dec 2026 RECOVERY run 24: new blocks for /temperature-blanket-planner (TB24_*) and /bullet-journal-setup-2027 (BJ24_*).
# Executed from build.py just before the temperature blanket page (shares e(), href(), fmt_n(), tb_len(), tb_st(), _tb_* values).
# All drawings are our own SVG. Sources (read 19 Dec 2026):
# Temperature blankets: The Crochet Crowd "Avoid obscene crochet temperature blankets" (365 rows of worsted sc on a 5.5 mm hook about 102 in;
#   smaller hooks shorten it, e.g. 3.5 mm about 90 in; record temperatures even on days you don't crochet; start any time);
#   LoveCrafts "How to make a temperature blanket" (high, low or average all fine if used all year; end colours or a bold contrast for extremes;
#   garter 2 rows a day and UK dc 1 row a day as rectangle-sized versions; one maker switched from rows to granny squares).
# Bullet journal: Archer and Olive "10+ easy ways to fix mistakes in your bullet journal" (washi, stickers, paper patch, stick pages together,
#   paint over, make it part of the design, leave it); Tiny Ray of Sunshine "pen test log" (test pens at the back, check ghosting and bleed);
#   Gathered Leuchtturm1917 A5 review (80 gsm paper ghosted with every pen tested; alcohol markers bled through).
# Layout counts, calendar maths and page budgets are our own working.
import datetime as _d24, calendar as _c24
_N4, _G4, _B4, _T4, _C4, _S4 = "#1f2a44", "#e39a14", "#b8326a", "#2f8f8a", "#fbf8f1", "#5b6b94"
def _t4(x, y, t, s=13, a="middle", f=_N4, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

# ---------- temperature blanket ----------
# 2027 calendar layout (Monday start): squares needed including blank fillers
_TB24_CELLS = 0
for _m in range(1, 13):
    _TB24_CELLS += -(-(_d24.date(2027, _m, 1).weekday() + _c24.monthrange(2027, _m)[1]) // 7) * 7
_TB24_FILL = _TB24_CELLS - 365
_tb24_sc_dk = tb_len(tb_st("sc"), 3, 365)
_tb24_hdc_dk = tb_len(tb_st("hdc"), 3, 365)

_HEAT = ["#3b5ba9", "#4f8fc0", _T4, "#7cb87a", _G4, "#e27b3a", _B4]
def _tb24_svg():
    s = f'<rect x="0" y="0" width="560" height="230" rx="12" fill="{_C4}"/>'
    import random as _r
    rnd = _r.Random(7)
    # panel 1: rows
    x0 = 20
    for i in range(30):
        c = _HEAT[min(6, max(0, int(3 + 3 * __import__("math").sin(i / 30 * 3.1) - 1 + rnd.choice([-1, 0, 0, 1]))))]
        s += f'<rect x="{x0}" y="{30 + i * 5}" width="110" height="5" fill="{c}"/>'
    s += f'<rect x="{x0}" y="30" width="110" height="150" fill="none" stroke="{_N4}" stroke-width="1.5"/>' + _t4(x0 + 55, 200, "Rows", 13, w="700") + _t4(x0 + 55, 216, "1 row a day", 11)
    # panel 2: squares grid
    x0 = 155
    for r in range(10):
        for c in range(8):
            k = r * 8 + c
            col = _HEAT[min(6, max(0, int(1 + 4 * (r / 9)) + rnd.choice([-1, 0, 1])))]
            s += f'<rect x="{x0 + c * 13.5}" y="{30 + r * 15}" width="12" height="13.5" fill="{col}" stroke="#fff" stroke-width="1"/>'
    s += _t4(x0 + 54, 200, "Squares", 13, w="700") + _t4(x0 + 54, 216, "1 square a day", 11)
    # panel 3: calendar month blocks
    x0 = 290
    for bm in range(4):
        bx, by = x0 + (bm % 2) * 58, 30 + (bm // 2) * 78
        s += f'<rect x="{bx - 2}" y="{by - 2}" width="54" height="72" fill="{_S4}" opacity=".18"/>'
        lead = [4, 0, 0, 3][bm]; n = [31, 28, 31, 30][bm]
        for cell in range(35):
            cx, cy = bx + (cell % 7) * 7.2, by + (cell // 7) * 13.6
            day = cell - lead
            col = "#e9e2d0" if day < 0 or day >= n else _HEAT[min(6, max(0, bm + 1 + rnd.choice([-1, 0, 1])))]
            s += f'<rect x="{cx}" y="{cy}" width="6.4" height="12.8" fill="{col}"/>'
    s += _t4(x0 + 56, 200, "Month blocks", 13, w="700") + _t4(x0 + 56, 216, "blank squares fill gaps", 11)
    # panel 4: hexagons / circles in rows (granny circles)
    x0 = 430
    for r in range(7):
        for c in range(5):
            cx = x0 + 12 + c * 22 + (11 if r % 2 else 0)
            if cx > x0 + 112: continue
            col = _HEAT[min(6, max(0, 1 + r // 2 + rnd.choice([-1, 0, 1])))]
            pts = " ".join(f"{cx + 11 * __import__('math').cos(a / 3 * 3.1416 + .5236):.1f},{40 + r * 20 + 11 * __import__('math').sin(a / 3 * 3.1416 + .5236):.1f}" for a in range(6))
            s += f'<polygon points="{pts}" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
    s += _t4(x0 + 62, 200, "Hexagons", 13, w="700") + _t4(x0 + 62, 216, "1 hexagon a day", 11)
    return ('<svg viewBox="0 0 560 230" role="img" aria-label="Four temperature blanket layouts side by side: one row a day, a grid of one square a day, '
            'calendar-style month blocks with blank squares for the gaps, and joined hexagons" style="max-width:640px;width:100%">' + s + '</svg>')

TB24_QUICK = f'''<div class="quick"><strong>Quick answer:</strong> a temperature blanket has one row (or one square) for every day of the year, coloured by that day's temperature, usually in <strong>8 to 10 colours</strong> of about <strong>5 to 10°F</strong> (3 to 5°C) each. A year of single crochet in worsted yarn comes out about <strong>{_tb_sc:.0f} in long</strong> and takes roughly <strong>{fmt_n(_tb_scy)} yards</strong> at 50 in wide, so plan the stitch and yarn below before 1 January.</div>
<p class="note" style="margin-top:8px">Updated 19 December 2026. Also on this page: <a href="#start">starting in 2027</a>, <a href="#layouts">layout ideas</a>, <a href="#colours">how many colours</a>, <a href="#shorter">making it shorter</a> and <a href="#fix">problems and fixes</a>.</p>'''

TB24_START = f'''<h2 id="start">Starting a 2027 temperature blanket</h2>
<p>2027 starts on a <strong>Friday</strong> and isn't a leap year, so a full-year blanket is <strong>365 days</strong>: keep "A year, 365" in the planner. You don't have to start on 1 January. A birthday, a wedding anniversary, the first day of school or a baby's first year all make good start dates, and many makers record temperatures every day even when they don't crochet, then catch up at the weekend.</p>
<h3>Before 1 January</h3>
<ol><li><strong>Swatch</strong> 20 rows in your stitch and yarn, measure, and put your numbers in "Use my own swatch". This tells you the real length before you buy a full year of yarn.</li>
<li><strong>Pick your ranges</strong> from last year's weather for your town (see <a href="#ranges">choosing ranges</a>) and copy your colour key.</li>
<li><strong>Buy the middle colours first.</strong> Most days fall in the middle bands, so those run out first. One ball each of the end colours is usually enough to start.</li>
<li><strong>Set up a log</strong>: a notebook page, a phone note or a <a href="{href("bullet-journal-setup-2027.html")}">bullet journal tracker</a> with one line per day: date, temperature, colour.</li>
<li><strong>Chain or cast on</strong> the number the planner gives, and keep it on a stitch holder or the hook until 1 January.</li></ol>
<p>Starting late? Look up the missed days on a weather history site and work them in batches. Every week you start late is 7 rows (or 14 at 2 rows a day) to catch up.</p>'''

TB24_LAYOUTS = f'''<h2 id="layouts">Temperature blanket layout ideas</h2>
<p>Rows are the classic layout, but they make a long, narrow blanket. Squares and hexagons keep it closer to a square shape and are portable, because each day is a small piece you can make anywhere.</p>
<figure class="sb-fig" style="display:block;text-align:center;margin:16px 0">{_tb24_svg()}<figcaption class="sub">Four ways to lay out a year of temperatures (our drawing)</figcaption></figure>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Layout</th><th scope="col">Pieces for 2027</th><th scope="col">Size and notes (our estimates)</th></tr></thead><tbody>
<tr><td><strong>Rows, 1 a day</strong></td><td>365 rows</td><td>About {_tb_sc:.0f} in long in worsted sc, about {_tb24_sc_dk:.0f} in in DK sc. Fewest ends if you carry colours.</td></tr>
<tr><td><strong>Rows, 2 a day (garter)</strong></td><td>730 rows</td><td>About {_tb_g:.0f} in in worsted garter: two rows make one ridge, so it stays shorter.</td></tr>
<tr><td><strong>Squares, 1 a day</strong></td><td>365 squares</td><td>365 doesn't make a neat rectangle, so lay out 16 x 23 (368) and use the 3 spares for a label, the year or a border colour. 3 in squares give about 48 x 69 in.</td></tr>
<tr><td><strong>Month blocks</strong> (calendar style)</td><td>{_TB24_CELLS} squares</td><td>Each month is 7 squares wide, Monday to Sunday, with blank squares in a neutral for the gaps: {_TB24_FILL} blanks in 2027. Join 12 blocks 3 across and 4 down.</td></tr>
<tr><td><strong>Hexagons, 1 a day</strong></td><td>365 hexagons</td><td>Join in offset rows; the edges zigzag unless you add half hexagons.</td></tr>
<tr><td><strong>Square, 2 colours a day</strong></td><td>365 squares</td><td>Centre in the low, outer round in the high. Twice the colour changes, but you see both numbers.</td></tr>
</tbody></table></div>
<p>Joining that many squares? See <a href="{href("how-to-join-granny-squares.html")}">how to join granny squares</a>, and check the size with the <a href="{href("granny-square-blanket-calculator.html")}">granny square blanket calculator</a>.</p>'''

TB24_SHORTER = f'''<p><strong>Ways to make it shorter</strong> without changing the idea. In DK yarn, half double crochet comes out about {_tb24_hdc_dk:.0f} in for a year (our estimate).</p>
<ul><li><strong>Go down in hook size.</strong> Smaller stitches make shorter rows. The Crochet Crowd measured about 102 in for a year of worsted single crochet on a 5.5 mm hook and about 90 in on a 3.5 mm hook.</li>
<li><strong>Use thinner yarn</strong>: DK or sport instead of worsted.</li>
<li><strong>Change stitch</strong>: moss (linen) stitch and garter stitch are shorter per day than single crochet in the same yarn.</li>
<li><strong>Do half a year</strong> or a season, or switch to squares, which turn length into width.</li></ul>'''

TB24_FIX = f'''<h2 id="fix">Temperature blanket problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Problem</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td><strong>It's going to be far too long</strong></td><td>Stop by the end of January and measure: multiply that length by 12. If it's too long, restart on a smaller hook or thinner yarn, or switch to squares (see <a href="#shorter">shorter</a>)</td></tr>
<tr><td><strong>It's getting wider or narrower</strong></td><td>Count stitches at every month row and mark the first and last stitch of each row with a stitch marker</td></tr>
<tr><td><strong>One colour is taking over</strong></td><td>Paste last year's temperatures into the planner first: it counts the days per colour. Narrow that band (fewer degrees) and widen the rare ones</td></tr>
<tr><td><strong>A colour sold out or was discontinued</strong></td><td>Pick the closest shade in the same weight and fibre, and start it on the first day of a month so the change looks planned</td></tr>
<tr><td><strong>Too many ends to weave in</strong></td><td>Carry colours up the side when they repeat within 2 to 4 rows, and weave in ends at the end of each week, not the year</td></tr>
<tr><td><strong>I fell behind</strong></td><td>Keep logging every day; weather history keeps the numbers anyway. Catch up in batches of a week</td></tr>
<tr><td><strong>A day was hotter or colder than all my colours</strong></td><td>That's what the end colours are for. Don't change the temperature to fit a colour, or the record day disappears</td></tr>
<tr><td><strong>The month rows pull in</strong></td><td>Work the separator rows on the same hook and in the same stitch, not slip stitch</td></tr>
</tbody></table></div>'''

TB24_FAQ = [
    ("When should I start a 2027 temperature blanket?", "On 1 January 2027, a Friday, for a calendar-year blanket, but any date works: a birthday or a first day of school is fine. Swatch, pick your ranges and buy the middle colours before you start."),
    ("How do I make my temperature blanket shorter?", "Use a smaller hook, a thinner yarn (DK instead of worsted), a shorter stitch such as moss stitch or garter, or switch to one square a day. Measure after January and multiply by 12 to check."),
    ("How many squares do I need for a temperature blanket?", f"365 for 2027, one a day. They don't make a neat rectangle, so a 16 x 23 grid (368) with 3 spare squares works. A calendar layout with blank squares for the gaps takes {_TB24_CELLS} squares."),
]

# ---------- bullet journal ----------
_BJ_JAN = [_d24.date(2027, 1, d) for d in range(1, 32)]
def _bj24_svg():
    s = f'<rect x="0" y="0" width="520" height="330" rx="10" fill="#fffaf0" stroke="{_N4}" stroke-width="2"/><path d="M260 10 V320" stroke="#d8cfbb" stroke-width="2"/>'
    for yy in range(18, 330, 14):
        for xx in range(14, 520, 14):
            s += f'<circle cx="{xx}" cy="{yy}" r=".9" fill="#c9c2b2"/>'
    s += _t4(30, 34, "January 2027", 17, a="start", f=_B4, w="700")
    for i, dt in enumerate(_BJ_JAN[:16]):
        y = 56 + i * 16.5
        wk = dt.weekday() >= 5
        s += _t4(36, y, dt.day, 11, a="end", w="700") + _t4(44, y, "MTWTFSS"[dt.weekday()], 11, a="start", f=_B4 if wk else _S4, w="700" if wk else "400")
    for i, dt in enumerate(_BJ_JAN[16:]):
        y = 56 + i * 16.5
        wk = dt.weekday() >= 5
        s += _t4(126, y, dt.day, 11, a="end", w="700") + _t4(134, y, "MTWTFSS"[dt.weekday()], 11, a="start", f=_B4 if wk else _S4, w="700" if wk else "400")
    s += _t4(200, 70, "events", 11, f=_S4) + f'<path d="M168 76 H236" stroke="{_S4}" stroke-width="1"/>'
    s += _t4(390, 34, "Tasks this month", 15, w="700")
    for i, t in enumerate(["• Swatch temperature blanket", "• Set up reading tracker", "• Buy middle colours", "• Future log: birthdays", "— week 1 starts Mon 4 Jan"]):
        s += _t4(288, 64 + i * 26, t, 12, a="start", f=_T4 if t.startswith("—") else _N4)
    s += f'<rect x="288" y="206" width="200" height="96" rx="6" fill="none" stroke="{_G4}" stroke-width="2" stroke-dasharray="5 4"/>' + _t4(388, 236, "Habit tracker", 13, w="700")
    for d in range(31):
        s += f'<rect x="{296 + (d % 16) * 11.6}" y="{250 + (d // 16) * 14}" width="9" height="11" fill="{_T4 if d % 3 else "#efe6d2"}" stroke="{_N4}" stroke-width=".5"/>'
    s += _t4(388, 292, "one square a day, 31 squares", 11, f=_S4)
    return ('<svg viewBox="0 0 520 330" role="img" aria-label="A drawn January 2027 monthly log: dates 1 to 31 with their weekday letters starting on Friday, '
            'a tasks list on the right and a 31-square habit tracker" style="max-width:600px;width:100%">' + s + '</svg>')

# weekly spreads in 2027 (Monday start: weeks that touch 2027)
_BJ24_WEEKS = len({(_d24.date(2027, 1, 1) + _d24.timedelta(i) - _d24.timedelta((_d24.date(2027, 1, 1) + _d24.timedelta(i)).weekday())) for i in range(365)})
_BJ24_STYLES = [("Minimal: monthly log + rapid daily notes", 8, 2, 0, 1.5, 6),
                ("Monthly + a weekly spread", 8, 2, 2, 0, 8),
                ("Monthly + weekly + a page a day", 8, 2, 2, 7, 8)]
def _bj24_total(y, mo, wk, dy, col):
    return y + 12 * mo + _BJ24_WEEKS * wk + round(_BJ24_WEEKS * dy) + col * 2 + 4

BJ24_QUICK = f'''<div class="quick"><strong>Quick answer:</strong> set up a 2027 bullet journal in this order: <strong>key, index, year at a glance, future log, goals, yearly trackers</strong>, then your January monthly log. 2027 starts on a <strong>Friday</strong>, has 365 days and {_BJ24_WEEKS} Monday-start weeks, and a weekly-spread journal uses about {_bj24_total(*_BJ24_STYLES[1][1:])} pages, so check your notebook will last.</div>
<p class="note" style="margin-top:8px">Updated 19 December 2026. Also on this page: <a href="#january">January 2027 setup</a>, <a href="#pages">how many pages you need</a>, <a href="#reading-journal">reading pages</a> and <a href="#fix">fixing mistakes</a>.</p>'''

BJ24_JAN = f'''<h2 id="january">Setting up January 2027</h2>
<p>January 2027 starts on a Friday, so the first "week" is only three days (Friday 1 to Sunday 3). After that it falls into four neat Monday-to-Sunday weeks, from <strong>Monday 4</strong> to <strong>Sunday 31 January</strong>, which makes it an easy month for weekly spreads.</p>
<figure class="sb-fig" style="display:block;text-align:center;margin:16px 0">{_bj24_svg()}<figcaption class="sub">A January 2027 monthly log: dates and weekdays on the left, tasks on the right (our drawing)</figcaption></figure>
<ol><li><strong>Monthly log</strong>: write 1 to 31 down the left page with the weekday letter beside each (F S S M T W T for the first week), and put birthdays and appointments next to their dates.</li>
<li><strong>Tasks</strong> on the right page: copy anything from the future log for January, plus what you didn't finish in December.</li>
<li><strong>A monthly habit tracker</strong> with 31 squares per habit, if you prefer monthly trackers to the yearly one.</li>
<li><strong>Your first weekly spread</strong> for Friday 1 to Sunday 3, or start weekly spreads on Monday 4 and use daily notes for the first three days.</li></ol>'''

BJ24_PAGES = f'''<h2 id="pages">How many pages will a 2027 bullet journal take?</h2>
<p>It depends on your spreads. Put in the pages your notebook has (the count is usually on the band or the back cover) and how you plan your weeks.</p>
<div class="tool"><div class="sheet" id="bjb-form">
<div class="row2"><div class="field"><label for="bjb-n">Pages in my notebook</label><input type="number" id="bjb-n" value="200" min="20" max="600" step="1" inputmode="numeric"></div>
<div class="field"><label for="bjb-y">Yearly pages (key, index, year, goals, trackers)</label><input type="number" id="bjb-y" value="8" min="0" max="60" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="bjb-m">Pages per month (monthly log)</label><input type="number" id="bjb-m" value="2" min="0" max="12" step="1" inputmode="numeric"></div>
<div class="field"><label for="bjb-w">Pages per week (weekly spread)</label><input type="number" id="bjb-w" value="2" min="0" max="8" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="bjb-d">Daily pages per week</label><input type="number" id="bjb-d" value="0" min="0" max="14" step="0.5" inputmode="decimal"><span class="note">7 for a page a day; 1.5 for short daily notes.</span></div>
<div class="field"><label for="bjb-c">Collections (2 pages each)</label><input type="number" id="bjb-c" value="8" min="0" max="60" step="1" inputmode="numeric"><span class="note">Lists like books, birthdays, projects.</span></div></div>
</div><div class="result" aria-live="polite" id="bjb-out" data-weeks="{_BJ24_WEEKS}"></div></div>
<div class="tbl-wrap" style="margin-top:16px"><table><thead><tr><th scope="col">Style</th><th scope="col">Pages for 2027 (our estimate)</th></tr></thead><tbody>
{"".join(f"<tr><td><strong>{e(n)}</strong></td><td>About {_bj24_total(y, mo, wk, dy, col)} pages</td></tr>" for n, y, mo, wk, dy, col in _BJ24_STYLES)}
</tbody></table></div>
<p class="note">Our working: {_BJ24_WEEKS} weekly spreads (Monday-start weeks that touch 2027), 12 monthly logs, 2 pages per collection and 4 spare pages for a pen test and notes. A page-a-day journal usually needs two or three notebooks for the year; when one fills, copy the future log and any trackers you still use into the next.</p>'''

BJ24_FIX = f'''<h2 id="fix">Bullet journal problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Problem</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td><strong>Ink shows through (ghosting) or bleeds</strong></td><td>Make a pen test page at the back: a line of every pen, then look at the other side. Keep alcohol markers for printed pages or card, and slide a spare sheet behind the page while you colour</td></tr>
<tr><td><strong>I made a mistake on a spread</strong></td><td>Cover it with washi tape, a sticker or a cut-to-size paper patch, turn it into a doodle, or glue the two pages together if the whole spread went wrong</td></tr>
<tr><td><strong>I skipped two weeks</strong></td><td>Start again from today's date. Empty weeks don't need filling in; the index keeps it easy to find your place</td></tr>
<tr><td><strong>Spreads take too long to draw</strong></td><td>Print the fiddly grids above, or move to a simpler monthly log plus daily notes</td></tr>
<tr><td><strong>The printed page doesn't fit</strong></td><td>Choose the same paper size as your notebook, set the scale to 100% or "Actual size", then trim along the edge</td></tr>
<tr><td><strong>I've run out of pages</strong></td><td>Number a new notebook, copy the key, the future log and any live trackers, and carry on; keep the old one as volume 1</td></tr>
<tr><td><strong>I can't find old pages</strong></td><td>Number every page and add each new collection to the index as you make it, not later</td></tr>
</tbody></table></div>
<p class="note">Fixes compared with Archer and Olive's guide to fixing bullet journal mistakes, Tiny Ray of Sunshine's pen test log and Gathered's Leuchtturm1917 review, where its 80 gsm paper showed some ghosting with every pen tested (read 19 December 2026). Page counts are our own estimates.</p>'''

BJ24_FAQ = [
    ("How many pages does a bullet journal use in a year?", f"About {_bj24_total(*_BJ24_STYLES[0][1:])} pages for a minimal monthly journal, about {_bj24_total(*_BJ24_STYLES[1][1:])} with a weekly spread and about {_bj24_total(*_BJ24_STYLES[2][1:])} with a page a day (our estimates for 2027). The page counter on this page works it out for your notebook."),
    ("How do I fix a mistake in my bullet journal?", "Cover small mistakes with washi tape, a sticker or a paper patch, or draw them into the design. If a whole spread is wrong, glue the two pages together and start the spread again."),
    ("When should I set up my 2027 bullet journal?", "In the last week of December: set up the key, index, yearly pages and January's monthly log, then set up each month at the end of the one before."),
]
