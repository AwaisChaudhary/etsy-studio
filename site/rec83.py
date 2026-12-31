# 31 Dec 2026 RECOVERY run 83: improve /how-to-pick-up-stitches-knitting (exec'd from build.py just before its page() call).
# Patches pup (page body) and pu_faq in place. Drawing, tables, the neckline pick-up planner (npk-*) and wording are ours.
# Sources (read 31 Dec 2026): KT's Slow Closet "Hot tip: test your pick-up ratio" (23 May 2017, mod. 21 Oct 2020: one per row
# flares or ruffles; test on a few inches first, on more than a 4 in swatch; 4/5 too many and 3/4 too few in her example, so she
# alternated 3 of 4 and 4 of 5 = 7 for 9 rows; too many = ruffly stand-up collar, too few = gathered edge; fix a neckline with fewer
# on the slopes); Cocoknits "How to pick up stitches around a neckline" (pick up with a very thin US 0 / 2 mm circular, count, then
# knit one RS row onto the called-for needle, fixing the count as you go; into one arm of each V along a cast on); Elizabeth Smith
# Knits "Pick up and knit with a crochet hook" (31 May 2021: hook grabs the yarn; hook the yarn's size or smaller; slide loops onto
# the needle; no crochet skill needed); LoveCrafts "Bands and borders" (divide the edge with pins and a folded length of yarn;
# between the first and second stitch; row ends looser so one front edge is looser; count band rows to match). Earlier sources kept
# (Wikipedia, Purl Soho, Quince & Co., Interweave, Knotions). The slope rate (about 1 per row) is our estimate from typical gauge
# geometry; the problems table is our guidance.
_N83, _B83, _T83, _L83, _M83 = "#1f2a44", "#b8326a", "#2f8f8a", "#9aa6c4", "#e0a526"


def _t83(x, y, t, s=17, a="middle", f=_N83, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _neck83_svg():
    """Front of a crew-neck sweater top, flat: centre front bound off, sloped decreases, straight sides; back neck behind."""
    s = '<rect width="640" height="470" fill="#fff"/>'
    # body (front) outline
    s += ('<path d="M120 140 L230 110 L230 110 L268 110 L268 150 Q270 214 300 232 L340 232 Q370 214 372 150 L372 110 L410 110 L520 140 '
          'L560 300 L500 312 L490 450 L150 450 L140 312 L80 300 Z" fill="#f2e6cf" stroke="#1f2a44" stroke-width="2"/>')
    # back neck seen behind (dashed)
    s += '<path d="M268 110 Q320 128 372 110" fill="none" stroke="#9aa6c4" stroke-width="5" stroke-dasharray="7 6"/>'
    # straight sides (teal)
    s += '<path d="M268 110 L268 150" stroke="#2f8f8a" stroke-width="7" stroke-linecap="round"/><path d="M372 110 L372 150" stroke="#2f8f8a" stroke-width="7" stroke-linecap="round"/>'
    # slopes (marigold)
    s += '<path d="M268 150 Q270 214 300 232" fill="none" stroke="#e0a526" stroke-width="7" stroke-linecap="round"/><path d="M372 150 Q370 214 340 232" fill="none" stroke="#e0a526" stroke-width="7" stroke-linecap="round"/>'
    # centre front bound off (berry)
    s += '<path d="M300 232 L340 232" stroke="#b8326a" stroke-width="7" stroke-linecap="round"/>'
    # markers
    for x, y in ((268, 150), (372, 150), (300, 232), (340, 232), (268, 110), (372, 110)):
        s += f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="#1f2a44" stroke-width="2.5"/>'
    # start arrow at left shoulder
    s += '<path d="M178 88 L258 106" stroke="#1f2a44" stroke-width="2.5" marker-end="url(#ar83)"/>'
    s += '<defs><marker id="ar83" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#1f2a44"/></marker></defs>'
    s += _t83(20, 74, "start at a", 21, "start") + _t83(20, 98, "shoulder seam", 21, "start")
    # labels
    s += _t83(330, 36, "back neck (dashed): 1 per stitch", 22, "middle", "#4a5470")
    s += _t83(320, 284, "centre front: 1 per stitch", 22, "middle", _B83)
    s += _t83(14, 196, "straight side:", 21, "start", _T83) + _t83(14, 222, "3 for 4 rows", 21, "start", _T83)
    s += _t83(628, 74, "slope: about", 21, "end", "#9a6c00") + _t83(628, 98, "1 per row", 21, "end", "#9a6c00")
    s += '<path d="M150 206 L262 132" stroke="#2f8f8a" stroke-width="1.5"/><path d="M560 106 L372 190" stroke="#9a6c00" stroke-width="1.5"/>'
    s += _t83(320, 362, "circles = locking markers", 20, "middle", "#4a5470", "500")
    s += _t83(320, 390, "count at each, mirror both sides", 19, "middle", "#4a5470", "500")
    return ('<figure class="ts-fig" style="margin:16px 0"><svg viewBox="0 0 640 470" role="img" aria-label="Crew neck front: back neck and centre front bound off stitches '
            'are picked up 1 per stitch, the straight sides 3 for every 4 rows, the sloped curves about 1 per row, with markers where each part changes">' + s +
            '</svg><figcaption class="note">Our drawing: a crew neck split into parts, each with its own pick-up rate.</figcaption></figure>')


_pu83_neck = '''<h3 id="neck-planner">Neckline pick-up planner</h3>
<p>Count each part of your neck from the pattern (or the knitting), and the planner adds them up, mirrors both sides and rounds the total so your rib works out in the round.</p>
''' + _neck83_svg() + '''
<div class="tool" style="margin-top:14px"><div class="sheet">
<div class="row2"><div class="field"><label for="npk-b">Back neck stitches (bound off or on hold)</label><input type="number" id="npk-b" value="30" min="0" max="400" inputmode="numeric"></div>
<div class="field"><label for="npk-f">Centre front stitches (bound off or on hold)</label><input type="number" id="npk-f" value="14" min="0" max="400" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="npk-sl">Rows of neck shaping on each side (the slope)</label><input type="number" id="npk-sl" value="12" min="0" max="400" inputmode="numeric"></div>
<div class="field"><label for="npk-st">Straight rows on each side, above the slope</label><input type="number" id="npk-st" value="10" min="0" max="400" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="npk-bs">Rows of back neck shaping on each side (often 0)</label><input type="number" id="npk-bs" value="0" min="0" max="100" inputmode="numeric"></div>
<div class="field"><label for="npk-sr">Slope rate</label><select id="npk-sr"><option value="1" selected>About 1 per row (usual)</option><option value="0.8">4 for every 5 rows (band stood up last time)</option><option value="0.75">3 for every 4 rows (shallow slope)</option></select></div></div>
<div class="row2"><div class="field"><label for="npk-r">Straight side rate</label><select id="npk-r"><option value="0.75" selected>3 for every 4 rows</option><option value="0.6667">2 for every 3 rows</option><option value="0.8">4 for every 5 rows</option></select></div>
<div class="field"><label for="npk-band">Neckband (worked in the round)</label><select id="npk-band"><option value="1">Anything</option><option value="2">1×1 rib (multiple of 2)</option><option value="4" selected>2×2 rib (multiple of 4)</option></select></div></div>
</div><div class="result" aria-live="polite" id="npk-out"></div></div>
<p class="note" style="margin-top:12px">The 1-per-stitch and 3-for-4 rates are the standard ones (see the table above). The slope rate is our estimate: a curved edge is longer than its row count, so it takes about one stitch a row. If your pattern gives a number, use the pattern. Saved on this device only.</p>
'''

_pu83_test = '''<h2 id="test-ratio">Test your ratio before the real edge</h2>
<p><strong>Short answer:</strong> pick up along a few inches, knit an inch of the band and look. Flat? Carry on. Wavy? Too many stitches. Pulling the edge in? Too few. One row is quick to redo, a finished band isn't.</p>
<ol><li>Pick up along just the first few inches of the edge, or along the side of your gauge swatch. Karen Templer of KT's Slow Closet suggests a swatch bigger than 4 in for this, so the band has room to show its true behaviour.</li>
<li>Knit about an inch of the band in its stitch pattern (rib pulls in more than garter).</li>
<li>Lay it flat without stretching. The band should be the same length as the edge it sits on.</li>
<li><strong>Ripples or a frilly, stand-up collar</strong> mean too many stitches. <strong>A gathered, shortened edge</strong> means too few.</li>
<li>If one ratio is too many and the next is too few, mix them. Karen Templer alternated "3 of 4 rows, then 4 of 5", which gives 7 stitches for every 9 rows. Our calculator above gives you any in-between count if you choose "Work it out from my gauge".</li></ol>
<h2 id="hook">Picking up with a crochet hook or a smaller needle</h2>
<p><strong>Short answer:</strong> a crochet hook makes it easier to grab the yarn through tight edges. You don't need to know how to crochet.</p>
<ul><li><strong>Crochet hook:</strong> push the hook through the edge, catch the working yarn, pull a loop through, then slide the loop onto your needle. You can slip each loop onto the needle as you go, or gather a few on the hook first. Use a hook the size your yarn calls for, or smaller (Elizabeth Smith Knits).</li>
<li><strong>A much thinner needle:</strong> Cocoknits picks up on a very thin 2 mm (US 0) circular, counts and fixes the number, then knits the first right-side row onto the band's needle size, adding or knitting together stitches as needed.</li>
<li><strong>Divide the edge first:</strong> LoveCrafts lays a length of yarn along the edge, folds it in half to find the middle, then halves again; pins or markers at those points are your sections.</li></ul>
'''

_pu83_fix = '''<h2 id="problems">Picked-up band problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Band ripples or waves</td><td>Too many stitches for the edge</td><td>Pick up again at a lower rate (2 for 3 instead of 3 for 4), or decrease evenly on the first row</td></tr>
<tr><td>Edge gathers or puckers under the band</td><td>Too few stitches</td><td>Pick up at a higher rate (4 for 5), or increase evenly on the first row</td></tr>
<tr><td>Neckband stands up like a frill</td><td>Too many stitches on the sloped curves</td><td>Pick up fewer on the slopes only (try 4 for 5)</td></tr>
<tr><td>Neckband too tight to go over the head</td><td>Too few stitches, or a tight bind off</td><td>Pick up a few more, and use a <a href="@@BO@@">stretchy bind off</a></td></tr>
<tr><td>Holes where the bound off edge meets the slope</td><td>Picked up into the gap at the corner</td><td>Go one stitch in; pick up an extra stitch there and k2tog it on the next row</td></tr>
<tr><td>Left and right bands differ in length</td><td>Different counts, or one edge looser (row ends are often looser)</td><td>Use markers and count per section; mirror the numbers on both sides</td></tr>
<tr><td>Rib doesn't match where the round joins</td><td>Total isn't a multiple of 2 (1×1) or 4 (2×2)</td><td>Add or lose 1 to 3 stitches at the back neck on the first round, or use the planner above</td></tr>
<tr><td>A ridge inside the garment along the band</td><td>Normal: that's the edge stitch folded to the wrong side</td><td>Nothing to fix; it's what hides the wobbly edge stitch</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Our own guidance, drawn from the sources in the box below.</p>
'''

_pu83_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> every rate and method was checked against at least two established knitting '
             'sources: Purl Soho, Quince &amp; Co., Interweave, Wikipedia, Knotions, Cocoknits, Elizabeth Smith Knits, LoveCrafts and KT&#39;s Slow Closet. '
             'The slope rate, rounding and the problems table are our own estimates and guidance, and are labelled. Drawings, tables, the calculator and the planner '
             'are ours. Last checked 31 December 2026.</div>\n')

# 1. updated line + jump links after the quick answer
_q = pup.index('</div>', pup.index('<div class="quick">')) + 6
pup = pup[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 31 December 2026. Also on this page: '
                  '<a href="#neckline">necklines + neckline pick-up planner</a>, <a href="#test-ratio">testing your ratio</a>, '
                  '<a href="#hook">picking up with a crochet hook</a> and <a href="#problems">problems and fixes</a>.</p>') + pup[_q:]
# 2. neckline heading gets an id; planner goes after the neckline paragraph
pup = pup.replace('<h2>How do I pick up stitches around a neckline?</h2>', '<h2 id="neckline">How do I pick up stitches around a neckline?</h2>')
_i = pup.index('<h2>Why do I get holes, and how do I stop them?</h2>')
pup = pup[:_i] + _pu83_neck + _pu83_test + pup[_i:]
# 3. problems table + how-we-checked box before the button band line
_i = pup.index('<p>Knitting a cardigan button band?')
pup = pup[:_i] + _pu83_fix.replace("@@BO@@", href("how-to-bind-off-knitting.html")) + _pu83_box + pup[_i:]
assert all(x in pup for x in ('id="neckline"', 'id="npk-out"', 'id="test-ratio"', 'id="hook"', 'id="problems"', "Updated 31 December 2026", "Last checked 31 December 2026"))
assert "@@BO@@" not in pup
pu_faq += [
    ("How many stitches do I pick up around a neckline?", "Add up the parts: 1 per stitch along the bound off back and centre front, 3 for every 4 rows on the straight sides, and about 1 per row on the sloped curves. Mirror the counts on both sides and round to your rib multiple. The neckline planner on this page does the sums."),
    ("Can I pick up stitches with a crochet hook?", "Yes. Push the hook through the edge, catch the working yarn, pull a loop through and slide it onto your knitting needle. Use a hook the size your yarn calls for or smaller. No crochet skill is needed."),
    ("How do I know if I picked up too many stitches?", "Knit an inch of the band and lay it flat. If it ripples or a neckband stands up like a frill, there are too many. If the edge under it gathers, there are too few. Pick up again at a different rate, or fix the count evenly on the first row."),
    ("What size needle do I use to pick up stitches?", "A needle a size or more smaller than the band's makes it easier to get into the edge and gives a neater row. Some knitters use a very thin 2 mm circular, then knit the first row onto the band's needle size."),
]
