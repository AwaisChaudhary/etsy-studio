# 25 Dec 2026 RECOVERY run 33: new blocks for /2027-goal-planner-printable (GPL33_*), exec'd from build.py right after rec32.py
# (so after rec23.py, before plan11.py builds the page). Patches GPL23_QUICK / GPL23_BODY / GPL23_FAQ in place.
# Sources (read 25 Dec 2026): Oscarsson, Carlbring, Andersson, Rozental (2020) PLOS ONE 15(12): e0234097 "A large-scale experiment
# on New Year's resolutions: approach-oriented goals are more successful than avoidance-oriented goals" (PMC7725288): 1,066 people,
# 55% of responders successful at one year, approach 58.9% vs avoidance 47.1%, top themes physical health 33%, weight loss 20%,
# eating habits 13%. Stockholm University news 7 Feb 2022 (rephrase "I will quit" as "I will start to"). Norcross, Ratzin, Payne (1988)
# J Subst Abuse 1(2):127-34 (PubMed 2980864): 200 resolvers, 77% kept pledges 1 week, 19% at 2 years. Pace maths and tables are ours.

def _gpl33_svg():
    s = f'<rect x="0" y="0" width="520" height="230" rx="12" fill="{_C3}"/>'
    s += _t3(260, 32, "Kept their resolution (Oscarsson et al., 2020)", 14, w="700")
    for i, (lab, sub, v, col) in enumerate([("Start-doing goals", "\u201cknit from my stash\u201d", 58.9, _T3), ("Stop-doing goals", "\u201cstop buying yarn\u201d", 47.1, _B3)]):
        y = 64 + i * 74
        w = 300 * v / 100
        s += _t3(20, y + 14, lab, 13, a="start", w="700") + _t3(20, y + 32, sub, 12, a="start", f="#5b6b94")
        s += f'<rect x="180" y="{y}" width="300" height="34" rx="6" fill="#fff" stroke="#c4cbe0"/>'
        s += f'<rect x="180" y="{y}" width="{w:.1f}" height="34" rx="6" fill="{col}"/>' + _t3(180 + w - 8, y + 22, f"{v}%", 14, a="end", f="#fff", w="700")
    s += _t3(260, 214, "Goals worded as something to start did better. Our own chart of the published figures.", 12, f="#5b6b94")
    return ('<svg viewBox="0 0 520 230" role="img" aria-label="Bar chart: 58.9 percent of people with start-doing goals and 47.1 percent with stop-doing goals kept their resolution" '
            f'style="max-width:560px;width:100%">{s}</svg>')

def _gpl33_pace_rows():
    # (goal, total, per) -> computed weekly/monthly pace over 2027 (365 days, 52.14 weeks)
    rows = [("Granny squares for a blanket", 120, "squares"), ("Projects in a year (52 in 52)", 52, "projects"),
            ("Temperature blanket rows", 365, "rows"), ("Books read", 24, "books"), ("Junk journal pages", 200, "pages"),
            ("Sweaters knitted", 6, "sweaters"), ("Etsy listings added", 100, "listings")]
    out = ""
    for g, n, u in rows:
        wk = n / (365 / 7)
        mo = n / 12
        wk_s = f"{wk:.1f}".rstrip("0").rstrip(".")
        mo_s = f"{mo:.1f}".rstrip("0").rstrip(".")
        out += f'<tr><td>{g}</td><td>{n}</td><td>{wk_s} {u} a week</td><td>{mo_s} a month</td></tr>'
    return out

GPL33_PACE = f'''<h2 id="pace">How much do I need to do each week?</h2>
<p>Divide what's left by the weeks you have left. A 120-square blanket over 2027 is about <strong>2.3 squares a week</strong>, or 10 a month. Use the pace calculator for your own goal: it gives a weekly and monthly target, the quarter milestones to copy into the planner, and if the year has started, whether you're ahead or behind.</p>
<div class="tool" style="margin:14px 0"><div class="sheet">
<div class="row2"><div class="field"><label for="gpp-n">Goal amount</label><input id="gpp-n" type="number" min="1" max="100000" step="any" value="120" inputmode="decimal"></div>
<div class="field"><label for="gpp-u">Of what</label><input id="gpp-u" type="text" maxlength="30" value="granny squares" autocomplete="off"></div></div>
<div class="row2"><div class="field"><label for="gpp-s">Start</label><input id="gpp-s" type="date" value="2027-01-01"></div>
<div class="field"><label for="gpp-e">Finish by</label><input id="gpp-e" type="date" value="2027-12-31"></div></div>
<div class="field"><label for="gpp-d">Done so far</label><input id="gpp-d" type="number" min="0" step="any" value="0" inputmode="decimal"></div>
<p class="sub">Works for anything you can count: squares, rows, pages, projects, books, listings or money saved. Nothing is sent anywhere.</p>
</div><div class="result" aria-live="polite" id="gpp-out"></div></div>
<div class="tbl-wrap"><table><thead><tr><th>Goal for 2027</th><th>Total</th><th>Pace</th><th>Monthly</th></tr></thead><tbody>
{_gpl33_pace_rows()}</tbody></table></div>
<p class="note">Our own maths: the total spread evenly over the 365 days of 2027 (52.1 weeks). Leave a spare week or two each quarter for holidays and busy spells.</p>
'''

GPL33_RES = f'''<h2 id="resolutions">Do New Year's resolutions work?</h2>
<p>More often than the jokes suggest. In a Stockholm study of <strong>1,066 people</strong> who made resolutions for the new year, <strong>55%</strong> of those who answered at the end of the year said they had kept theirs. An older US study that followed 200 people found that <strong>77%</strong> kept their pledge for the first week and <strong>19%</strong> were still going two years later. So most people do start well; the drop comes over months, which is why the planner has quarter milestones and a monthly check-in.</p>
<figure class="r31-fig" style="margin-left:0">{_gpl33_svg()}</figure>
<p>The clearest finding: say what you'll <strong>start</strong> doing, not what you'll stop. People whose resolutions were "approach" goals (do more of something) were successful <strong>58.9%</strong> of the time, against <strong>47.1%</strong> for "avoidance" goals (stop or cut out something). The most common resolutions were about physical health (33%), weight loss (20%) and eating habits (13%), but the same rewording works for craft and money goals.</p>
<div class="tbl-wrap"><table><thead><tr><th>Stop-doing goal</th><th>Rewrite it as a start-doing goal</th></tr></thead><tbody>
<tr><td>Stop buying yarn</td><td>Make 6 projects from my stash by June, then buy yarn for one new project</td></tr>
<tr><td>Stop starting new projects</td><td>Finish one work in progress each month, then cast on</td></tr>
<tr><td>Don't scroll every evening</td><td>Crochet for 20 minutes after dinner, phone in the other room</td></tr>
<tr><td>Stop underpricing my makes</td><td>Price every new listing with a calculator that includes my time</td></tr>
<tr><td>Don't let the journal sit empty</td><td>Add one page every Sunday morning</td></tr>
<tr><td>Spend less on supplies</td><td>Put the same amount in savings every payday and buy supplies from that pot</td></tr></tbody></table></div>
<p>Pricing your makes properly is a goal the free <a href="{href("how-to-price-crochet-items.html")}">crochet pricing calculator</a> makes easy, and a stash goal goes faster with the <a href="{href("yarn-yardage-calculator.html")}">yarn yardage calculator</a> to see what's left in each ball.</p>
<p class="note">Sources: Oscarsson, Carlbring, Andersson and Rozental (2020), PLOS ONE, "A large-scale experiment on New Year's resolutions"; Stockholm University news, 7 February 2022; Norcross, Ratzin and Payne (1988), Journal of Substance Abuse. Read 25 December 2026. Success in the Stockholm study was people's own rating. The rewrite examples are ours.</p>
'''

GPL23_QUICK = GPL23_QUICK.replace("Updated 18 December 2026. Also on this page: <a href=\"#smart\">checkable goals</a>, <a href=\"#quarters\">goals by quarter</a>,",
                                  "Updated 25 December 2026. Also on this page: <a href=\"#smart\">checkable goals</a>, <a href=\"#quarters\">goals by quarter</a>, <a href=\"#pace\">a weekly pace calculator</a>, <a href=\"#resolutions\">do resolutions work?</a>,")
assert "#pace" in GPL23_QUICK
_i33 = GPL23_BODY.index('<h2 id="if-then">')
GPL23_BODY = GPL23_BODY[:_i33] + GPL33_PACE + GPL23_BODY[_i33:] + GPL33_RES
GPL23_FAQ = GPL23_FAQ + [
    ("Do New Year's resolutions work?", "Often, yes. In a Stockholm study of 1,066 people, 55% of those who answered a year later said they had kept their resolution. Goals worded as something to start did better than goals to stop something: 58.9% against 47.1%."),
    ("Should I write a goal as something to stop or something to start?", "Something to start. Instead of 'stop buying yarn', write 'make 6 projects from my stash by June'. In the Stockholm study, start-doing goals were kept more often than stop-doing goals."),
    ("How do I work out how much to do each week for a yearly goal?", "Divide what's left by the weeks left. 120 squares over the 52 weeks of 2027 is about 2.3 a week; if you start in February, it's about 2.5. The pace calculator on this page does it for any goal and dates."),
]
