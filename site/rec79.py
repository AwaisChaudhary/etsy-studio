# 31 Dec 2026 RECOVERY run 79: improve /how-to-knit-a-dishcloth (exec'd from plan24.py just before its SHOP_FOR/page() call).
# Patches kdc (page body) and kdc_faq in place. Drawing, tables, the half-way yarn checker (kdh-*) and wording are ours.
# Sources (read 31 Dec 2026): Utah State University Extension "Diagonal knit dishcloth" (1-2 oz worsted cotton, US 8 needles,
# 8 sts = 2 in, increase with a yo every row to 50 sts, decrease k2, k2tog, yo, k2tog, knit to end; finished 9 in square; cotton is
# absorbent, stronger wet than dry, machine washable); The Make Your Own Zone "My favorite knit dishcloth" (upd. 24 May 2026: 100%
# cotton, US 7 / 4.5 mm, cast on 4, k2, yo, knit to end until 50 sts, then k1, k2tog, yo, k2tog, knit to end until 4 remain,
# about 9 in square); AllFreeKnitting "Grandma's Favorite Dishcloth" (worsted (4), 4 to 4.5 mm needles); Knit Picks "DIY dishcloth"
# (worsted cotton, US 7 or 8, about 100 yd listed, less than one ball per cloth); Lily Sugar'n Cream solids sold as 2.5 oz / 71 g
# balls (Walmart, Dick Blick listings), about 120 yd (Mary Maxim, read 30 Dec run 78). Yarn/care facts shared with run 78's
# sources (Mary Maxim, I Can Crochet That, Daisy Cottage Designs, Handwoven). The weigh-at-halfway method is geometry (the increase
# half of a diagonal cloth uses half its yarn), our own guidance. Stitch comparison and problems table are our guidance, labelled.
_N79, _B79, _T79, _G79, _P79 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#f4c6d4"


def _t79(x, y, t, s=24, a="middle", f=_N79, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _half79_svg():
    s = '<rect width="600" height="780" fill="#fff"/>'
    # top panel: kitchen scale, ball at start vs now
    for cx, lab, g, col, r in ((160, "at the start", "71 g", _T79, 62), (440, "now", "35 g", _B79, 44)):
        s += f'<rect x="{cx - 95}" y="230" width="190" height="56" rx="12" fill="#e7ebf5" stroke="#9aa6c4" stroke-width="3"/>'
        s += f'<rect x="{cx - 50}" y="244" width="100" height="30" rx="6" fill="#fff" stroke="#9aa6c4" stroke-width="2"/>' + _t79(cx, 267, g, 22, f=col)
        s += f'<rect x="{cx - 80}" y="214" width="160" height="16" rx="6" fill="#d6dbe8"/>'
        s += f'<circle cx="{cx}" cy="{214 - r}" r="{r}" fill="{_P79}" stroke="{col}" stroke-width="4"/>'
        for k in range(3):
            s += f'<path d="M{cx - r + 10} {214 - r - 14 + k * 14} q{r - 10} {-18 + k * 6} {2 * r - 20} 0" fill="none" stroke="{col}" stroke-width="2.5" opacity=".7"/>'
        s += _t79(cx, 320, lab, 26, f=col)
    s += _t79(300, 70, "half used", 24, f=_G79) + f'<path d="M240 80 L360 80" stroke="{_G79}" stroke-width="3" marker-end="url(#a79)"/>'
    s += _t79(300, 372, "Half the ball gone? Start decreasing", 28)
    s += f'<line x1="20" y1="404" x2="580" y2="404" stroke="#d6dbe8" stroke-width="2"/>'
    # bottom panel: half-knitted diagonal cloth: cast-on corner bottom left, both side edges have eyelets, needle along the diagonal
    s += f'<path d="M120 700 L120 470 L350 700 Z" fill="{_P79}" stroke="{_N79}" stroke-width="3"/>'
    for i in range(8):
        s += f'<circle cx="134" cy="{682 - i * 26}" r="5" fill="#fff" stroke="{_N79}" stroke-width="2"/><circle cx="{138 + i * 26}" cy="686" r="5" fill="#fff" stroke="{_N79}" stroke-width="2"/>'
    s += f'<line x1="108" y1="458" x2="362" y2="712" stroke="{_G79}" stroke-width="9" stroke-linecap="round"/><circle cx="108" cy="458" r="9" fill="{_G79}"/>'
    s += f'<line x1="96" y1="470" x2="96" y2="700" stroke="{_T79}" stroke-width="5"/><line x1="86" y1="470" x2="106" y2="470" stroke="{_T79}" stroke-width="4"/><line x1="86" y1="700" x2="106" y2="700" stroke="{_T79}" stroke-width="4"/>'
    s += _t79(58, 590, "8 in", 24, f=_T79) + _t79(120, 740, "cast-on corner", 22, f=_B79, w="400")
    s += _t79(300, 560, "needle", 22, "start", _G79)
    s += _t79(470, 600, "Measure a", 24, f=_T79) + _t79(470, 630, "side edge,", 24, f=_T79) + _t79(470, 660, "not the needle", 24, f=_T79, w="400")
    defs = f'<defs><marker id="a79" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="{_G79}"/></marker></defs>'
    return ('<figure class="co-fig" style="max-width:520px"><svg viewBox="0 0 600 780" role="img" aria-label="Top: a ball of cotton on a kitchen scale reads 71 grams at the start '
            'and 35 grams now, so half is used and it is time to start decreasing. Bottom: a half-knitted diagonal dishcloth, a triangle growing from the cast-on corner with '
            'little holes along both side edges and the needle along the diagonal; one side edge is measured at 8 inches." style="width:100%;height:auto">' + defs + s + '</svg>'
            '<figcaption><strong>When to start decreasing.</strong> The increase half and the decrease half of a diagonal cloth use the same yarn, so the moment half '
            'your ball is gone, the cloth is as big as that ball can make it. For a set size, measure a side edge (not along the needle) instead. Our own drawing.</figcaption></figure>')


_kd79_tool = f'''<h2 id="when-to-decrease">When do I start decreasing on a diagonal dishcloth?</h2>
<p><strong>Short answer:</strong> when a side edge (not the needle) measures the size you want, usually at about 44 to 50 stitches for an 8 to 9 in cloth in worsted cotton. Using up one ball? Weigh it: once half is gone, start decreasing and the yarn will just last.</p>
{_half79_svg()}
<div class="tool" style="margin-top:18px"><div class="sheet">
<h3 style="margin-top:0">Half-way yarn checker</h3>
<p class="sub" style="margin-top:0">For the diagonal cloth, part way through the increase rows. Weigh your ball on a kitchen scale.</p>
<div class="row2"><div class="field"><label for="kdh-a">Ball weight at the start (g)</label><input type="number" id="kdh-a" value="71" min="10" max="500" step="1" inputmode="numeric"></div>
<div class="field"><label for="kdh-b">Ball weight now (g)</label><input type="number" id="kdh-b" value="62" min="0" max="500" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="kdh-k">Stitches on the needle now</label><input type="number" id="kdh-k" value="30" min="6" max="200" step="1" inputmode="numeric"></div>
<div class="field"><label for="kdh-y">Yarn</label><select id="kdh-y"><option value="3">DK / light cotton (3)</option><option value="4" selected>Worsted cotton (4)</option><option value="5">Chunky cotton (5)</option></select></div></div>
</div><div class="result" aria-live="polite" id="kdh-out"></div></div>
<p class="note" style="margin-top:12px">The checker keeps 3 g back for weaving in ends. Sizes use a typical gauge for the yarn, so they're estimates; your tape measure wins.</p>
'''

_kd79_stitch = '''<h2 id="best-stitch">Which knit stitch is best for a dishcloth?</h2>
<p><strong>Short answer:</strong> garter stitch (the diagonal cloth is garter) for a first cloth, seed stitch for scrubbing, and stockinette only with a garter border, because plain stockinette curls.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch</th><th scope="col">Scrubs</th><th scope="col">Lies flat</th><th scope="col">Skills</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td>Garter (knit every row)</td><td>Well: ridges</td><td>Yes</td><td>Knit only</td><td>Squishy and thick; twice as many rows as you'd guess</td></tr>
<tr><td>Diagonal with eyelet edge</td><td>Well</td><td>Yes</td><td>Knit, yarn over, k2tog</td><td>No counting the width: you measure one edge</td></tr>
<tr><td>Seed stitch</td><td>Best: bumpy</td><td>Yes</td><td>Knit and purl</td><td>Slower; great purl practice</td></tr>
<tr><td>Basketweave (blocks of knit and purl)</td><td>Well</td><td>Yes</td><td>Knit, purl, counting</td><td>Looks woven; a good second cloth</td></tr>
<tr><td>Stockinette with a garter border</td><td>Fair: smooth</td><td>Mostly</td><td>Knit, purl, edge stitches</td><td>Soft, good as a face cloth</td></tr>
<tr><td>Plain stockinette</td><td>Fair</td><td>No: rolls</td><td>Knit and purl</td><td>Not for a dishcloth</td></tr>
</tbody></table></div>
<p class="note">Our own comparison from knitting each stitch in worsted cotton. More textures in our <a href="knit-stitch-patterns">knit stitch patterns</a>.</p>
'''

_kd79_yarn = '''<h2 id="yarn">Best yarn for a knitted dishcloth</h2>
<p><strong>Short answer:</strong> plain (unmercerized) 100% cotton in worsted weight, the "kitchen cotton" sold in 2.5 oz (71 g) balls of about 120 yards. One ball makes one large diagonal cloth, or often two 8 in garter cloths, since a knitted cloth takes about 45 to 65 yards (our estimate, and in line with the 1 to 2 oz Utah State University Extension lists for a 9 in cloth). Mercerized cotton is tougher but soaks up a little less; acrylic pushes water off and can melt near a hot pan; wool felts. The full comparison is in our <a href="how-to-crochet-a-dishcloth#best-yarn">dishcloth yarn table</a>, and it's the same for knitting.</p>
<p>Cotton has no stretch, so many knitters go up half a size to 5 mm (US 8) to keep it easy on the hands. Knitting usually takes less yarn than crocheting the same size cloth: for 8 in, our estimates are about 45 to 65 yards knitted against 60 to 85 crocheted.</p>
'''

_kd79_fix = '''<h2 id="problems">Knitted dishcloth problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>No holes along one part of the edge</td><td>A yarn over was missed</td><td>Say "knit 2, yarn over" at the start of every row; the stitch count should go up by 1 each row</td></tr>
<tr><td>Stitch count not going up (diagonal)</td><td>Yarn over dropped off the needle, or knit together by mistake</td><td>Count every few rows; on the next row, knit the yarn over as its own stitch</td></tr>
<tr><td>A rectangle, not a square</td><td>Started decreasing too early or late</td><td>Fold a corner across: if the edges meet, it's square</td></tr>
<tr><td>Edges curl</td><td>Stockinette with no border</td><td>Add a garter border of 3 to 5 stitches and ridges, or knit garter or seed</td></tr>
<tr><td>Tight cast-on or bind-off corner</td><td>Tension on the first or last row</td><td>Cast on and bind off with a needle one size bigger</td></tr>
<tr><td>Ran out of yarn before the last corner</td><td>Increased past the halfway point</td><td>Weigh the ball and start decreasing when half is gone (checker above)</td></tr>
<tr><td>Hands ache</td><td>Stiff cotton on small needles</td><td>Go up to 5 mm (US 8), knit looser, take breaks</td></tr>
<tr><td>Shrank after washing</td><td>Plain cotton tightens in the first hot wash</td><td>Knit the next one a little bigger, or wash the swatch first</td></tr>
</tbody></table></div>
<p class="note">Causes and fixes are our own guidance from knitting and washing these cloths.</p>
<h2 id="care">How to wash knitted dishcloths</h2>
<p>Machine wash hot and tumble dry or hang: 100% cotton handles both, and it's stronger wet than dry. Hang the cloth open between uses so it dries; a cloth left in a damp heap is the one that smells. White or cream cotton can be bleached. More in <a href="how-to-crochet-a-dishcloth#care">how to wash dishcloths</a>.</p>
'''

_kd79_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> the diagonal method was checked against Utah State University '
             'Extension, The Make Your Own Zone, AllFreeKnitting and Knit Picks dishcloth patterns (all increase with a yarn over every row to 44 to 50 stitches '
             'for an 8 to 9 in cloth); yarn and care against Utah State University Extension, Mary Maxim, I Can Crochet That and Handwoven; gauge from the Craft '
             'Yarn Council ranges. Stitch counts are for your gauge; yarn, hours and the checker are our estimates. Drawings, tables and both tools are our own. '
             'Last checked 31 December 2026.</div>')

kdc = kdc.replace("Keep going until the straight edge (not the eyelet edge) is as long as you want each side of the cloth", "Keep going until a side edge (measure along the edge, not along the needle) is as long as you want each side of the cloth")
kdc = kdc.replace("measure along the plain edge (not the holey one) at the widest point", "measure along one side edge (not diagonally along the needle) at the widest point")
kdc = kdc.replace("until you have about 44 stitches;", "until you have about 44 to 50 stitches (a side edge measures 8 to 9 in);")
kdc = kdc.replace("One standard 2 oz (57 g) ball of kitchen cotton usually makes one 8 in cloth with a little left over.",
                  "One standard 2.5 oz (71 g) ball of kitchen cotton (about 120 yd) makes one large cloth or often two 8 in ones. See <a href=\"#yarn\">best yarn</a>.")
_i = kdc.index('<h2>Which dishcloth style should I knit first?</h2>')
_j = kdc.index('<h2>How do I know my dishcloth is square?</h2>')
kdc = kdc[:_i] + _kd79_stitch + kdc[_j:]
_i = kdc.index('<h2>What can I do with dishcloths?</h2>')
kdc = kdc[:_i] + _kd79_tool + _kd79_yarn + _kd79_fix + kdc[_i:]
_old = kdc[kdc.index('<p class="note">Steps, writer and drawings are our own.'):]
_old = _old[:_old.index('</p>') + 4]
kdc = kdc.replace(_old, _kd79_box)
_q = kdc.index('</div>', kdc.index('<div class="quick">')) + 6
kdc = kdc[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 31 December 2026. Also on this page: '
                  '<a href="#best-stitch">best stitch</a>, <a href="#when-to-decrease">when to start decreasing</a>, '
                  '<a href="#yarn">best yarn</a>, <a href="#problems">problems and fixes</a> and <a href="#care">washing</a>.</p>') + kdc[_q:]
kdc = kdc.replace('href="knit-stitch-patterns"', f'href="{href("knit-stitch-patterns.html")}"')
kdc = kdc.replace('href="how-to-crochet-a-dishcloth#', f'href="{href("how-to-crochet-a-dishcloth.html")}#')
assert all(x in kdc for x in ('id="best-stitch"', 'id="when-to-decrease"', 'id="kdh-out"', 'id="yarn"', 'id="problems"', 'id="care"',
                              "Updated 31 December 2026", "Last checked 31 December 2026", "44 to 50 stitches", "2.5 oz (71 g)"))
assert "plain edge" not in kdc and "holey" not in kdc and "not the eyelet edge" not in kdc
assert "Steps, writer and drawings are our own" not in kdc and "Which dishcloth style should I knit first" not in kdc
kdc_faq = [f for f in kdc_faq if not f[0].startswith(("How much yarn do I need", "What yarn is best"))]
kdc_faq += [
    ("What yarn is best for knitting dishcloths?", "Plain 100 percent cotton in worsted weight. It soaks up water, takes hot washes and won't melt near a hot pan the way acrylic can. Mercerized cotton works but is a little less absorbent."),
    ("How much yarn do I need for a knitted dishcloth?", "About 45 to 65 yards of worsted cotton for an 8 in cloth, by our estimates. A 2.5 oz (71 g) ball of kitchen cotton, about 120 yards, makes one large cloth or often two 8 in ones."),
    ("When do I start decreasing on a diagonal dishcloth?", "When a side edge of the triangle (not the diagonal along the needle) measures the size you want, usually at 44 to 50 stitches for 8 to 9 in in worsted cotton. To use up exactly one ball, weigh it and start decreasing once half has gone."),
    ("Why doesn't my diagonal dishcloth have holes on the edge?", "A yarn over was missed. Each row starts knit 2, yarn over, and the stitch count should go up by one every row; count every few rows to catch it early."),
    ("Is it quicker to knit or crochet a dishcloth?", "Crochet is usually a little quicker, but knitting uses less yarn: about 45 to 65 yards for an 8 in knitted cloth against 60 to 85 crocheted, by our estimates."),
    ("Do knitted dishcloths shrink?", "Plain cotton can shrink a little in the first hot wash. Knit it slightly bigger, or wash your swatch before you measure, if the size matters."),
]
