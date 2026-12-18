# 18 Dec 2026 RECOVERY run 23: new blocks for /2027-calendar-printable (CL23_*) and /2027-goal-planner-printable (GPL23_*).
# Executed from build.py before crafts.py and plan11.py (shares e(), href()). All drawings are our own SVG.
# Sources (read 18 Dec 2026): clock changes: timeanddate.com DST 2027 (US 14 Mar / 7 Nov, UK 28 Mar / 31 Oct).
# Lunar New Year 6 Feb 2027 (Goat): chinatravel.com. I Love Yarn Day = second Saturday of October: Craft Yarn Council.
# Habits: UCL news 4 Aug 2009 (Lally et al.: 66 days on average, missing one day did not matter). If-then plans:
# National Cancer Institute implementation intentions page (Gollwitzer & Sheeran 2006: 94 studies, d = .65).
# SMART goals: Doran 1981, Management Review (as summarised by MindTools and Wikipedia). Week numbers and other dates: our own working (ISO 8601).
import datetime as _d23
_N3, _G3, _B3, _T3, _C3 = "#1f2a44", "#e39a14", "#b8326a", "#2f8f8a", "#fbf8f1"
def _t3(x, y, t, s=13, a="middle", f=_N3, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

# ---------- calendar ----------
def _cl23_weeks_svg():
    s, x0, cw, y0, rh = "", 132, 52, 44, 44
    for j, dn in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
        s += _t3(x0 + j * cw + cw / 2, 34, dn, 12, w="700", f=_T3 if dn == "Thu" else _N3)
    rows = [(_d23.date(2026, 12, 28), "Week 53", "of 2026", _B3), (_d23.date(2027, 1, 4), "Week 1", "of 2027", _T3)]
    for r, (start, a, b, col) in enumerate(rows):
        y = y0 + r * (rh + 12)
        s += f'<rect x="8" y="{y}" width="112" height="{rh}" rx="8" fill="{col}"/>' + _t3(64, y + 20, a, 14, f="#fff", w="700") + _t3(64, y + 36, b, 12, f="#fff")
        for j in range(7):
            dt = start + _d23.timedelta(j)
            new = dt.year == 2027
            fill = "#fff" if not new else "#e8f3f2"
            if r == 0 and new: fill = "#fde9f1"
            s += f'<rect x="{x0 + j * cw}" y="{y}" width="{cw - 4}" height="{rh}" rx="5" fill="{fill}" stroke="{_N3}" stroke-width="{2.5 if j == 3 else 1}"/>'
            s += _t3(x0 + j * cw + (cw - 4) / 2, y + 20, dt.day, 15, w="700") + _t3(x0 + j * cw + (cw - 4) / 2, y + 36, dt.strftime("%b"), 11, f="#5b6b94")
    s += _t3(250, 166, "Thursday decides: 31 Dec 2026 is a Thursday,", 13) + _t3(250, 184, "so 1 to 3 January 2027 stay in week 53 of 2026", 13)
    return ('<svg viewBox="0 0 500 194" role="img" aria-label="Two calendar rows. Monday 28 December 2026 to Sunday 3 January 2027 is week 53 of 2026, because its Thursday is in 2026. Week 1 of 2027 starts on Monday 4 January." '
            f'style="max-width:620px;width:100%">{s}</svg>')

CL23_WEEKROWS = ""
for _m in range(1, 13):
    _f = _d23.date(2027, _m, 1); _x = _f
    while _x.weekday() != 0: _x += _d23.timedelta(1)
    _w1 = _f.isocalendar()
    CL23_WEEKROWS += f'<tr><td><strong>{_f.strftime("%B")}</strong></td><td>Week {_w1[1]}{" (of 2026)" if _w1[0] == 2026 else ""}</td><td>Mon {_x.day} {_x.strftime("%b")}: week {_x.isocalendar()[1]}</td></tr>'

CL23_DATES = [("Fri 1 Jan", "New Year's Day"), ("Sat 6 Feb", "Lunar New Year (Year of the Goat)"), ("Sun 14 Feb", "Valentine's Day"),
              ("Sun 7 Mar", "Mothering Sunday (UK)"), ("Sun 14 Mar", "US clocks go forward 1 hour"), ("Sun 28 Mar", "Easter Sunday, and UK clocks go forward 1 hour"),
              ("Sun 9 May", "Mother's Day (US)"), ("Sun 20 Jun", "Father's Day (US and UK)"), ("Sat 9 Oct", "I Love Yarn Day (Craft Yarn Council)"),
              ("Sun 31 Oct", "Halloween, and UK clocks go back 1 hour"), ("Sun 7 Nov", "US clocks go back 1 hour"), ("Fri 26 Nov", "Black Friday (the day after Thanksgiving)"),
              ("Sun 28 Nov", "First Sunday of Advent"), ("Sat 25 Dec", "Christmas Day")]

CL23_QUICK = f'''<div class="quick"><strong>Quick answer:</strong> <strong>2027 starts on Friday 1 January</strong> and isn't a leap year, so it has <strong>365 days</strong> and <strong>52 weeks</strong>. Easter Sunday is <strong>28 March</strong>, Thanksgiving is <strong>Thursday 25 November</strong> and Christmas Day is a <strong>Saturday</strong>.</div>
<p class="note" style="margin-top:8px">Updated 18 December 2026. Also on this page: <a href="#dates">key dates</a>, <a href="#weeks">week numbers</a>, <a href="#us">US holidays</a>, <a href="#uk">UK bank holidays</a> and <a href="#print">printing problems</a>.</p>'''

CL23_WEEKS = f'''<h2 id="dates">Key dates in 2027</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Date (2027)</th><th scope="col">What</th></tr></thead><tbody>{"".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td></tr>" for a, b in CL23_DATES)}</tbody></table></div>
<p class="note">Clocks change at 2 am in the US and at 1 am (forward) and 2 am (back) in the UK. Lunar New Year and the clock changes from timeanddate.com and chinatravel.com; I Love Yarn Day is held on the second Saturday of October (Craft Yarn Council). The other dates follow their fixed rules, worked out by us.</p>
<h2 id="weeks">2027 calendar with week numbers</h2>
<p>Choose <strong>Show week numbers</strong> in the maker above and each row gets its ISO week number. ISO weeks run Monday to Sunday, and week 1 is the week with the year's first Thursday in it. So 2027's week 1 starts on <strong>Monday 4 January</strong>, and 1 to 3 January still belong to week 53 of 2026.</p>
<figure class="sb-fig" style="display:block;text-align:center;margin:16px 0">{_cl23_weeks_svg()}<figcaption class="sub">Why 2027's first three days are in week 53 of 2026</figcaption></figure>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Month</th><th scope="col">1st of the month is in</th><th scope="col">First Monday</th></tr></thead><tbody>{CL23_WEEKROWS}</tbody></table></div>
<p class="note">2027 has 52 ISO weeks: week 52 ends on Sunday 2 January 2028. Week numbers line up best with a Monday start; with a Sunday start each row shows the week of its Monday.</p>'''

CL23_PRINT = f'''<h2 id="print">Calendar won't print right? Fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Problem</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td><strong>Edges are cut off</strong></td><td>Set the scale to "Actual size" or 100%, and pick the same paper (Letter or A4) in the print window as in the maker</td></tr>
<tr><td><strong>The date and a web address print at the top</strong></td><td>Open "More settings" and untick "Headers and footers"</td></tr>
<tr><td><strong>Nothing happens when I press Print</strong></td><td>Your browser blocked the new print tab. Allow pop-ups for this site, then press Print again</td></tr>
<tr><td><strong>I only want one month</strong></td><td>Pick the month under "Preview month" and press "Save this page (SVG)", or choose that page number in the print window</td></tr>
<tr><td><strong>The colour looks pale</strong></td><td>Choose Navy or Berry and set print quality to Standard or High, not Draft</td></tr>
<tr><td><strong>Printing from a phone</strong></td><td>Press Print, choose "Save as PDF", then print or share the PDF</td></tr></tbody></table></div>'''

CL23_FAQ = [
    ("Does 2027 have 53 weeks?", "No. 2027 has 52 ISO weeks. 2026 has 53, which is why 1 to 3 January 2027 fall in week 53 of 2026 and week 1 starts on Monday 4 January."),
    ("When do the clocks change in 2027?", "In the US clocks go forward on Sunday 14 March and back on Sunday 7 November. In the UK they go forward on Sunday 28 March (Easter Sunday) and back on Sunday 31 October."),
    ("How do I print the calendar without the date and web address on it?", "In the print window open More settings and untick Headers and footers. Set the scale to Actual size so nothing is cut off."),
]

# ---------- goal planner ----------
def _gpl23_svg():
    s = f'<rect x="0" y="0" width="520" height="260" rx="12" fill="{_C3}"/>'
    steps = [("Q1", "30 squares", 0), ("Q2", "60 squares", 1), ("Q3", "90 squares", 2), ("Q4", "Join + border", 3)]
    for q, t, i in steps:
        x, y = 30 + i * 108, 200 - i * 35
        col = [_T3, _G3, _B3, "#5b6b94"][i]
        s += f'<rect x="{x}" y="{y}" width="104" height="{250 - y}" rx="6" fill="{col}"/>' + _t3(x + 52, y + 22, q, 15, f="#fff", w="700") + _t3(x + 52, y + 40, t, 12, f="#fff", w="600")
    # granny square + flag at top
    s += f'<path d="M446 64 V12" stroke="{_N3}" stroke-width="3"/><path d="M446 12 L484 22 L446 32 Z" fill="{_G3}" stroke="{_N3}" stroke-width="1.5"/>'
    for k, (c, w) in enumerate([(_B3, 44), (_G3, 32), (_T3, 20), ("#fff", 8)]):
        s += f'<rect x="{406 - w / 2}" y="{42 - w / 2}" width="{w}" height="{w}" fill="{c}" stroke="{_N3}" stroke-width="1"/>'
    s += _t3(406, 82, "120-square blanket", 12, w="700") + _t3(150, 40, "One milestone a quarter", 14, w="700") + _t3(150, 60, "turns one big goal into four small ones", 12)
    return ('<svg viewBox="0 0 520 260" role="img" aria-label="Four steps rising to a flag: Q1 30 squares, Q2 60 squares, Q3 90 squares, Q4 join and border, finishing a 120-square granny blanket" '
            f'style="max-width:560px;width:100%">{s}</svg>')

GPL23_QUICK = f'''<div class="quick"><strong>Quick answer:</strong> this free 2027 goal planner prints on <strong>US Letter or A4</strong>: page 1 holds up to <strong>4 goals</strong> with a first step, an if-then plan and a milestone for each quarter, and page 2 is a <strong>monthly check-in</strong>. Type in the boxes and press print, or clear it for a blank copy to fill in by hand.</div>
<p class="note" style="margin-top:8px">Updated 18 December 2026. Also on this page: <a href="#smart">checkable goals</a>, <a href="#quarters">goals by quarter</a>, <a href="#if-then">if-then plans</a>, <a href="#habits">how long habits take</a> and <a href="#behind">falling behind</a>.</p>'''

GPL23_BODY = f'''<h2 id="smart">Turn a wish into a goal you can tick off</h2>
<p>The planner checks each goal as you type: it asks for a number or a finished thing, a done-by month and a first step. That's most of the SMART idea (specific, measurable, achievable, relevant, time-bound), first written up by George Doran in 1981.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Wish</th><th scope="col">Goal you can tick off</th></tr></thead><tbody>
<tr><td>Knit more</td><td><strong>Knit 4 sweaters by December</strong>, one a quarter</td></tr>
<tr><td>Use up my stash</td><td><strong>Use 20 balls from my stash by June</strong> before buying new yarn</td></tr>
<tr><td>Get better at crochet</td><td><strong>Learn 4 new stitches</strong>, one a quarter, with a swatch of each</td></tr>
<tr><td>Try junk journaling</td><td><strong>Make and fill one 6-signature journal by October</strong></td></tr>
<tr><td>Sell my makes</td><td><strong>Do 3 craft fairs</strong> and write down what sells at each</td></tr>
<tr><td>Read more</td><td><strong>Read 24 books</strong>: 2 a month</td></tr></tbody></table></div>
<h2 id="quarters">How do I split a big goal into quarters?</h2>
<p>Divide the finished thing by four, and remember the last quarter also holds the finishing: joining, borders, blocking or a cover. A quarter is about 13 weeks.</p>
<figure class="sb-fig" style="display:block;text-align:center;margin:16px 0">{_gpl23_svg()}<figcaption class="sub">A 120-square blanket is 30 squares a quarter: 2 or 3 a week</figcaption></figure>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Goal</th><th scope="col">Q1 (Jan to Mar)</th><th scope="col">Q2</th><th scope="col">Q3</th><th scope="col">Q4 (Oct to Dec)</th></tr></thead><tbody>
<tr><td><strong>120-square granny blanket</strong></td><td>30 squares</td><td>60 squares</td><td>90 squares</td><td>120, joined, border on</td></tr>
<tr><td><strong>4 sweaters</strong></td><td>Swatch, sweater 1</td><td>Sweater 2</td><td>Sweater 3</td><td>Sweater 4</td></tr>
<tr><td><strong>Fill a 6-signature junk journal</strong></td><td>Make it, fill 1</td><td>Fill 2 and 3</td><td>Fill 4 and 5</td><td>Fill 6, decorate the cover</td></tr>
<tr><td><strong>3 craft fairs</strong></td><td>Make stock, book fairs</td><td>Fair 1</td><td>Fair 2</td><td>Christmas fair</td></tr>
<tr><td><strong>24 books</strong></td><td>6 books</td><td>12</td><td>18</td><td>24</td></tr></tbody></table></div>
<p style="margin-top:14px">Help with the numbers: the <a href="{href("granny-square-blanket-calculator.html")}">granny square blanket calculator</a>, the <a href="{href("crochet-time-estimator.html")}">crochet time calculator</a> (hours a project takes), the <a href="{href("junk-journal-signature-calculator.html")}">signature calculator</a> and the <a href="{href("craft-fair-checklist.html")}">craft fair checklist</a>.</p>
<h2 id="if-then">Write an if-then plan for each goal</h2>
<p>An if-then plan says when and where you'll act: "If it's Sunday after dinner, then I crochet two squares." Researchers call these implementation intentions. A 2006 review of 94 studies (Gollwitzer and Sheeran) found they helped people reach their goals noticeably more often than goals alone, both getting started and staying on track. The planner has a "When and where" box for each goal so the plan prints next to it.</p>
<ul><li><strong>Tie it to something you already do</strong>: after the school run, with the first coffee, during a weekly TV show.</li>
<li><strong>Keep it small</strong>: 10 rows, one page, one listing photo. Small plans survive busy weeks.</li>
<li><strong>Plan for the snag</strong>: "If I'm too tired to knit, then I wind the next ball instead."</li></ul>
<h2 id="habits">How long does a new habit take?</h2>
<p>Longer than 21 days. In a University College London study (Lally and colleagues, 2009), it took about <strong>66 days on average</strong> for a daily habit to feel automatic, and from 18 days to more than 250 days for different people and habits. Missing a single day didn't set people back; being very on-and-off did. That's why the planner tracks habits by month: a mostly-ticked month is a win.</p>
<h2 id="behind">What if I fall behind?</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What happened</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td><strong>January went by and I did nothing</strong></td><td>Start from today. Move the Q1 milestone to the end of March and keep the year's goal</td></tr>
<tr><td><strong>Too many goals</strong></td><td>Keep 3 or 4. Park the rest in a "maybe later" box and look again at the mid-year check-in</td></tr>
<tr><td><strong>A goal no longer fits my life</strong></td><td>Rewrite it or drop it at the end of the quarter. It's a plan, not a contract</td></tr>
<tr><td><strong>I missed a habit day</strong></td><td>Do it the next day. One missed day doesn't undo a habit</td></tr>
<tr><td><strong>I forget to look at the planner</strong></td><td>Pin page 2 where you craft and set a phone reminder for the last Sunday of each month</td></tr>
<tr><td><strong>A big goal feels stuck</strong></td><td>Write a smaller next step that takes 15 minutes, and do it this week</td></tr></tbody></table></div>
<p class="note">Sources: if-then plans from the US National Cancer Institute's summary of Gollwitzer and Sheeran (2006); habit timing from UCL's report of Lally et al. (2009); SMART goals from Doran (1981). Read 18 December 2026. Tables and examples are ours.</p>'''

GPL23_FAQ = [
    ("How long does it take to form a habit?", "About 66 days on average in a UCL study, from 18 days to over 250 depending on the person and the habit. Missing one day didn't slow it down."),
    ("What is an if-then plan?", "A sentence that ties your goal to a time and place: if it's Sunday after dinner, then I crochet two squares. Studies find it makes people more likely to follow through."),
    ("How do I break a yearly goal into steps?", "Split the finished result into four quarterly milestones, then write the first step for this week. A 120-square blanket is 30 squares a quarter, or 2 to 3 a week."),
]
