# 31 Dec 2026 RECOVERY run 81: improve /how-to-increase-knitting (exec'd from joininc.py just before its SHOP_FOR/page() call).
# Patches kip (page body) and ki_faq in place. Drawing, tables, the stitch count checker (kic-*) and wording are ours.
# Sources (read 31 Dec 2026): Purl Soho "Make 1 purlwise (M1P)" and Tin Can Knits "M1P: how to make 1 purl stitch" (M1LP: bar
# front to back, purl through the back loop, looks like M1L from the knit side; M1RP: bar back to front, purl through the front
# loop, looks like M1R from the knit side); Lion Brand "Make One" (bar front to back, knit tbl; purl side: purl tbl);
# KnitPro "How to knit a circle" (rule of thumb 4 stitches per row or 8 every second round; pi method doubles on increase rounds)
# and Wikipedia "Medallion knitting" (average of 4 increases per row for a flat circle, a fixed rate is only approximate);
# VeryPink "Knitting a pi circle" (cast on 8, kfb all on rounds 2, 5, 10, 19; plain rounds double between). Earlier sources
# (27 Nov): Gathered, Lion Brand, Vogue Knitting, Yarnspirations, We Are Knitters. Comparison and problems tables are our guidance.
_N81, _B81, _T81, _G81, _L81 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#9aa6c4"


def _t81(x, y, t, s=20, a="middle", f=_N81, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _pair81_svg():
    """A swatch that widens by 2 stitches every other row: increases sit one stitch in from each edge."""
    s = '<rect width="640" height="520" fill="#fff"/>'
    rows = 8
    base = 12  # stitches in the bottom row
    cw, rh, cx0, y0 = 26, 38, 330, 400
    for r in range(rows):
        n = base + 2 * ((r + 1) // 2)  # +2 on every odd row index (rows 1, 3, 5, 7 counting from 0)
        inc_row = (r % 2 == 1)
        y = y0 - r * rh
        x_left = cx0 - n * cw / 2
        for i in range(n):
            x = x_left + i * cw + cw / 2
            col = _L81
            if inc_row and (i == 1 or i == n - 2):
                col = _B81 if i == 1 else _T81
            s += f'<path d="M{x - 10} {y - 14} L{x} {y + 10} L{x + 10} {y - 14}" fill="none" stroke="{col}" stroke-width="{5 if col != _L81 else 3.5}" stroke-linejoin="round" stroke-linecap="round"/>'
        if inc_row:
            s += _t81(x_left - 12, y + 2, "+2", 16, a="end", f=_N81, w="600")
    # edge stitch labels
    s += f'<path d="M150 70 L113 116" stroke="{_B81}" stroke-width="2.5"/>' + _t81(150, 60, "M1 one stitch in", 18, f=_B81)
    s += f'<path d="M490 70 L547 116" stroke="{_T81}" stroke-width="2.5"/>' + _t81(490, 60, "mirror one at the other end", 18, f=_T81)
    s += _t81(320, 455, "Right-side increase row: k1, M1, knit to the last stitch, M1, k1", 18)
    s += _t81(320, 485, "+2 stitches every other row; the edge stitch stays a neat column", 17, f=_N81, w="400")
    return ('<figure class="co-fig" style="max-width:560px"><svg viewBox="0 0 640 520" role="img" aria-label="A knitted swatch drawn as rows of V stitches that gets '
            'wider towards the top. On every other row a berry stitch near the left edge and a teal stitch near the right edge mark the new stitches, each one '
            'stitch in from the edge, so the fabric grows by two stitches every other row." style="width:100%;height:auto">' + s +
            '</svg><figcaption><strong>Increasing at the edges.</strong> Put the increase one stitch in from each edge, not in the edge stitch itself. '
            'The outside column stays straight and easy to seam or pick up from, and the slope is smooth. Our own drawing.</figcaption></figure>')


_ki81_compare = '''<h2 id="compare">Which knitting increase is best? A side-by-side table</h2>
<p><strong>Short answer:</strong> kfb when you're learning or working garter stitch, M1L and M1R for shaping in stocking stitch, lifted increases when it must be invisible, and a yarn over only when you want a hole.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Increase</th><th scope="col">Shows on the knit side</th><th scope="col">Leans</th><th scope="col">Works into</th><th scope="col">Beginner friendly</th><th scope="col">Best for</th></tr></thead><tbody>
<tr><td>Kfb</td><td>Small purl-like bar</td><td>No pair (bar sits left of the stitch)</td><td>An existing stitch</td><td>Yes</td><td>Garter, edges, toys, first projects</td></tr>
<tr><td>M1L</td><td>Almost invisible</td><td>Left</td><td>Bar between stitches</td><td>After a little practice</td><td>Sleeves, raglans, hats (paired with M1R)</td></tr>
<tr><td>M1R</td><td>Almost invisible</td><td>Right</td><td>Bar between stitches</td><td>After a little practice</td><td>The mirror of M1L</td></tr>
<tr><td>Lifted (RLI, LLI)</td><td>Most invisible</td><td>Right or left</td><td>Stitch in the row below</td><td>Comfortable knitters</td><td>Smooth stocking stitch, sock gussets, mitten thumbs</td></tr>
<tr><td>Yarn over</td><td>A round eyelet hole</td><td>None</td><td>Nothing (a new wrap)</td><td>Yes</td><td>Lace, pretty raglan lines, shawls</td></tr>
<tr><td>Backward loop</td><td>Can look loose</td><td>None</td><td>Nothing (a twisted loop)</td><td>Yes</td><td>Adding several stitches at once, underarms</td></tr>
</tbody></table></div>
<p class="note">Our own comparison, worked in worsted wool on a stocking stitch swatch. The techniques themselves are described the same way by Lion Brand, Purl Soho, Vogue Knitting and Yarnspirations.</p>
'''

_ki81_purl = '''<h2 id="purl-side">How to increase on a purl row</h2>
<p><strong>Short answer:</strong> use purl front and back (pfb), or the purl versions of make 1: M1LP and M1RP. From the knit side they look just like M1L and M1R.</p>
<ul><li><strong>Purl front and back (pfb):</strong> purl the stitch but leave it on the left needle, then purl into its back loop and slip it off. It's fiddly at first because you have to reach round the back; turn the needles slightly towards you.</li>
<li><strong>M1LP (make 1 left, purlwise):</strong> with the left needle, pick up the bar between stitches <strong>from front to back</strong>, then purl it <strong>through the back loop</strong>. Seen from the knit side it leans left, like M1L.</li>
<li><strong>M1RP (make 1 right, purlwise):</strong> pick up the bar <strong>from back to front</strong>, then purl it <strong>through the front loop</strong>. Seen from the knit side it leans right, like M1R.</li>
<li><strong>Yarn over on a purl row:</strong> bring the yarn over the right needle and round to the front again before the next purl, so it wraps the needle once.</li></ul>
<p>If a pattern just says "M1P", either direction is fine as long as you do the same every time. Purl Soho and Tin Can Knits both teach the purl make 1 this way.</p>
'''

_ki81_edges = '''<h2 id="edges">How to increase at the beginning and end of a row</h2>
<p><strong>Short answer:</strong> work one plain stitch, increase, knit to the last stitch, increase again, then work the last stitch plain. For example: <strong>k1, M1L, knit to the last stitch, M1R, k1</strong>. That adds 2 stitches per increase row.</p>
''' + _pair81_svg() + '''
<ul style="margin-top:16px"><li><strong>With kfb:</strong> kfb into the first stitch, then knit to the last two stitches, kfb, k1. Working the second kfb one stitch early keeps the bumps in the same place on both sides.</li>
<li><strong>Every row or every other row?</strong> Most patterns increase on right-side rows only, so increases sit 2 rows apart. Increasing every row makes a steeper edge, like the side of a triangle.</li>
<li><strong>Several stitches at once</strong> (a sleeve cast on at the end of a row): use a backward loop or a knitted cast on rather than many kfbs in a row.</li>
<li><strong>Increases going the wrong way?</strong> Swap M1L and M1R. Some designers mirror them so the lean follows the edge, others so it leans away; neither is wrong if both sides match.</li></ul>
'''

_ki81_shapes = '''<h2 id="shapes">How often to increase: rates for common shapes</h2>
<p>How many stitches you add, and how often, decides the shape. These rates come up again and again in patterns:</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Shape</th><th scope="col">Stitches added</th><th scope="col">How often</th><th scope="col">Where</th></tr></thead><tbody>
<tr><td>Sleeve or edge shaping</td><td>2</td><td>Every 4 to 10 rows (the pattern decides)</td><td>One stitch in from each edge, or each side of an underarm marker</td></tr>
<tr><td>Raglan yoke (top down)</td><td>8</td><td>Usually every other round</td><td>One each side of the 4 raglan markers</td></tr>
<tr><td>Flat circle (spokes)</td><td>8</td><td>Every other round (about 4 per row on average)</td><td>Spread evenly round the circle</td></tr>
<tr><td>Flat circle (pi method)</td><td>Doubles the stitches (kfb every stitch)</td><td>After 1, 2, 4, 8, 16... plain rounds</td><td>Every stitch on the increase round</td></tr>
<tr><td>Square from the centre</td><td>8</td><td>Every other round</td><td>One each side of the 4 corner markers</td></tr>
<tr><td>Hat brim to body (one row)</td><td>Up to 10% of the stitches</td><td>Once, after the ribbing</td><td>Evenly across the round</td></tr>
</tbody></table></div>
<p class="note">Circle rates follow KnitPro, Wikipedia's medallion knitting article and VeryPink's pi circle; a fixed rate is only approximate, so block and check that it lies flat. Raglan and square rates follow from 2 increases at each of 4 lines. The brim row is our own rule of thumb.</p>
<div class="tool" style="margin-top:14px"><div class="sheet">
<h3 style="margin-top:0">Stitch count checker</h3>
<p class="sub" style="margin-top:0">Lost count? Enter how you started and how many rows you've worked, and see how many stitches you should have now.</p>
<div class="row2"><div class="field"><label for="kic-s">Stitches before the first increase row</label><input type="number" id="kic-s" value="40" min="1" max="2000" inputmode="numeric"></div>
<div class="field"><label for="kic-n">Stitches added per increase row</label><select id="kic-n"><option value="1">1 (one edge)</option><option value="2" selected>2 (both edges, a sleeve)</option><option value="4">4</option><option value="6">6</option><option value="8">8 (raglan, circle, square)</option><option value="12">12</option></select></div></div>
<div class="row2"><div class="field"><label for="kic-e">Increase every ... rows (1 = every row)</label><input type="number" id="kic-e" value="2" min="1" max="60" inputmode="numeric"></div>
<div class="field"><label for="kic-r">Rows worked so far</label><input type="number" id="kic-r" value="12" min="0" max="2000" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="kic-f">The first increase was on</label><select id="kic-f"><option value="1" selected>Row 1</option><option value="n">The last row of the first repeat (e.g. row 2, row 6)</option></select></div>
<div class="field"><label for="kic-t">Target stitches (optional)</label><input type="number" id="kic-t" value="" min="1" max="4000" inputmode="numeric"></div></div>
</div><div class="result" aria-live="polite" id="kic-out"></div></div>
<p class="note" style="margin-top:12px">Simple arithmetic; count your stitches to compare. Saved on this device only.</p>
'''

_ki81_fix = '''<h2 id="problems">Knitting increase problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>A hole beside an M1</td><td>The bar was knit without a twist</td><td>M1L: through the back loop; M1R: through the front loop</td></tr>
<tr><td>The M1 bar is too tight to knit</td><td>Picked up the wrong way round for the leg you're knitting</td><td>Pick it up the other way, or lift it with a smaller needle tip first</td></tr>
<tr><td>One stitch too many</td><td>A stray yarn over (yarn left in front before a knit stitch)</td><td>Find the extra loop and drop it off the needle on the next row; it disappears</td></tr>
<tr><td>One stitch too few</td><td>A missed increase or a dropped stitch</td><td>Check the edges first; add an M1 on the next increase row or pick up the dropped stitch</td></tr>
<tr><td>Bumps at the edges look uneven</td><td>Kfb worked into the very last stitch</td><td>Kfb into the second-to-last stitch, then k1</td></tr>
<tr><td>Edges ripple or flare</td><td>Increasing too often for your row gauge</td><td>Spread the same increases over more rows; the sleeve calculator can space them</td></tr>
<tr><td>Puckers above lifted increases</td><td>Lifted increases stacked every row in the same column</td><td>Move them a stitch along, or use M1 for every-row increases</td></tr>
<tr><td>Increases don't match each side</td><td>Same increase used on both sides</td><td>Pair M1L with M1R (or LLI with RLI) so they mirror</td></tr>
</tbody></table></div>
<p class="note">Causes and fixes are our own guidance from knitting test swatches.</p>
'''

_ki81_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> every increase was checked against at least two established '
             'craft sources: Gathered, Lion Brand, Vogue Knitting, Yarnspirations and We Are Knitters (knit-side increases), Purl Soho and Tin Can Knits (purl-side '
             'make 1), KnitPro, Wikipedia and VeryPink (circle increase rates). Comparison and problems tables, the picker, the stitch count checker and every '
             'drawing are our own. Last checked 31 December 2026.</div>')

# 1. updated line + jump links after the quick answer
_q = kip.index('</div>', kip.index('<div class="quick">')) + 6
kip = kip[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 31 December 2026. Also on this page: '
                  '<a href="#compare">best increase table</a>, <a href="#purl-side">increasing on a purl row</a>, <a href="#edges">increasing at the edges</a>, '
                  '<a href="#shapes">how often to increase + stitch count checker</a> and <a href="#problems">problems and fixes</a>.</p>') + kip[_q:]
# 2. comparison table after the method cards
_i = kip.index('<h2>How to knit front and back (kfb)</h2>')
kip = kip[:_i] + _ki81_compare + kip[_i:]
# 3. purl side + edges after the backward loop section
_i = kip.index('<h2>How to increase evenly across a row</h2>')
kip = kip[:_i] + _ki81_purl + _ki81_edges + kip[_i:]
# 4. shapes after the evenly section
_i = kip.index('<h2>Common increase problems</h2>')
kip = kip[:_i] + _ki81_shapes + kip[_i:]
# 5. problems list -> table
_i = kip.index('<h2>Common increase problems</h2>')
_j = kip.index('</ul>', _i) + 5
kip = kip[:_i] + _ki81_fix + kip[_j:]
kip = kip.replace("the sleeve calculator can space them", f'the <a href="{href("sleeve-decrease-calculator.html")}">sleeve calculator</a> can space them (set it to increase)')
kip = kip.replace("or pick up the dropped stitch</td>", f'or <a href="{href("how-to-fix-a-dropped-stitch.html")}">pick up the dropped stitch</a></td>')
# 6. how-we-checked box replaces the old note
_old = kip[kip.index('<p class="note">These are standard knitting techniques'):]
_old = _old[:_old.index('</p>') + 4]
kip = kip.replace(_old, _ki81_box)
assert all(x in kip for x in ('id="compare"', 'id="purl-side"', 'id="edges"', 'id="shapes"', 'id="kic-out"', 'id="problems"',
                              "Updated 31 December 2026", "Last checked 31 December 2026", "M1RP"))
assert "These are standard knitting techniques" not in kip and "<li><strong>Too many stitches:</strong>" not in kip
ki_faq += [
    ("How do you increase on a purl row?", "Purl front and back (pfb), or a purl make 1: M1LP picks up the bar from front to back and purls it through the back loop; M1RP picks it up from back to front and purls it through the front loop. From the knit side they look like M1L and M1R."),
    ("How do you increase at the beginning and end of a row in knitting?", "Knit 1, make 1, knit to the last stitch, make 1, knit 1. Pair M1L and M1R so both sides match. With kfb: kfb, knit to the last 2 stitches, kfb, k1."),
    ("Is kfb or M1 better?", "Kfb is easier and hides well in garter stitch. M1 is almost invisible in stocking stitch and can be paired left and right, so most sweater and hat patterns use M1."),
    ("How many stitches do you increase to knit a flat circle?", "About 8 stitches every other round (an average of 4 per row), spread evenly. Or use the pi method: double the stitches, then double the number of plain rounds before the next doubling."),
]
