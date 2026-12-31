# 31 Dec 2026 RECOVERY run 85: improve /crochet-blanket-border (exec'd from plan42.py just before its SHOP_FOR/page() call).
# Patches bbd (page body) and bbd_faq in place. Drawing, tables, helper and wording are ours.
# Sources (read 31 Dec 2026): Daisy Farm Crafts / Betsy Desmond "How to calculate an even crochet blanket border" (mod. 12 Mar 2026:
# stitches per inch across the end x side length / rows = border stitches per row; 1.33 per row = 4 per 3 rows, 0.8 = 4 per 5 rows;
# corners not counted in, 3 per corner is standard; same stitches per inch on all four sides); Jessie At Home "How to crochet along an edge"
# (mod. 23 Aug 2026: count sts over 4 in, x edge length, divide the edge and the count into equal sections, spread the remainder:
# 38 over 4 = 10, 9, 9, 10; first-round corners (sc, ch 2, sc) / (hdc, ch 2, hdc) / (2 dc, ch 2, 2 dc); works on knitting);
# Nourish and Nestle "Add a crochet border to a knitted piece" (upd. 15 Jun 2022: under each V on cast-on/bind-off edges; stockinette
# sides 2 sts per 3 rows or 3 per 4 rows; garter sides 1 per 2 rows (each ridge); 4 sc in each corner; start a few sts from a corner;
# light tension); B.Hooked "Crochet borders for blankets" (upd. 2024-25: sc round first, 3 sc corners; granny stitch border 3 dc clusters,
# corner (3 dc, ch 2, 3 dc); sideways BLO rib joined with sl st, stretches round corners; picot ch 3 sl st, ch 2-5 sets the size);
# Daisy Farm Crafts "Modern moss stitch blanket" (mod. 30 Dec 2026: moss border (sc, ch 1, skip 1) with 3 sc in each corner, turn for round 2).
_N85, _B85, _T85, _G85, _Y85 = "#1f2a44", "#b8326a", "#2f8f8a", "#9a6c00", "#e7d3a8"


def _tx85(x, y, t, s=17, a="middle", f=_N85, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _split85_svg():
    """One blanket side split into 4 equal sections by markers, the count spread 10, 9, 9, 10, corners outside the count."""
    s = '<rect width="640" height="260" fill="#fff"/>'
    x0, x1, y = 60, 580, 130
    s += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="70" fill="{_Y85}" stroke="{_N85}" stroke-width="2"/>'
    for i in range(1, 7):
        s += f'<path d="M{x0 + 2} {y + i * 10} h{x1 - x0 - 4}" stroke="#b9a274" stroke-width="1.5"/>'
    seg = (x1 - x0) / 4
    for k, n in enumerate((10, 9, 9, 10)):
        a = x0 + k * seg
        step = seg / n
        for j in range(n):
            cx = a + step * (j + 0.5)
            s += f'<path d="M{cx - step * 0.38:.1f} {y} q{step * 0.38:.1f} -16 {step * 0.76:.1f} 0" fill="none" stroke="{_T85}" stroke-width="3"/>'
        s += _tx85(a + seg / 2, y - 34, f"{n} sc", 30, "middle", _T85)
    for k in range(1, 4):
        mx = x0 + k * seg
        s += f'<path d="M{mx:.1f} {y - 2} v-22" stroke="{_B85}" stroke-width="3"/><circle cx="{mx:.1f}" cy="{y - 26}" r="7" fill="{_B85}"/>'
    for cx in (x0, x1):
        s += f'<circle cx="{cx}" cy="{y}" r="9" fill="{_G85}" stroke="{_N85}" stroke-width="1.5"/>'
    s += _tx85(x0 + 10, y + 104, "corner", 28, "middle", _G85) + _tx85(x1 - 10, y + 104, "corner", 28, "middle", _G85)
    s += _tx85(320, 40, "38 sc, 3 markers, 4 equal parts", 32, "middle", _N85)
    s += _tx85(320, y + 104, "corners are extra", 26, "middle", "#4a5470", "500")
    return ('<figure class="ts-fig" style="margin:16px 0"><svg style="max-width:600px" viewBox="0 0 640 260" role="img" aria-label="One side of a blanket '
            'divided into four equal parts by three stitch markers. 38 single crochet are spread 10, 9, 9 and 10 across the parts; the corner '
            'stitches at each end are extra.">' + s + '</svg><figcaption class="note">Our drawing: split the side and the stitch count into the '
            'same number of parts, and put the leftover stitches in the end parts.</figcaption></figure>')


_bb85_even = '''<h2 id="even">How to get the same count on every side (any blanket)</h2>
<p><strong>Short answer:</strong> count your stitches over 4 in (10 cm) across the top, divide by 4 to get stitches per inch, and multiply by the length of each side. Then split each side and its count into equal parts with stitch markers, and work that many stitches in each part. Corner stitches are extra.</p>
''' + _split85_svg() + '''
<p>This works on any blanket, including granny squares, C2C, knitting and fabric, because it goes by length, not by rows. Measure in the middle of the blanket, not at a stretched edge. If the answer comes out as a decimal per row end, turn it into a short repeat: 1.33 per row is <strong>4 stitches in every 3 rows</strong> (1, 1, 2), and 0.8 per row is 4 in every 5 rows (skip one row end in five). The helper below does both sums for you.</p>
<div class="tool" style="margin:14px 0"><div class="sheet">
<h3 style="margin-top:0">Side splitter</h3>
<div class="row2"><div class="field"><label for="bbs-s">Stitches wanted on this side</label><input type="number" id="bbs-s" value="195" min="4" max="2000" step="1" inputmode="numeric"></div>
<div class="field"><label for="bbs-r">Row ends on this side (optional)</label><input type="number" id="bbs-r" value="98" min="0" max="2000" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="bbs-k">Parts (markers + 1)</label><select id="bbs-k">''' + "".join(f'<option value="{i}"{" selected" if i == 6 else ""}>{i}</option>' for i in range(2, 13)) + '''</select></div><div class="field"></div></div>
</div><div class="result" aria-live="polite" id="bbs-out"></div></div>
<p class="note">The writer at the top of the page gives the stitches for each side; type that number here to place your markers.</p>
'''

_bb85_knit = '''<h2 id="knitted">How to crochet a border on a knitted blanket</h2>
<p><strong>Short answer:</strong> with the knit side facing, work 1 single crochet under each V along the cast-on and bind-off edges, about 3 sc for every 4 rows down stockinette sides, and 1 sc in each garter ridge (every 2 rows) down garter sides. Put 3 or 4 sc in each corner and keep your tension light.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Knitted edge</th><th scope="col">First round of sc</th><th scope="col">Example</th></tr></thead><tbody>
<tr><td>Cast-on or bind-off edge</td><td>1 under each V (both strands)</td><td>120 stitches = 120 sc</td></tr>
<tr><td>Stockinette side</td><td>3 for every 4 rows (or 2 for every 3)</td><td>160 rows = about 120 sc</td></tr>
<tr><td>Garter stitch side</td><td>1 in each ridge (1 for every 2 rows)</td><td>160 rows = 80 sc</td></tr>
<tr><td>Rib, seed or textured sides</td><td>Go by length: about 3.25 sc per inch in worsted</td><td>Use the side splitter</td></tr>
<tr><td>Corners</td><td>3 or 4 sc in the corner</td><td>Mark the middle one</td></tr>
</tbody></table></div>
<p>Use a hook that matches the knitting yarn, or a size smaller if the edge flares. Start a few stitches away from a corner, and lay the blanket flat after the first side: rippling means too many stitches, puckering means too few. On garter stitch, hook under the outer loop of each little bump along the edge; it gives a neat chain line on the front.</p>
'''

_bb85_more = '''<h2 id="more-borders">More easy border patterns</h2>
<p>Each of these starts on a round of single crochet with 3 sc in each corner, so the edge is already even.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Border</th><th scope="col">How it's worked</th><th scope="col">Corners</th><th scope="col">Stitch count</th><th scope="col">Yarn vs plain sc</th></tr></thead><tbody>
<tr><td>Moss (linen) stitch</td><td>(sc, ch 1, skip 1) all round; on the next round, sc into each ch-1 space</td><td>3 sc in the corner</td><td>Even number per side</td><td>About the same</td></tr>
<tr><td>Granny stitch</td><td>3 dc clusters with a stitch or two skipped between</td><td>(3 dc, ch 2, 3 dc)</td><td>Multiple of 3 (skip 2) per side</td><td>A little less, grows fast</td></tr>
<tr><td>Sideways rib</td><td>A short strip of sc in the back loop, joined to the blanket with a sl st at the end of every row</td><td>Stretches round; add 2 or 3 extra rows at each corner</td><td>Any</td><td>More (about a third)</td></tr>
<tr><td>Picot</td><td>Sc, then ch 3 and sl st back into the first chain, every few stitches</td><td>A picot on the corner stitch</td><td>Multiple of 3 or 4</td><td>Very little</td></tr>
<tr><td>Braided / crab stitch</td><td>A last round worked backwards or with a twist for a corded edge</td><td>1 or 2 in the corner</td><td>Any</td><td>Very little</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Yarn comparisons are our estimates. Moss border as in Daisy Farm Crafts' moss stitch blanket; granny, sideways rib and picot as in B.Hooked's border collection. The sideways rib needs no stitch count at all: skip a blanket stitch now and then if the rib starts to ruffle.</p>
'''

_bb85_fix = '''<h2 id="wavy">Why is my blanket border wavy (or pulling in)?</h2>
<p><strong>Short answer:</strong> a wavy or ruffled border has too many stitches; a border that pulls in, makes the blanket cup or curls the corners has too few. Count the stitches between two markers 10 in apart: they should match the gauge (about 32 sc in 10 in of worsted).</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Wavy, ruffled sides</td><td>Too many stitches in the row ends</td><td>Use a smaller ratio (2 for 3 rows, not 1 each) or go down a hook size</td></tr>
<tr><td>Sides pull in, blanket cups</td><td>Too few stitches</td><td>Add 1 stitch every few row ends; recheck with the side splitter</td></tr>
<tr><td>Corners curl up</td><td>Too few corner stitches, or the corner stitch missed</td><td>3 sc (or (sc, ch 2, sc)) into the middle corner stitch every round</td></tr>
<tr><td>Corners flare into points</td><td>Corner increases worked twice</td><td>Mark the corner stitch and increase only there</td></tr>
<tr><td>Holes along the side</td><td>Working into the gap between row ends on tall stitches</td><td>Work under 2 strands of the edge stitch, not between rows</td></tr>
<tr><td>One side longer than the other</td><td>Counts drifted between sides</td><td>Use the same stitches per inch on all four sides; place markers first</td></tr>
<tr><td>Visible join line</td><td>Every round joined at the same place</td><td>Start a few stitches from a corner and move the join each round</td></tr>
<tr><td>Double crochet border flares</td><td>Tall stitches add width fast</td><td>Work a sc round first, and a hook half a size smaller for the border</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Our own guidance, drawn from the sources in the box below. Blocking helps a border lie flat, but it can't fix a count that is far out: see <a href="@@BL@@">how to block crochet</a>.</p>
'''

_bb85_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> stitches per row end, corners and the measure-and-divide '
             'method were checked against Daisy Farm Crafts (Betsy Desmond), Jessie At Home, Heart Hook Home, Love Life Yarn, Crochet Spot and Make and Do Crew; '
             'knitted edges against Nourish and Nestle; moss, granny, sideways rib and picot borders against Daisy Farm Crafts and B.Hooked; the ribbed post stitch '
             'border against Love Life Yarn, Daisy Farm Crafts, Winding Road Crochet and Dummies. Gauges are midpoints of the Craft Yarn Council single crochet ranges. '
             'Yarn, border width and the problems table are our own estimates and guidance. The writer, splitter, drawings and tables are ours. '
             'Last checked 31 December 2026.</div>\n')

# 1. updated line + jump links after the quick answer
_q = bbd.index('</div>', bbd.index('<div class="quick">')) + 6
bbd = bbd[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 31 December 2026. Also on this page: '
                  '<a href="#even">same count on every side</a>, <a href="#knitted">border on a knitted blanket</a>, '
                  '<a href="#ribbed">ribbed border</a>, <a href="#more-borders">more border patterns</a> and '
                  '<a href="#wavy">wavy border fixes</a>.</p>') + bbd[_q:]
# 2. even-count section + splitter after the row-ends section, before the corners
_i = bbd.index('<h2 id="corners">')
bbd = bbd[:_i] + _bb85_even + bbd[_i:]
# 3. knitted section before the yarn section
_i = bbd.index('<h2 id="yarn">')
bbd = bbd[:_i] + _bb85_knit + bbd[_i:]
# 4. more borders after the styles list
_a = bbd.index('<h2 id="styles">')
_b = bbd.index('<h2 id="wavy">')
bbd = bbd[:_b] + _bb85_more + bbd[_b:]
# 5. problems table replaces the old wavy paragraph
_a = bbd.index('<h2 id="wavy">')
_b = bbd.index('<h2>Tips for a neat border</h2>')
bbd = bbd[:_a] + _bb85_fix.replace("@@BL@@", href("how-to-block-knitting-crochet.html")) + bbd[_b:]
# 6. how-we-checked box replaces the old note
_a = bbd.index('<p class="note">Writer, steps and drawings are our own.')
_b = bbd.index('</p>', _a) + 4
bbd = bbd[:_a] + _bb85_box + bbd[_b:]
assert all(x in bbd for x in ('id="even"', 'id="bbs-s"', 'id="knitted"', 'id="more-borders"', 'id="wavy"', "Updated 31 December 2026", "Last checked 31 December 2026"))
assert "@@" not in bbd and bbd.count('id="wavy"') == 1

bbd_faq += [
    ("How do you crochet a border on a knitted blanket?", "With the knit side facing, work 1 single crochet under each V along the cast-on and bind-off edges, about 3 sc for every 4 rows down stockinette sides and 1 sc in each garter ridge down garter sides, with 3 or 4 sc in each corner. Keep your tension light and check the edge lies flat after the first side."),
    ("How do I make sure my blanket border is even on all sides?", "Count stitches over 4 in across the top, divide by 4 for stitches per inch, and multiply by each side's length. Split each side and its count into equal parts with stitch markers and work the same number in every part. Corner stitches are extra."),
    ("How many single crochet per row for a border if the answer is a decimal?", "Turn it into a short repeat: 1.33 per row is 4 stitches in every 3 rows (1, 1, 2), 1.5 is 3 in every 2 rows, and 0.8 is 4 in every 5 rows, skipping one row end in five. The side splitter on this page works out the repeat for you."),
    ("How do you crochet a moss stitch border?", "Work (sc, ch 1, skip 1) all the way round, with 3 sc in each corner, and join. On the next round, work a sc into each chain-1 space and a ch 1 over each sc, so the stitches stagger. An even number of stitches on each side keeps the pattern lined up."),
]
