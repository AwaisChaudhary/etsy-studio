# 31 Dec 2026 RECOVERY run 82: improve /how-to-decrease-knitting (exec'd from plan44.py just before its SHOP_FOR/page() call).
# Patches kdp (page body) and kd_faq in place. Drawing, tables, the stitch count checker (kdk-*) and wording are ours.
# Sources (read 31 Dec 2026): Wikipedia "Decrease (knitting)" (k2tog tbl looks like ssk or s1-k1-psso but is quicker; s1-k1-psso
# can look less tidy than ssk; symmetric double decrease = slip 2 together knitwise, k1, pass both over); Purl Soho "Slip slip knit
# (ssk)" and Cocoknits "How to ssk more neatly" (slip the first knitwise and the second purlwise: lies flatter; Cocoknits also: work
# the ssk stitch through the back loop on the next row); Pacific Knit Co "Tutorial: wedge toe" (upd. 29 Apr 2026: k1, ssk ... k2tog,
# k1 at both sides = 4 per decrease round; alternate with plain rounds to about two thirds of the stitches, then every round to
# about a third, graft). Earlier sources (4 Dec): Gathered, Yarnspirations, Vogue Knitting, LoveCrafts, Nimble Needles, Love Life
# Yarn, Handy Little Me. Raglan, sleeve and crown rates follow from the decrease lines (arithmetic); tables are our guidance.
_N82, _B82, _T82, _L82, _P82 = "#1f2a44", "#b8326a", "#2f8f8a", "#9aa6c4", "#f6f1e6"


def _t82(x, y, t, s=18, a="middle", f=_N82, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _toe82_svg():
    """A wedge sock toe seen flat from above: 4 decreases a round, two at each side, every other round then every round."""
    s = f'<rect width="640" height="560" fill="#fff"/>'
    cw, rh, cx = 18, 26, 320
    y = 470
    w = 24
    plan = []                  # (stitches across, decrease?)
    for i in range(3):
        plan.append((w, False))
    for i in range(4):         # every other round: 4 decreases
        w -= 2; plan.append((w, True)); plan.append((w, False))
    for i in range(4):         # every round
        w -= 2; plan.append((w, True))
    for r, (n, dec) in enumerate(plan):
        yy = y - r * rh
        xl = cx - n * cw / 2
        for i in range(n):
            x = xl + i * cw + cw / 2
            col = _L82
            if dec and i == 1:
                col = _T82
            if dec and i == n - 2:
                col = _B82
            s += f'<path d="M{x - 8} {yy - 11} L{x} {yy + 8} L{x + 8} {yy - 11}" fill="none" stroke="{col}" stroke-width="{4.5 if col != _L82 else 3}" stroke-linejoin="round" stroke-linecap="round"/>'
    top_y = y - (len(plan) - 1) * rh - 22
    s += f'<path d="M{cx - w * cw / 2} {top_y} L{cx + w * cw / 2} {top_y}" stroke="{_N82}" stroke-width="3" stroke-dasharray="7 6"/>'
    s += _t82(cx + w * cw / 2 + 12, top_y + 6, f"graft the last {w * 2}", 16, a="start") + _t82(cx + w * cw / 2 + 12, top_y + 26, f"({w} each side)", 14, a="start", w="400")
    ry = lambda r: y - r * rh
    s += f'<path d="M108 {ry(3) + 10} L100 {ry(3) + 10} L100 {ry(10) - 12} L108 {ry(10) - 12}" fill="none" stroke="{_N82}" stroke-width="2"/>'
    s += _t82(92, (ry(3) + ry(10)) / 2 - 6, "every other", 15, a="end") + _t82(92, (ry(3) + ry(10)) / 2 + 14, "round", 15, a="end")
    s += f'<path d="M178 {ry(11) + 10} L170 {ry(11) + 10} L170 {ry(14) - 12} L178 {ry(14) - 12}" fill="none" stroke="{_N82}" stroke-width="2"/>'
    s += _t82(162, (ry(11) + ry(14)) / 2 - 6, "every", 15, a="end") + _t82(162, (ry(11) + ry(14)) / 2 + 14, "round", 15, a="end")
    s += f'<path d="M486 {ry(5) - 4} L514 {ry(5) - 4}" stroke="{_B82}" stroke-width="2.5"/>' + _t82(520, ry(5), "k2tog", 17, a="start", f=_B82) + _t82(520, ry(5) + 20, "leans right", 14, a="start", f=_B82, w="400")
    _xt = cx - w * cw / 2 + cw + cw / 2
    s += f'<path d="M214 52 L{_xt - 6} {ry(14) - 14}" stroke="{_T82}" stroke-width="2.5"/>' + _t82(200, 44, "ssk leans left", 16, f=_T82)
    s += _t82(cx, 520, "Decrease round: k1, ssk, knit to the last 3, k2tog, k1 on each side", 17)
    s += _t82(cx, 546, "48 stitches -> 32 every other round -> 16, then graft", 15, w="400")
    return ('<figure class="co-fig" style="max-width:560px"><svg viewBox="0 0 640 560" role="img" aria-label="A wedge sock toe drawn as rows of V stitches. '
            'After three plain rounds the toe narrows by one stitch at each edge on every other round, then on every round; a teal ssk sits one stitch in '
            'from the left edge and a berry k2tog one stitch in from the right. A dashed line at the top marks where the last 16 stitches are grafted." '
            'style="width:100%;height:auto">' + s + '</svg><figcaption><strong>A wedge toe, one side of the sock.</strong> The other side is the same, so each '
            'decrease round loses 4 stitches. Decreasing every other round first, then every round, makes the rounded wedge most socks use. Our own drawing.</figcaption></figure>')


_kd82_best = '''<h2 id="best">Which left-leaning decrease is neatest? Ssk vs skpo vs k2tog tbl</h2>
<p><strong>Short answer:</strong> ssk, with the second stitch slipped purlwise, is the neatest everyday partner for k2tog. Skpo looks a little looser, and k2tog tbl is the fastest but twists both stitches.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Decrease</th><th scope="col">How it looks next to a k2tog</th><th scope="col">Speed</th><th scope="col">Use it when</th></tr></thead><tbody>
<tr><td>Ssk (both slipped knitwise)</td><td>Close mirror; the top stitch can look a bit raised</td><td>Medium</td><td>The pattern says ssk and you're happy with the look</td></tr>
<tr><td>Ssk (knitwise, then purlwise)</td><td>Flatter, the closest mirror</td><td>Medium</td><td>Hat crowns, raglans, sock gussets: anywhere both leans show</td></tr>
<tr><td>Skpo (sl1, k1, psso)</td><td>Leans left but can look looser and less tidy</td><td>Medium</td><td>Older or UK patterns; garter stitch where it hardly shows</td></tr>
<tr><td>K2tog tbl</td><td>Leans left; both stitches twisted, so a little tighter</td><td>Fastest</td><td>Garter, textured stitches, or when you want speed over looks</td></tr>
</tbody></table></div>
<p>A second trick if your ssk still looks baggy: on the next row, work the top stitch of the ssk through the back loop (knit it tbl in the round, purl it tbl on a wrong-side row). That tightens it without changing the count.</p>
<p class="note">Wikipedia's decrease article says k2tog tbl looks like ssk or skpo but is quicker, and that skpo can look less tidy than ssk. Purl Soho and Cocoknits both recommend slipping the second stitch purlwise for a flatter ssk; Cocoknits gives the back-loop tip. The table is our summary.</p>
'''

_kd82_shapes = '''<h2 id="shapes">How often to decrease: rates for common shapes</h2>
<p>How many stitches you take away, and how often, decides the shape. These are the rates you'll meet most:</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Shape</th><th scope="col">Stitches lost</th><th scope="col">How often</th><th scope="col">Where</th></tr></thead><tbody>
<tr><td>Hat crown (8 sections)</td><td>8</td><td>Every other round, then every round from about 6 stitches a section</td><td>End of each section; draw the yarn through the last 8</td></tr>
<tr><td>Sock or mitten wedge toe</td><td>4</td><td>Every other round to about two thirds of the stitches, then every round to about a third</td><td>2 each side: k1, ssk ... k2tog, k1; graft what's left</td></tr>
<tr><td>Sleeve taper (cuff to elbow or top down)</td><td>2</td><td>Every 4 to 10 rows (your pattern or row gauge decides)</td><td>One stitch in from each edge, or each side of an underarm marker</td></tr>
<tr><td>Raglan yoke (bottom up)</td><td>8</td><td>Usually every other round or right-side row</td><td>One each side of the 4 raglan lines</td></tr>
<tr><td>V-neck</td><td>1 each side of the V</td><td>Usually every 2nd, 3rd or 4th row</td><td>A stitch or two in from the neck edge</td></tr>
<tr><td>Ribbed brim into the body</td><td>None</td><td>-</td><td>Decreases go at the top, not after the rib</td></tr>
</tbody></table></div>
''' + _toe82_svg() + '''
<p class="note">The wedge toe rate follows Pacific Knit Co's wedge toe tutorial and our <a href="@@SOCK@@">how to knit socks</a> page; crown, raglan and sleeve rates follow from the number of decrease lines. Your pattern's numbers always come first.</p>
<div class="tool" style="margin-top:14px"><div class="sheet">
<h3 style="margin-top:0">Stitch count checker for decreases</h3>
<p class="sub" style="margin-top:0">Lost count halfway down a crown, toe or sleeve? Enter how you started and how many rows (or rounds) you've worked, and see how many stitches you should have now.</p>
<div class="row2"><div class="field"><label for="kdk-s">Stitches before the first decrease row</label><input type="number" id="kdk-s" value="64" min="1" max="2000" inputmode="numeric"></div>
<div class="field"><label for="kdk-n">Stitches lost per decrease row</label><select id="kdk-n"><option value="1">1 (one edge, a V-neck side)</option><option value="2">2 (both edges, a sleeve)</option><option value="4" selected>4 (sock or mitten toe)</option><option value="6">6</option><option value="8">8 (hat crown, raglan)</option><option value="10">10</option><option value="12">12</option></select></div></div>
<div class="row2"><div class="field"><label for="kdk-e">Decrease every ... rows (1 = every row)</label><input type="number" id="kdk-e" value="2" min="1" max="60" inputmode="numeric"></div>
<div class="field"><label for="kdk-r">Rows or rounds worked so far</label><input type="number" id="kdk-r" value="9" min="0" max="2000" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="kdk-f">The first decrease was on</label><select id="kdk-f"><option value="1" selected>Row 1</option><option value="n">The last row of the first repeat (e.g. row 2, row 6)</option></select></div>
<div class="field"><label for="kdk-t">Stop at (optional, e.g. 32)</label><input type="number" id="kdk-t" value="" min="1" max="4000" inputmode="numeric"></div></div>
</div><div class="result" aria-live="polite" id="kdk-out"></div></div>
<p class="note" style="margin-top:12px">Simple arithmetic; count your stitches to compare. Saved on this device only.</p>
'''

_kd82_fix = '''<h2 id="problems">Knitting decrease problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>A hole beside an ssk</td><td>The stitch before it was loose</td><td>Snug the yarn after the decrease, or slip the second stitch purlwise</td></tr>
<tr><td>Ssk looks bigger than the k2tog</td><td>Both stitches slipped knitwise, a loose top stitch</td><td>Slip knitwise then purlwise, or work the top stitch tbl on the next row; blocking evens the rest</td></tr>
<tr><td>K2tog is too tight to get into</td><td>Tight tension on the row before, or the stitches sit far from the tip</td><td>Push the stitches to the tip and relax on the row before; use a pointier needle</td></tr>
<tr><td>Decreases lean the wrong way</td><td>K2tog and ssk swapped, or an ssk slipped purlwise twice</td><td>Ssk at the start of a right-side row, k2tog at the end; slip the first stitch knitwise</td></tr>
<tr><td>One stitch too many</td><td>A missed decrease (or a stray yarn over)</td><td>Add a k2tog in the next decrease row, or drop the yarn over off on the next row</td></tr>
<tr><td>One stitch too few</td><td>A doubled decrease or a dropped stitch while slipping</td><td>Check the last decrease for three loops caught together; pick up a dropped stitch with a crochet hook</td></tr>
<tr><td>Crown puckers or has a point</td><td>Decreasing every round too early</td><td>Keep a plain round between decreases until about 6 stitches a section are left</td></tr>
<tr><td>Hole where the toe or crown closes</td><td>Too many stitches left to draw up, or a loose last round</td><td>Decrease to 8 or fewer before drawing up; graft a toe; pull the tail snug twice</td></tr>
</tbody></table></div>
<p class="note">Causes and fixes are our own guidance, using the ssk tips from Purl Soho and Cocoknits.</p>
'''

_kd82_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> every decrease was checked against at least two established '
             'craft sources: Gathered, Yarnspirations, Vogue Knitting, LoveCrafts, Nimble Needles, Love Life Yarn and Handy Little Me (the basic decreases), '
             'Wikipedia, Purl Soho and Cocoknits (ssk, skpo and k2tog tbl compared; neater ssk), Pacific Knit Co and our sock page sources (wedge toe). '
             'Tables, the picker, the stitch count checker and every drawing are our own. Last checked 31 December 2026.</div>')

# 1. updated line + jump links after the quick answer
_q = kdp.index('</div>', kdp.index('<div class="quick">')) + 6
kdp = kdp[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 31 December 2026. Also on this page: '
                  '<a href="#best">ssk vs skpo vs k2tog tbl</a>, <a href="#purl">decreasing on a purl row</a>, <a href="#edges">decreasing at the edges</a>, '
                  '<a href="#shapes">how often to decrease + stitch count checker</a> and <a href="#problems">problems and fixes</a>.</p>') + kdp[_q:]
# 2. ssk vs skpo vs k2tog tbl after the skpo section
_i = kdp.index('<h2 id="purl">')
kdp = kdp[:_i] + _kd82_best + kdp[_i:]
# 3. shapes after the crown section, before rib/garter/lace
_i = kdp.index('<h2 id="rib">')
kdp = kdp[:_i] + _kd82_shapes.replace("@@SOCK@@", href("how-to-knit-socks.html")) + kdp[_i:]
# 4. problems list -> table
_i = kdp.index('<h2>Common decrease problems</h2>')
_j = kdp.index('</ul>', _i) + 5
kdp = kdp[:_i] + _kd82_fix + kdp[_j:]
kdp = kdp.replace("pick up a dropped stitch with a crochet hook</td>", f'<a href="{href("how-to-fix-a-dropped-stitch.html")}">pick up a dropped stitch</a> with a crochet hook</td>')
kdp = kdp.replace("blocking evens the rest</td>", f'<a href="{href("how-to-block-knitting-crochet.html")}">blocking</a> evens the rest</td>')
kdp = kdp.replace("Decrease to 8 or fewer before drawing up; graft a toe;", f'Decrease to 8 or fewer before drawing up (see <a href="{href("how-to-knit-a-hat.html")}">how to knit a hat</a>); graft a toe;')
# 5. how-we-checked box replaces the old note
_old = kdp[kdp.index('<p class="note">These are standard knitting techniques'):]
_old = _old[:_old.index('</p>') + 4]
kdp = kdp.replace(_old, _kd82_box)
assert all(x in kdp for x in ('id="best"', 'id="shapes"', 'id="kdk-out"', 'id="problems"', "Updated 31 December 2026", "Last checked 31 December 2026"))
assert "These are standard knitting techniques" not in kdp and "<li><strong>A hole next to the decrease:</strong>" not in kdp and "@@SOCK@@" not in kdp
kd_faq += [
    ("Is ssk better than skpo?", "Usually, yes. Both lean left and lose one stitch, but ssk lies flatter and mirrors k2tog more closely; skpo can look a little looser. K2tog tbl also leans left and is the quickest, but it twists both stitches."),
    ("How do you make an ssk look neater?", "Slip the first stitch knitwise and the second purlwise, then knit them together through the back loops. If it still looks loose, work its top stitch through the back loop on the next row."),
    ("How do you decrease for a sock toe?", "On each decrease round work k1, ssk, knit to the last 3 stitches of the half, k2tog, k1, on both halves: 4 stitches lost. Do this every other round until about two thirds of the stitches are left, then every round until about a third are left, and graft them together."),
    ("How many stitches will I have after decreasing?", "Take the stitches you started with, minus the stitches lost per decrease row times the number of decrease rows you've worked. For 64 stitches losing 4 every other round, after 9 rounds (5 decrease rounds) you have 44. The stitch count checker on this page does it for you."),
]
