# 25 Dec 2026 RECOVERY run 32: /2027-calendar-printable gets mini cut-out months for journals (layout "mini" in CAL_JS, crafts.py)
# and Canada federal holidays (maker option "ca" + table). Executed from build.py right after rec23.py.
# Sources (read 25 Dec 2026): Employment Hero "2027 stat holidays in Canada" (14 Dec 2026; Canada Labour Code 10 general holidays,
# weekend Christmas/Boxing Day rules) and officeholidays.com Canada 2027 (dates agree). Paper sizes: ISO 216 (A5 148x210, A6 105x148,
# B6 125x176 mm); Traveler's Company refills (regular 110x210, passport 89x124 mm). Fit counts are our own maths.
import datetime as _d32
_N, _B, _T, _G = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"
def _fit32(pw, ph, w, m=5, gp=3):
    h = w * 0.92
    c = int((pw - 2 * m + gp) // (w + gp)); r = int((ph - 2 * m + gp) // (h + gp))
    return max(c, 0) * max(r, 0)
_BOOKS = [("A5 journal", 148, 210), ("B6 journal", 125, 176), ("Traveler's notebook (regular)", 110, 210), ("A6 / pocket notebook", 105, 148), ("Passport traveler's notebook", 89, 124)]
_SIZES = [("2 in", 50.8), ("2.5 in", 63.5), ("3 in", 76.2), ("4 in", 101.6)]
def _cell32(n): return f"<td>{n} per page</td>" if n else "<td>too big</td>"
_ROWS = "".join(f"<tr><td><strong>{b}</strong> ({w} x {h} mm)</td>" + "".join(_cell32(_fit32(w, h, s)) for _, s in _SIZES) + "</tr>" for b, w, h in _BOOKS)

def _svg32():
    # an A5 page with six 2.5 in mini months laid out 2 x 3, drawn to scale (1 mm = 1.6 px)
    k = 1.6; px, py = 30, 14; pw, ph = 148 * k, 210 * k
    s = f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="4" fill="#fbf8f1" stroke="{_N}" stroke-width="1.5"/>'
    w, h, gp = 63.5 * k, 63.5 * 0.92 * k, 3 * k
    x0 = px + (pw - (2 * w + gp)) / 2; y0 = py + (ph - (3 * h + 2 * gp)) / 2
    names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]; cols = [_T, _B, _G, _N, _T, _B]
    for i in range(6):
        x = x0 + (i % 2) * (w + gp); y = y0 + (i // 2) * (h + gp)
        s += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#fff" stroke="#999" stroke-dasharray="4 3"/>'
        s += f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="14" fill="{cols[i]}"/><text x="{x + 6:.1f}" y="{y + 11:.1f}" font-size="10" font-weight="700" fill="#fff" font-family="Inter,sans-serif">{names[i]} 2027</text>'
        f = _d32.date(2027, i + 1, 1).weekday()  # Mon=0
        f = (f + 1) % 7  # Sunday start
        n = (_d32.date(2027 + (i == 11), (i + 1) % 12 + 1, 1) - _d32.timedelta(1)).day
        cw = (w - 8) / 7; rh = (h - 22) / 6
        for d in range(1, n + 1):
            p = f + d - 1
            s += f'<circle cx="{x + 4 + cw * (p % 7) + cw / 2:.1f}" cy="{y + 20 + rh * (p // 7) + rh / 2:.1f}" r="1.6" fill="#8a93a8"/>'
    s += f'<text x="{px + pw / 2}" y="{py + ph + 18}" font-size="12" text-anchor="middle" fill="{_N}" font-family="Inter,sans-serif">A5 page (148 x 210 mm): six 2.5 in months fit, to scale</text>'
    # side: a 2 in month in a bullet journal margin
    bx = px + pw + 40
    s += f'<rect x="{bx}" y="{py}" width="{105 * k:.0f}" height="{148 * k:.0f}" rx="4" fill="#fbf8f1" stroke="{_N}" stroke-width="1.5"/>'
    for j in range(1, 14):
        s += f'<line x1="{bx + 8}" x2="{bx + 105 * k - 8:.0f}" y1="{py + 70 + j * 12}" y2="{py + 70 + j * 12}" stroke="#d8d2c4"/>'
    mw = 50.8 * k
    s += f'<rect x="{bx + 8}" y="{py + 8}" width="{mw:.0f}" height="{mw * .92:.0f}" fill="#fff" stroke="#999" stroke-dasharray="4 3"/><rect x="{bx + 8}" y="{py + 8}" width="{mw:.0f}" height="12" fill="{_T}"/>'
    s += f'<text x="{bx + 13}" y="{py + 17}" font-size="8.5" font-weight="700" fill="#fff" font-family="Inter,sans-serif">January</text>'
    s += f'<text x="{bx + 105 * k / 2:.0f}" y="{py + 148 * k + 18:.0f}" font-size="12" text-anchor="middle" fill="{_N}" font-family="Inter,sans-serif">A6 page: one 2 in month</text>'
    s += f'<text x="{bx + 105 * k / 2:.0f}" y="{py + 148 * k + 34:.0f}" font-size="12" text-anchor="middle" fill="{_N}" font-family="Inter,sans-serif">above the week\'s notes</text>'
    W = bx + 105 * k + 20
    return (f'<svg viewBox="0 0 {W:.0f} {py + ph + 30:.0f}" role="img" aria-label="Drawn to scale: an A5 journal page holding six 2.5 inch mini month calendars in two columns and three rows, and a smaller A6 page with one 2 inch mini month at the top above lined notes." style="max-width:560px;width:100%">{s}</svg>')

CL32_TOP = f'''<h2 id="mini">Mini 2027 calendars for bullet journals and junk journals</h2>
<p>Pick <strong>Mini months to cut out</strong> as the layout and choose a size. The maker fits as many months as it can on each sheet with dashed cut lines, at true size when you print at "Actual size". Stick them on a monthly spread, tuck one in a pocket, or glue all twelve inside a planner cover.</p>
<figure class="sb-fig" style="display:block;text-align:center;margin:16px 0">{_svg32()}<figcaption class="sub">How big the mini months are on real journal pages</figcaption></figure>
<h3>Which mini calendar size fits my journal?</h3>
<p>Months per page if you lay them flat with a 5 mm margin and a 3 mm gap. Each mini month is a little shorter than it is wide.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Journal page</th>{"".join(f'<th scope="col">{a} months</th>' for a, _ in _SIZES)}</tr></thead><tbody>{_ROWS}</tbody></table></div>
<ul><li><strong>2 in</strong> is the size for a margin or the top corner of a weekly spread. The numbers are small, so print in Navy.</li>
<li><strong>2.5 in</strong> is the all-rounder: six fit on an A5 page, so two pages hold the whole year.</li>
<li><strong>3 in</strong> leaves room to dot birthdays and make days with a fine pen.</li>
<li><strong>4 in</strong> works as a junk journal focal piece. Tea stain it first (see <a href="{href("how-to-tea-stain-paper.html")}">how to tea stain paper</a>) and let it dry flat before you cut.</li></ul>
<p class="note">Use 100 to 120 gsm (24 to 32 lb) paper or sticker paper so glue doesn't wrinkle it. A craft knife and ruler give straighter edges than scissors on the 2 in size.</p>'''

CL32_CA = '''<h2 id="canada">2027 Canada holidays</h2>
<p>Choose <strong>Canada federal holidays</strong> in the maker to mark the 10 general holidays in the Canada Labour Code. Each province sets its own list too, so the table shows the common provincial days as well.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Date (2027)</th><th scope="col">Holiday</th><th scope="col">Where</th></tr></thead><tbody>
<tr><td><strong>Fri 1 Jan</strong></td><td>New Year's Day</td><td>Federal and every province</td></tr>
<tr><td><strong>Mon 15 Feb</strong></td><td>Family Day (Louis Riel Day in Manitoba, Islander Day in PEI, Heritage Day in Nova Scotia)</td><td>Several provinces, not federal</td></tr>
<tr><td><strong>Fri 26 Mar</strong></td><td>Good Friday</td><td>Federal and every province (Quebec employers may give Easter Monday instead)</td></tr>
<tr><td><strong>Mon 24 May</strong></td><td>Victoria Day (the Monday before 25 May)</td><td>Federal and most provinces</td></tr>
<tr><td><strong>Thu 1 Jul</strong></td><td>Canada Day</td><td>Federal and every province</td></tr>
<tr><td><strong>Mon 2 Aug</strong></td><td>Civic Holiday (names vary)</td><td>Some provinces only, not federal</td></tr>
<tr><td><strong>Mon 6 Sep</strong></td><td>Labour Day</td><td>Federal and every province</td></tr>
<tr><td><strong>Thu 30 Sep</strong></td><td>National Day for Truth and Reconciliation</td><td>Federal and some provinces</td></tr>
<tr><td><strong>Mon 11 Oct</strong></td><td>Thanksgiving</td><td>Federal and most provinces</td></tr>
<tr><td><strong>Thu 11 Nov</strong></td><td>Remembrance Day</td><td>Federal and most provinces</td></tr>
<tr><td><strong>Sat 25 Dec</strong></td><td>Christmas Day</td><td>Federal and every province</td></tr>
<tr><td><strong>Sun 26 Dec</strong></td><td>Boxing Day</td><td>Federal and Ontario</td></tr></tbody></table></div>
<p class="note">Christmas and Boxing Day 2027 fall on a weekend. Federal workers on a Monday to Friday week usually get another day off instead, often Monday 27 and Tuesday 28 December; the rules differ by province, so check yours. Dates checked against Employment Hero's 2027 Canada guide and officeholidays.com.</p>'''

CL32_FAQ = [
    ("What size mini calendar fits a bullet journal?", "For an A5 bullet journal, 2.5 inch (6.4 cm) mini months fit six to a page, so two pages hold all of 2027. Use 2 inch months for a margin or the corner of a weekly spread, and 3 inch months if you want room to write on the dates."),
    ("When is Victoria Day 2027?", "Monday 24 May 2027. Victoria Day is always the Monday before 25 May. Canada Day, Thursday 1 July, is the next federal holiday after it."),
    ("Are Christmas and Boxing Day 2027 on a weekend?", "Yes. Christmas Day 2027 is a Saturday and Boxing Day a Sunday. In the UK the bank holidays move to Monday 27 and Tuesday 28 December, and US federal staff get Friday 24 December off. In Canada most weekday workers get substitute days, but the rules vary by province."),
]

CL23_QUICK = CL23_QUICK.replace('Updated 18 December 2026. Also on this page: <a href="#dates">key dates</a>,', 'Updated 25 December 2026. Also on this page: <a href="#mini">mini calendars for journals</a>, <a href="#dates">key dates</a>,').replace('<a href="#uk">UK bank holidays</a> and', '<a href="#uk">UK bank holidays</a>, <a href="#canada">Canada holidays</a> and')
