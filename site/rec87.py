# 1 Jan 2027 RECOVERY run 87: improve /cast-on-calculator (exec'd from build.py just before the cast-on page() call).
# Patches co (page body) and co_faq in place. Drawing, tables, cable adjuster and wording are ours.
# Sources (read 1 Jan 2027): Wikipedia "Gauge (textile crafts)" (ribbing and cable patterns pull in, giving more stitches over the same
# width than stockinette, garter or seed; swatch ideally in the garment's stitch pattern; changing needle size is the best way to change
# gauge); Wikipedia "Ribbing (knitting)" (rib contracts sideways; 1x1 more elastic than 2x2; some cables pull in more than rib, so a rib
# border can flare); Ysolda "How to knit a swatch" (13 May 2021: swatch the stitch pattern; cables draw in, lace is looser; edge stitches
# distort, so cast on more than the gauge count); Modern Daily Knitting "Ask Patty: grab bag" (Patty Lyons, 25 Mar 2020: no single
# formula for cables; swatch and measure the cable, subtract its width, turn the rest into stitches; 12-st cable 1.75 in wide, 4.5 sts/in,
# three cables in 18 in -> 94 sts not 81; pinned-out swatches can give a false gauge); Berroco blog "Cast on a large number of stitches"
# (31 Jan 2018, mod. 22 Mar 2025: marker every 20; count from the last marker; leave markers for a few rows; long-tail edge can be
# unstretchy, cast on with a larger needle then switch; fixed a short section on the first stockinette row); We Are Knitters "Tips for
# casting on a lot of stitches" (mod. 28 May 2024: marker every 10 or 20); Knotions "Counting while casting on" (mod. 11 Oct 2026:
# marker every 25 or so; last group may differ; recount on the first row). Problems table is our guidance, labelled.
_N87, _B87, _T87, _G87 = "#1f2a44", "#b8326a", "#2f8f8a", "#f4a823"


def _tx87(x, y, t, s=17, a="middle", f=_N87, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _count87_svg():
    """A needle with cast-on loops in groups, a ring marker between groups, group counts underneath and a running total."""
    s = '<rect width="640" height="250" fill="#fff"/>'
    y = 110
    s += f'<line x1="20" y1="{y}" x2="600" y2="{y}" stroke="#8a7a5c" stroke-width="8" stroke-linecap="round"/>'
    s += f'<path d="M600 {y - 4} l26 4 l-26 4 z" fill="#8a7a5c"/>'
    groups = [(20, "20"), (20, "20"), (20, "20"), (20, "20"), (14, "14")]
    x = 40
    for gi, (n, lab) in enumerate(groups):
        shown = 6 if n == 20 else 4
        x0 = x
        for i in range(shown):
            s += f'<ellipse cx="{x}" cy="{y}" rx="7" ry="22" fill="none" stroke="{_B87}" stroke-width="3.5"/>'
            x += 16
        x1 = x - 16
        s += _tx87((x0 + x1) / 2, y + 62, lab, 30, "middle", _N87, "700")
        if gi < len(groups) - 1:
            x += 6
            s += f'<circle cx="{x}" cy="{y}" r="14" fill="none" stroke="{_T87}" stroke-width="5"/>'
            x += 24
    s += _tx87(320, 40, "a marker every 20 stitches", 28, "middle", _T87)
    s += _tx87(320, 228, "20 + 20 + 20 + 20 + 14 = 94", 26, "middle", "#4a5470", "600")
    return ('<figure class="ts-fig" style="margin:16px 0"><svg style="max-width:600px" viewBox="0 0 640 250" role="img" aria-label="Cast-on '
            'stitches on a needle split into groups by ring stitch markers: four groups of 20 and a last group of 14, making 94 stitches.">' + s +
            '</svg><figcaption class="note">Our drawing (loops not to scale): slip a marker on after every 20 stitches, so you only ever recount '
            'the last group.</figcaption></figure>')


_t87 = lambda rows: "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)

_co87_pat = '''<h2 id="stitch-pattern">Does the stitch pattern change how many stitches to cast on?</h2>
<p><strong>Short answer:</strong> yes. Rib and cables pull the fabric in, so they need more stitches for the same width than stockinette, garter or seed stitch, and lace opens out. Swatch in the stitch you'll actually use and put that gauge in the calculator.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch</th><th scope="col">What it does to the width</th><th scope="col">What to do</th></tr></thead><tbody>
''' + _t87([
    ("Stockinette, garter, seed", "Close to the ball band gauge", "Use your swatch as it is. Stockinette curls at the edges, so scarves and blankets usually get a garter or seed border."),
    ("1x1 or 2x2 rib", "Pulls in a lot sideways; 1x1 is stretchier than 2x2", "Swatch the rib and measure it the way it will be worn (relaxed for a scarf, a little stretched for a cuff)."),
    ("Cables", "Pull in, sometimes even more than rib", "Measure the cable panel on a swatch and use the cable adjuster below."),
    ("Lace", "Looser, and grows when blocked", "Swatch, wash and block the swatch before you measure it."),
    ("Mixed (rib border, cable body)", "Each part has its own gauge", "Pick a count that suits every repeat, and expect a rib border below a cable to flare a little if the cable pulls in more."),
]) + '''</tbody></table></div>
<p class="note" style="margin-top:12px">From the Craft Yarn Council and gauge guidance listed in the box at the end of the page; the "what to do" column is our own advice.</p>
'''

_co87_cab = '''<h2 id="cables">How many extra stitches for cables?</h2>
<p><strong>Short answer:</strong> there's no fixed number, because every cable pulls in by a different amount. Knit a swatch with the cable and some plain stitches either side, measure how wide the cable panel is, take that off your target width, turn what's left into stitches at your plain gauge, then add the cable stitches back.</p>
<p>For example, three 12-stitch cables that each measure 1.75 in on an 18 in wide piece at 4.5 stitches per inch: 18 - (3 × 1.75) = 12.75 in of plain fabric, which is about 58 stitches, plus 36 cable stitches = <strong>94 stitches</strong>. Plain maths (18 × 4.5) would have said 81, and the piece would have come out about 3 in too narrow.</p>
<div class="tool" style="margin:14px 0"><div class="sheet">
<h3 style="margin-top:0">Cable adjuster</h3>
<div class="row2"><div class="field"><label for="cca-w">Width you want</label><input type="number" id="cca-w" value="18" min="1" max="200" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="cca-u">Unit</label><select id="cca-u"><option value="in">inches</option><option value="cm">cm</option></select></div></div>
<div class="row2"><div class="field"><label for="cca-g">Plain stitches in your swatch</label><input type="number" id="cca-g" value="18" min="2" max="60" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="cca-gu">Measured over</label><select id="cca-gu"><option value="4">4 in</option><option value="10">10 cm</option></select></div></div>
<div class="row2"><div class="field"><label for="cca-n">Number of cables</label><input type="number" id="cca-n" value="3" min="1" max="30" step="1" inputmode="numeric"></div>
<div class="field"><label for="cca-c">Stitches in each cable panel</label><input type="number" id="cca-c" value="12" min="2" max="80" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="cca-cw">Each cable measures (same unit as the width)</label><input type="number" id="cca-cw" value="1.75" min="0.25" max="40" step="0.05" inputmode="decimal"></div><div class="field"></div></div>
</div><div class="result" aria-live="polite" id="cca-out"></div></div>
<p>Then round to any repeat your pattern needs, and add edge stitches if you like a slipped edge. Measure the cable on a washed, unpinned swatch, because stretching it on the mat makes it look wider than it will be.</p>
'''

_co87_count = '''<h2 id="counting">How to count a big cast-on without losing track</h2>
<p><strong>Short answer:</strong> slip a stitch marker onto the needle after every 20 stitches (or 10, or 25, whatever divides your total easily). If you lose count, you only recount back to the last marker. Leave the markers in for the first few rows and check the count again.</p>
''' + _count87_svg() + '''
<ol><li>Pick a group size that fits your number: 20s for 94 or 140 stitches, 25s for 250.</li>
<li>Cast on one group, count it, slip on a marker, and carry on. Thin markers, scrap yarn loops or hair elastics all work.</li>
<li>The last group can be a few short or over: that's your odd remainder (14 in the drawing).</li>
<li>Count the groups again on the first row. If a group is one or two off in a plain section, add or decrease a stitch there on the first row instead of casting on again.</li></ol>
<p>For the tail, use the 10-wrap trick in the section below, or cast on with both ends of the ball so the tail can't run out.</p>
'''

_co87_fix = '''<h2 id="problems">Cast-on problems and fixes</h2>
<p><strong>Short answer:</strong> a tight edge needs a bigger needle just for the cast-on, and a piece that comes out the wrong width almost always means the gauge changed, so swatch again in the real stitch.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>
''' + _t87([
    ("Cast-on edge tight, won't stretch", "Long-tail stitches pulled too snug", "Cast on with a needle a size or two bigger (or the body needle), then switch to the smaller one"),
    ("Edge loose and loopy", "Stitches left slack or spaced far apart", "Snug each stitch against the needle, not tight; keep them close together as you go"),
    ("Piece narrower than planned", "Rib or cables pulling in, or tighter gauge than the swatch", "Swatch in the real stitch; for cables use the cable adjuster above"),
    ("Piece wider than planned", "Swatch measured pinned out or stretched", "Measure a washed swatch lying flat and unpinned"),
    ("One or two stitches off", "Miscount", "Fix it on the first row with an increase or decrease in a plain section"),
    ("Ran out of tail near the end", "Tail guessed too short", "Pull out and use the 10-wrap estimate below, or cast on with both ends of the ball"),
    ("Rib doesn't line up at both edges", "Count doesn't suit the repeat", "Use the calculator's stitch pattern option so the number is a multiple plus the extras"),
    ("Twist in a round cast-on", "Stitches spiralled round the needle before joining", "Undo the join and straighten them; see how to knit in the round"),
]) + '''</tbody></table></div>
<p class="note" style="margin-top:12px">Our own guidance, drawn from the sources in the box below.</p>
'''

_co87_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> gauges are the middle of each Craft Yarn Council '
             'range on the ball band. How rib, cables and lace change gauge was checked against Wikipedia\'s gauge and ribbing articles and Ysolda\'s '
             'swatch guide; the cable method and worked example follow Patty Lyons in Modern Daily Knitting; counting and cast-on tension tips against '
             'Berroco, We Are Knitters and Knotions. The tail lengths, tables of advice and problem fixes are our own estimates and guidance. The '
             'calculators, drawing and tables are ours. Last checked 1 January 2027.</div>\n')

# 1. updated line + jump links after the quick answer
_q = co.index('</div>', co.index('<div class="quick">')) + 6
co = co[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 1 January 2027. Also on this page: '
                '<a href="#stitch-pattern">how the stitch changes the count</a>, <a href="#cables">extra stitches for cables</a>, '
                '<a href="#counting">counting a big cast-on</a> and <a href="#problems">problems and fixes</a>.</p>') + co[_q:]
# 2. stitch pattern + cables + counting before the tail section
_i = co.index('<h2>How long a tail for a long-tail cast on?</h2>')
co = co[:_i] + _co87_pat + _co87_cab + _co87_count + co[_i:]
# 3. problems table + box before the crochet chains section
_i = co.index('<h2>How many chains for crochet?</h2>')
co = co[:_i] + _co87_fix + co[_i:]
_i = co.index('<p>What next? Check your needle size')
co = co[:_i] + _co87_box + co[_i:]
co = co.replace('the 10-wrap trick in the section below', 'the 10-wrap trick in the tail section below')
co = co.replace("Pull out and use the 10-wrap estimate below", "Pull out and use the 10-wrap estimate in the tail section")
assert all(x in co for x in ('id="stitch-pattern"', 'id="cables"', 'id="cca-w"', 'id="counting"', 'id="problems"', "Updated 1 January 2027", "Last checked 1 January 2027"))
assert co.count('id="problems"') == 1

co_faq += [
    ("How many extra stitches do I need for cables?", "It depends on the cable. Swatch it, measure the cable panel, subtract its width from the width you want, turn the rest into stitches at your plain gauge and add the cable stitches back. Three 12-stitch cables 1.75 in wide in an 18 in piece at 4.5 stitches per inch need 94 stitches, not 81."),
    ("Does ribbing need more stitches than stockinette?", "Yes, for the same relaxed width. Rib pulls in sideways, and 2x2 rib is less stretchy than 1x1. Swatch the rib and measure it as it will be worn, then use that gauge."),
    ("How do I count a lot of cast-on stitches?", "Slip a stitch marker on after every 20 stitches (or 10 or 25). If you lose count you only recount the last group. Leave the markers in for a few rows and check the total again on the first row."),
    ("Why is my cast-on edge so tight?", "The long-tail stitches are pulled too snug. Cast on with a needle one or two sizes bigger, or the body needle, then change to the smaller needle for the first row or the rib."),
]
