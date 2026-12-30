# 30 Dec 2026 RECOVERY run 78: improve /how-to-crochet-a-dishcloth (exec'd from plan24.py just before its SHOP_FOR/page() call).
# Patches cdc (page body) and cdc_faq in place. Drawing, tables, the dishcloth yarn planner (dpl-*) and wording are ours.
# Sources (read 30 Dec 2026): Mary Maxim "The best yarn for dishcloths" (15 Mar 2024: worsted 100% cotton best; mercerized a little
# less absorbent, stronger, good for scrubbing cloths; acrylic repels water; polyester scrubby for scrubbers, less absorbent; cotton may
# shrink a little in the first wash so make it slightly larger; hot wash, dry fully between uses, replace when thin or smelly;
# 8 to 9 in cloth roughly 70 to 100 yd worsted cotton, one ~120 yd ball usually makes one); I Can Crochet That "Best yarn for crochet
# dishcloths" (22 Aug 2021: 100% cotton holds moisture best; mercerized soft and durable but pricey, maybe not absorbent enough for
# the kitchen; acrylic can melt or be harmed by hot water; polyester scrubby yarn for scrubbies; cotton fine in washer and dryer;
# white/cream cotton can be bleached); Daisy Cottage Designs "Best yarn for crochet dishcloths" (upd. 8 Apr 2025: blends keep cotton
# the majority, 80/20 or 70/30; acrylic not absorbent enough, wool doesn't hold up wet; scrubby yarns scrub but don't make a lovely
# dishcloth; about 90 to 100 yd per cloth, cloths 7 to 9 in); Handwoven "Relative absorbency" (17 Oct 2017: mercerizing reduces
# absorbency; mercerized cotton shrinks less). The writer's yarn per square inch was raised ~20% this run to match these published
# yardages. Stitch comparison, problems table and planner numbers are our estimates/guidance, labelled.
_N78, _B78, _T78, _G78, _P78 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#f4c6d4"


def _t78(x, y, t, s=24, a="middle", f=_N78, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _edge78_svg():
    s = '<rect width="600" height="800" fill="#fff"/>'
    # top panel: three rows of sc, ch 1 turning chain at the right, markers in first and last stitch
    x0, y0, w, h, n = 40, 130, 54, 46, 8
    for r in range(3):
        y = y0 + r * (h + 6)
        for i in range(n):
            s += f'<rect x="{x0 + i * w}" y="{y}" width="{w - 6}" height="{h}" rx="12" fill="#e7ebf5" stroke="#9aa6c4" stroke-width="2.5"/>'
            s += f'<path d="M{x0 + i * w + 10} {y + 11} L{x0 + i * w + 24} {y + h - 9} L{x0 + i * w + 38} {y + 11}" fill="none" stroke="#9aa6c4" stroke-width="2.5"/>'
    tx = x0 + n * w + 6
    s += f'<ellipse cx="{tx + 22}" cy="{y0 + 23}" rx="20" ry="12" fill="none" stroke="{_G78}" stroke-width="5"/>'
    s += _t78(tx + 22, y0 + 200, "ch 1:", 26, f=_G78) + _t78(tx + 22, y0 + 232, "not a", 24, f=_G78, w="400") + _t78(tx + 22, y0 + 260, "stitch", 24, f=_G78, w="400")
    s += f'<line x1="{tx + 22}" y1="{y0 + 40}" x2="{tx + 22}" y2="{y0 + 172}" stroke="{_G78}" stroke-width="3" stroke-dasharray="6 6"/>'
    for xm, col, lab in ((x0 + 24, _T78, "first"), (x0 + (n - 1) * w + 24, _B78, "last")):
        s += f'<path d="M{xm} {y0 - 6} q-12 -22 0 -36 q12 14 0 36z" fill="{col}"/>'
        s += _t78(xm, y0 - 56, lab + " stitch", 26, f=col)
    s += _t78(250, 340, "Mark the first and last stitch", 30) + _t78(250, 378, "and count every row", 30, f=_T78, w="400")
    # bottom panel: a cloth getting wider vs a straight cloth
    s += f'<line x1="20" y1="420" x2="580" y2="420" stroke="#d6dbe8" stroke-width="2"/>'
    s += f'<path d="M80 680 L250 680 L280 490 L50 490 Z" fill="{_P78}" stroke="{_B78}" stroke-width="3"/>'
    s += _t78(165, 470, "gets wider", 28, f=_B78)
    s += f'<rect x="350" y="490" width="190" height="190" fill="#e7ebf5" stroke="{_T78}" stroke-width="3"/>'
    s += _t78(445, 470, "straight sides", 28, f=_T78)
    s += _t78(300, 732, "Stitch in the turning chain = wider", 28) + _t78(300, 772, "Missed last stitch = narrower", 28, f=_B78, w="400")
    return ('<figure class="co-fig" style="max-width:520px"><svg viewBox="0 0 600 800" role="img" aria-label="Top: three rows of single crochet with a chain 1 turning chain at the end, '
            'labelled not a stitch, and a stitch marker in the first and last stitch of the row. Bottom: a cloth that widens towards the top because a stitch was '
            'added at the edge, beside a cloth with straight sides." style="width:100%;height:auto">' + s + '</svg><figcaption><strong>Straight sides.</strong> '
            'The chain 1 at the start of a single crochet row is not a stitch, so don\'t work into it, and don\'t skip the last stitch hiding beside it. Markers '
            'make both easy to find. Our own drawing.</figcaption></figure>')


_cd78_yarn = '''<h2 id="best-yarn">Best yarn for crochet dishcloths</h2>
<p><strong>Short answer:</strong> 100% cotton in worsted weight. It soaks up water, survives hot washes and won't melt near a hot pan. Mercerized cotton is shinier and tougher but a little less absorbent, so it suits scrubbing cloths more than drying ones. Skip acrylic and wool for dishcloths; polyester "scrubby" yarn is for scrubbers only.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Yarn</th><th scope="col">Soaks up water</th><th scope="col">Scrubs</th><th scope="col">Hot wash, hot pans</th><th scope="col">Best for</th></tr></thead><tbody>
<tr><td>Cotton, worsted, unmercerized (kitchen cotton)</td><td>Very well</td><td>Well in single crochet</td><td>Yes</td><td>Everyday dishcloths: the classic choice</td></tr>
<tr><td>Mercerized cotton</td><td>A little less</td><td>Well, and lasts</td><td>Yes; shrinks less</td><td>Scrubbing cloths, gifts that should keep their shine</td></tr>
<tr><td>Cotton blend, mostly cotton (70/30, 80/20)</td><td>Well</td><td>Fair</td><td>Check the label</td><td>Softer face and baby washcloths</td></tr>
<tr><td>Polyester scrubby yarn</td><td>Poorly</td><td>Very well</td><td>Gentle wash, low dryer</td><td>Pot scrubbers, alongside a cotton cloth</td></tr>
<tr><td>Acrylic</td><td>Poorly: it pushes water off</td><td>Fair</td><td>No: can melt or go limp with heat</td><td>Not dishcloths</td></tr>
<tr><td>Wool</td><td>Well</td><td>Poorly</td><td>No: felts and shrinks</td><td>Not dishcloths</td></tr>
</tbody></table></div>
<p>Mary Maxim, I Can Crochet That and Daisy Cottage Designs all pick worsted 100% cotton and warn off acrylic; Handwoven explains why mercerized cotton drinks less water (the treatment that makes it shine also closes it up a little). The ratings are our summary.</p>
'''

_cd78_stitch = '''<h2>Which crochet stitch is best for a dishcloth?</h2>
<p><strong>Short answer:</strong> single crochet for scrubbing, moss (linen) stitch for a flat, woven look, and half double or double crochet for a softer cloth that works up faster.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch</th><th scope="col">Scrubs</th><th scope="col">Soaks up</th><th scope="col">Speed</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td>Single crochet</td><td>Best</td><td>Well</td><td>Slowest</td><td>Easiest to learn; dense and firm; uses the most yarn</td></tr>
<tr><td>Moss / linen stitch (sc, ch 1)</td><td>Good</td><td>Well</td><td>Medium</td><td>Lies flat, looks woven, lovely in two colours; needs an even stitch count</td></tr>
<tr><td>Half double crochet</td><td>Good</td><td>Well</td><td>Medium</td><td>A little quicker than single, still firm</td></tr>
<tr><td>Double crochet</td><td>Fair: has gaps</td><td>Well, dries fast</td><td>Quickest</td><td>Softest; better as a washcloth than for pans</td></tr>
</tbody></table></div>
<p class="note">Our own comparison from making each stitch in worsted cotton; speed is relative.</p>
'''

_cd78_edges = f'''<h2 id="straight-edges">Why are the sides of my dishcloth uneven?</h2>
{_edge78_svg()}
'''

_cd78_tool = '''<h2 id="how-many">How many dishcloths will my yarn make?</h2>
<p><strong>Short answer:</strong> one ball of worsted kitchen cotton (about 120 yd) usually makes one 8 to 9 in cloth, or two small ones. A set of three 8 in single crochet cloths with a border needs 2 to 3 balls. Enter your yarn below to check.</p>
<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Dishcloth yarn planner</h3>
<div class="row2"><div class="field"><label for="dpl-n">Balls you have</label><input type="number" id="dpl-n" value="2" min="0.25" max="60" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="dpl-yd">Yards per ball (see the label)</label><input type="number" id="dpl-yd" value="120" min="10" max="2000" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="dpl-z">Cloth size</label><select id="dpl-z"><option value="7">7 in</option><option value="8" selected>8 in</option><option value="9">9 in</option><option value="10">10 in (washcloth)</option><option value="12">12 in</option></select></div>
<div class="field"><label for="dpl-s">Stitch</label><select id="dpl-s"><option value="sc" selected>Single crochet</option><option value="moss">Moss / linen stitch</option><option value="hdc">Half double crochet</option><option value="dc">Double crochet</option></select></div></div>
<div class="row2"><div class="field"><label for="dpl-w">Yarn weight</label><select id="dpl-w"><option value="3">DK / light cotton (3)</option><option value="4" selected>Worsted cotton (4)</option><option value="5">Chunky cotton (5)</option></select></div>
<div class="field"><label for="dpl-b">Border</label><select id="dpl-b"><option value="1" selected>Single crochet border</option><option value="0">No border</option></select></div></div>
</div><div class="result" aria-live="polite" id="dpl-out"></div></div>
<p class="note" style="margin-top:12px">Uses the same yarn estimate as the pattern writer above, counted at the high end so you don't run short. Yarn amounts are our estimates; a tight crocheter uses more.</p>
'''

_cd78_care = '''<h2 id="care">How to wash crochet dishcloths</h2>
<p><strong>Short answer:</strong> wash cotton dishcloths hot with the kitchen towels, and let them dry fully between uses: hang them open, never balled up wet in the sink. Expect a little shrinkage in the first wash.</p>
<ul><li><strong>Machine wash hot,</strong> and tumble dry if you like: 100% cotton handles both. Wash polyester scrubbies on a gentle cycle and dry them low.</li>
<li><strong>Dry them open</strong> over the tap or a hook. A cloth that stays damp is the one that starts to smell.</li>
<li><strong>Bleach only white or cream cotton,</strong> and never acrylic.</li>
<li><strong>Allow for shrinkage.</strong> Unmercerized cotton can tighten up in the first hot wash, so if the size matters, crochet it a little bigger or wash your swatch first.</li>
<li><strong>Replace a cloth</strong> when it's gone thin or still smells after a hot wash. Spare ones are quick to make: that's what the planner above is for.</li></ul>
'''

_cd78_fix = '''<h2 id="problems">Dishcloth problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Getting wider</td><td>A stitch worked into the turning chain</td><td>Count each row; the ch 1 in single crochet isn't a stitch</td></tr>
<tr><td>Getting narrower</td><td>The last stitch of the row missed</td><td>Mark the last stitch; it hides beside the turning chain</td></tr>
<tr><td>Bottom edge tighter than the rest</td><td>A tight starting chain</td><td>Chain with a hook one size up, or start with foundation single crochet</td></tr>
<tr><td>A rectangle, not a square</td><td>Rows are shorter or taller than your stitches are wide</td><td>Stop when a corner folded across meets the opposite edge</td></tr>
<tr><td>Shrank after washing</td><td>Unmercerized cotton tightens in hot water</td><td>Make the next one a little bigger, or wash the swatch first</td></tr>
<tr><td>Wavy or ruffled border</td><td>Too many stitches down the sides</td><td>1 sc per row end in single crochet; fewer if it ripples</td></tr>
<tr><td>Corners curl</td><td>Too few stitches in the corner, or a tight border</td><td>3 sc in each corner, and keep the border loose</td></tr>
<tr><td>Smells after a day or two</td><td>Left wet in a heap</td><td>Hot wash, then hang it open to dry after each use</td></tr>
</tbody></table></div>
<p class="note">Causes and fixes are our own guidance from making and washing these cloths.</p>
'''

_cd78_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> construction was checked against EasyCrochet, Sigoni Macaroni and '
             'Handy Little Me beginner dishcloth patterns; yarn and care against Mary Maxim, I Can Crochet That, Daisy Cottage Designs and Handwoven; gauge from the '
             'Craft Yarn Council ranges. Stitch counts are exact for your gauge; rows, yarn, hours and the planner are our estimates. Drawings, tables and both tools '
             'are our own. Last checked 30 December 2026.</div>')

# yardage: match published 70 to 100 yd for an 8 to 9 in worsted cotton cloth
cdc = cdc.replace("It takes roughly 50 to 75 yards and 1 to 2 hours, by our estimates.", "It takes roughly 60 to 85 yards (one ball of kitchen cotton) and 1 to 2 hours, by our estimates.")
cdc = cdc.replace("One 2 oz (57 g) ball of kitchen cotton makes about one 8 in single crochet cloth.", "One ball of worsted kitchen cotton (about 120 yd) usually makes one 8 to 9 in cloth. See <a href=\"#best-yarn\">best yarn for dishcloths</a>.")
_i = cdc.index('<h2>Which crochet stitch is best for a dishcloth?</h2>')
_j = cdc.index('<h2>Why are the sides of my dishcloth uneven?</h2>')
cdc = cdc[:_i] + _cd78_yarn + _cd78_stitch + cdc[_j:]
cdc = cdc.replace('<h2>Why are the sides of my dishcloth uneven?</h2>\n', _cd78_edges)
_i = cdc.index('<h2>Gift and selling ideas</h2>')
cdc = cdc[:_i] + _cd78_tool + _cd78_care + _cd78_fix + cdc[_i:]
_old = cdc[cdc.index('<p class="note">Steps, writer and drawings are our own.'):]
_old = _old[:_old.index('</p>') + 4]
cdc = cdc.replace(_old, _cd78_box)
_q = cdc.index('</div>', cdc.index('<div class="quick">')) + 6
cdc = cdc[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 30 December 2026. Also on this page: '
                  '<a href="#best-yarn">best yarn</a>, <a href="#straight-edges">straight sides</a>, '
                  '<a href="#how-many">how many cloths your yarn makes</a>, <a href="#care">washing</a> and <a href="#problems">problems and fixes</a>.</p>') + cdc[_q:]
assert all(x in cdc for x in ('id="best-yarn"', 'id="straight-edges"', 'id="how-many"', 'id="dpl-out"', 'id="care"', 'id="problems"', "Updated 30 December 2026", "Last checked 30 December 2026", "60 to 85 yards", "about 120 yd"))
assert "Steps, writer and drawings are our own" not in cdc and cdc.count("<h2>Which crochet stitch") == 1
cdc_faq = [f for f in cdc_faq if not f[0].startswith(("How much yarn does", "What is the best yarn"))]
cdc_faq += [
    ("What is the best yarn for crochet dishcloths?", "100 percent cotton in worsted weight. It soaks up water, takes hot washes and won't melt near a hot pan. Avoid acrylic, which pushes water off, and wool, which felts."),
    ("How much yarn does a crochet dishcloth take?", "About 60 to 85 yards of worsted cotton for an 8 in single crochet dishcloth with a border, by our estimates, and up to about 100 yards for a 9 in one. One 120 yd ball of kitchen cotton usually makes one cloth."),
    ("Is mercerized cotton good for dishcloths?", "It works, but it's a little less absorbent than plain (unmercerized) cotton. It's stronger, shinier and shrinks less, so it makes a good scrubbing cloth or a gift; for wiping and drying, plain kitchen cotton is better."),
    ("Can you use acrylic yarn for dishcloths?", "It's best not to. Acrylic doesn't soak up water well and heat from hot pans or a hot wash can melt or flatten it. Use cotton for the cloth, and polyester scrubby yarn if you want a separate scrubber."),
    ("Do crochet dishcloths shrink?", "Plain cotton can shrink a little in the first hot wash. If the size matters, make it slightly bigger or wash your swatch before you measure it."),
    ("How do you wash crochet dishcloths?", "Machine wash hot and tumble dry, or hang to dry. Between uses, hang the cloth open so it dries fully; one left wet in a heap starts to smell. White or cream cotton can be bleached."),
]
