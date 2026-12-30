# 30 Dec 2026 RECOVERY run 76: improve /scarf-size-chart (exec'd from build.py just before its page() call).
# Patches scf (page body) and scf_faq in place. Drawing, tables, the yarn-to-length tool and wording are ours.
# Sources (read 30 Dec 2026): Handwoven "Ask Madelyn: how long should a scarf be?" (upd. 15 Sep 2025: a narrow 6-9 in scarf worn
# draped about as long as the wearer is tall; looping or wrapping needs longer, e.g. 76 in; a wide thick scarf (10 in+) suits
# winding once or twice more than knots); Art of Manliness "A man's guide to the scarf" (upd. 25 Nov 2026: men's 50-90 in, most about
# 70 in; once round fine with medium length; twice round at least 72 in; Parisian needs a longer scarf unless the fabric is thin);
# Real Men Real Style "How to tie a scarf: 10 knots" (upd. 30 Dec 2026: 50-60 in for drape, once around, overhand; about 70 in ties
# almost every knot; 80 in+ for twice around); MR PORTER "Four ways to wear a scarf" (Dec 2026: Parisian knot more than 70 in, fine
# wool); KnittingHelp forum "Does wool yarn stretch during use?" (2008: superwash scarf grew from two wraps to four or five over years
# of wear; looser knitting and heavier yarn stretch more; washing/reblocking brings it back). Lengths for chunky knits and the
# problems table are our own guidance, labelled.
_N76, _B76, _T76, _G76, _P76 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#f4e9dc"


def _t76(x, y, t, s=22, a="middle", f=_N76, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _person76(cx):
    # simple head and shoulders, shared by the four panels
    return (f'<circle cx="{cx}" cy="70" r="30" fill="{_P76}" stroke="{_N76}" stroke-width="3"/>'
            f'<path d="M{cx - 70} 330 L{cx - 70} 170 Q{cx - 70} 120 {cx - 20} 116 L{cx + 20} 116 Q{cx + 70} 120 {cx + 70} 170 L{cx + 70} 330" '
            f'fill="#eef1f6" stroke="{_N76}" stroke-width="3"/>')


def _wear76_svg():
    s = '<rect width="880" height="440" fill="#fff"/>'
    # 1 draped: two straight ends
    c = 110
    s += _person76(c)
    s += f'<path d="M{c - 38} 104 Q{c} 128 {c + 38} 104" fill="none" stroke="{_B76}" stroke-width="22" stroke-linecap="round"/>'
    s += f'<rect x="{c - 50}" y="104" width="24" height="210" rx="4" fill="{_B76}"/><rect x="{c + 26}" y="104" width="24" height="210" rx="4" fill="{_B76}"/>'
    s += _t76(c, 380, "Draped", 30) + _t76(c, 422, "about your height", 26, f=_T76, w="400")
    # 2 once around: one wrap, ends front and back
    c = 330
    s += _person76(c)
    s += f'<path d="M{c - 40} 108 Q{c} 136 {c + 40} 108" fill="none" stroke="{_B76}" stroke-width="26" stroke-linecap="round"/>'
    s += f'<rect x="{c - 44}" y="112" width="24" height="150" rx="4" fill="{_B76}" transform="rotate(-6 {c - 32} 112)"/>'
    s += f'<path d="M{c + 30} 112 Q{c + 64} 130 {c + 74} 200" fill="none" stroke="{_B76}" stroke-width="20" stroke-linecap="round" opacity=".75"/>'
    s += _t76(c, 380, "Once around", 30) + _t76(c, 422, "50 to 60 in", 26, f=_T76, w="400")
    # 3 Parisian loop: folded, ends through the loop
    c = 550
    s += _person76(c)
    s += f'<path d="M{c - 40} 108 Q{c} 134 {c + 40} 108" fill="none" stroke="{_B76}" stroke-width="20" stroke-linecap="round"/>'
    s += f'<ellipse cx="{c - 12}" cy="160" rx="20" ry="26" fill="none" stroke="{_B76}" stroke-width="14"/>'
    s += f'<path d="M{c + 34} 112 Q{c + 10} 140 {c - 6} 160" fill="none" stroke="{_B76}" stroke-width="14"/>'
    s += f'<rect x="{c - 24}" y="176" width="20" height="120" rx="4" fill="{_B76}"/><rect x="{c - 2}" y="176" width="20" height="112" rx="4" fill="{_B76}" opacity=".8"/>'
    s += _t76(c, 380, "Parisian loop", 30) + _t76(c, 422, "70 in or more", 26, f=_T76, w="400")
    # 4 twice around: two wraps, short ends
    c = 770
    s += _person76(c)
    s += f'<path d="M{c - 42} 100 Q{c} 126 {c + 42} 100" fill="none" stroke="{_B76}" stroke-width="24" stroke-linecap="round"/>'
    s += f'<path d="M{c - 44} 126 Q{c} 154 {c + 44} 126" fill="none" stroke="{_B76}" stroke-width="24" stroke-linecap="round" opacity=".85"/>'
    s += f'<rect x="{c - 30}" y="140" width="22" height="90" rx="4" fill="{_B76}"/><rect x="{c + 8}" y="140" width="22" height="80" rx="4" fill="{_B76}" opacity=".8"/>'
    s += _t76(c, 380, "Twice around", 30) + _t76(c, 422, "72 to 80 in+", 26, f=_T76, w="400")
    return ('<figure class="co-fig"><svg viewBox="0 0 880 440" role="img" aria-label="Four ways to wear a scarf and the length each needs: draped with two '
            'straight ends, about the wearer\'s height; once around the neck, 50 to 60 inches; Parisian loop, folded in half with the ends pulled through the '
            'loop, 70 inches or more; twice around, 72 to 80 inches or more." style="width:100%;height:auto">' + s +
            '</svg><figcaption><strong>How you wear it decides how long to knit it.</strong> Our own drawing. Lengths are for a medium-weight adult scarf; '
            'chunky knits need a little more for each wrap.</figcaption></figure>')


_scf76_wear = f'''<h2 id="ways-to-wear">How long a scarf for each way to wear it</h2>
<p><strong>Short answer:</strong> 50 to 60 in is enough to wrap once or tie a simple knot, and a draped scarf looks best about as long as the wearer is tall; about 70 in ties a Parisian loop and most other knots; 72 to 80 in or more wraps twice with ends left hanging. Decide how the wearer ties their scarf before you choose a size.</p>
{_wear76_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Way to wear it</th><th scope="col">Length needed</th><th scope="col">Best width</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td>Draped, ends hanging</td><td>About the wearer's height</td><td>6 to 9 in</td><td>Ends fall to about the hips; no knot, so any thickness works</td></tr>
<tr><td>Once around</td><td>50 to 60 in</td><td>6 to 10 in</td><td>The easiest length to knit; one end front, one behind</td></tr>
<tr><td>Overhand or simple knot</td><td>50 to 60 in</td><td>5 to 8 in</td><td>Thinner scarves knot more neatly</td></tr>
<tr><td>Parisian (European) loop</td><td>70 in or more</td><td>5 to 8 in</td><td>Folded in half, so it needs length; bulky knits need 75 in+</td></tr>
<tr><td>Twice around</td><td>72 to 80 in or more</td><td>7 to 12 in</td><td>Warmest; each wrap of a chunky scarf eats about 2 to 4 in more</td></tr>
<tr><td>Wound like a cowl, no ends</td><td>75 to 90 in</td><td>8 to 12 in</td><td>Or make an infinity scarf (56 to 60 in around) and skip the knot</td></tr>
</tbody></table></div>
<p>Lengths come from scarf-tying guides by Art of Manliness, Real Men Real Style and MR PORTER and from Handwoven's sizing advice; the extra length for chunky knits is our own estimate, because a thick fabric goes round the neck in a bigger circle. Wide, thick scarves (10 in and up) wrap well but make bulky knots, so for a Parisian loop keep the scarf slim or pick a lighter yarn.</p>
'''

_scf76_tool = f'''<section style="padding-top:0"><div class="wrap"><h2 id="yarn-to-length">How long a scarf will my yarn make?</h2>
<p><strong>Short answer:</strong> one 200 yd skein of worsted knits a 7 in wide scarf about 40 in long in plain stitches, which is a child's scarf; two skeins make an adult scarf of about 80 in. Enter what you have and the checker works backwards from the yarn to the length, keeping a little spare for the bind off and ends.</p>
<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Yarn to scarf length checker</h3>
<div class="row2"><div class="field"><label for="syl-n">Skeins you have</label><input type="number" id="syl-n" value="2" min="0.25" max="40" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="syl-yd">Yards in one skein (label)</label><input type="number" id="syl-yd" value="200" min="10" max="3000" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="syl-y">Yarn weight</label><select id="syl-y">{sc_wopts}</select></div>
<div class="field"><label for="syl-c">Made with</label><select id="syl-c"><option value="1">Knitting</option><option value="1.27">Crochet</option></select></div></div>
<div class="row2"><div class="field"><label for="syl-w">Width (in)</label><input type="number" id="syl-w" value="7" min="2" max="30" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="syl-t">Stitch pattern</label><select id="syl-t"><option value="1">Plain: stockinette, sc or dc</option><option value="1.15">Garter or seed</option><option value="1.25">Ribbing or textured</option><option value="1.4">Cables or brioche</option></select></div></div>
</div><div class="result" aria-live="polite" id="syl-out"></div></div>
<p class="note" style="margin-top:12px">Same area model as the calculator at the top of this page, so the two agree: our estimates for typical gauge. It keeps back 5% for the bind off, weaving in and a gauge swatch you can unravel. Your swatch decides: weigh it and use our <a href="{href("yarn-yardage-calculator.html")}">yarn yardage calculator</a> if your skeins are part used.</p>
</div></section>
'''

_scf76_fix = '''<h2 id="problems">Scarf size problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Grew longer after wearing</td><td>Knitted fabric stretches under its own weight, more with heavy yarn and loose gauge</td><td>Wash or wet-block and dry flat; next time knit a heavy scarf an inch or two short and measure it flat, not hanging</td></tr>
<tr><td>Narrower than planned</td><td>Ribbing and cables pull in</td><td>Swatch in the real stitch; add about 15% more stitches for rib</td></tr>
<tr><td>Looks narrow and rolls up</td><td>Stockinette edges curl</td><td>Use garter, seed or rib, or add a garter border of 3 to 4 stitches each side</td></tr>
<tr><td>Wider at one end</td><td>Tension changed, or stitches added by mistake</td><td>Count stitches every few inches; a stitch marker every 10 helps</td></tr>
<tr><td>Ran out before it was long enough</td><td>Stitch pattern or yarn took more than planned</td><td>Add a stripe or matching ends in a second colour; check with the checker above before you start</td></tr>
<tr><td>Too short to knot</td><td>Sized for draping</td><td>Pick up and add a few inches at one end, or wear it once around</td></tr>
<tr><td>Knot is lumpy</td><td>Scarf too thick or wide for that knot</td><td>Wrap it instead, or fold it in half lengthways before tying</td></tr>
<tr><td>Fringe ends uneven</td><td>Strands cut freehand</td><td>Wrap the yarn round a book or card of the right size and cut once</td></tr>
</tbody></table></div>
<p>The stretch is real: a knitter on the KnittingHelp forum reported a superwash wool scarf going from two wraps to four or five over years of daily wear, and the fix other knitters gave was simply to wash and reblock it. See <a href="@@BL@@">how to block knitting and crochet</a>.</p>
'''.replace("@@BL@@", href("how-to-block-knitting-crochet.html"))

_scf76_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> scarf sizes were checked against the Madison Knitters\' Guild '
              'sizing guide, Desert Blossom Crafts, AllFreeCrochet, Sew Guide and Handwoven; lengths for each way of wearing a scarf against Art of Manliness, '
              'Real Men Real Style and MR PORTER; typical gauge is the middle of the Craft Yarn Council ranges. Yarn amounts and the extra length for chunky '
              'knits are our estimates from one area model shared with our yarn calculator. Drawings, tables and both calculators are our own. '
              'Last checked 30 December 2026.</div>')

_i = scf.index('<section style="padding-top:0"><div class="narrow prose">\n<h2>Is there a rule for scarf length?</h2>')
scf = scf[:_i] + _scf76_tool + scf[_i:]
_i = scf.index('<h2>How wide should a scarf be?</h2>')
scf = scf[:_i] + _scf76_wear + scf[_i:]
_i = scf.index('<h2>Are scarves safe for toddlers?</h2>')
scf = scf[:_i] + _scf76_fix + scf[_i:]
_i = scf.rindex('</div></section>')
scf = scf[:_i] + _scf76_box + scf[_i:]
_q = scf.index('</div>', scf.index('<div class="quick">')) + 6
scf = scf[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 30 December 2026. Also on this page: '
                  '<a href="#yarn-to-length">how long a scarf your yarn will make</a>, <a href="#ways-to-wear">length for each way to wear it</a> '
                  'and <a href="#problems">scarf size problems and fixes</a>.</p>') + scf[_q:]
assert all(x in scf for x in ('id="ways-to-wear"', 'id="yarn-to-length"', 'id="syl-out"', 'id="problems"', "Updated 30 December 2026", "Last checked 30 December 2026"))
assert scf.count('id="problems"') == 1 and scf.count('Last checked') == 1
scf_faq += [
    ("How long should a scarf be to wrap twice?", "About 72 to 80 in or more for an adult, so the ends still hang after two wraps. Chunky scarves need a few inches more, because each wrap of a thick fabric uses more length."),
    ("How long should a scarf be for a Parisian knot?", "About 70 in or more. The scarf is folded in half before the ends go through the loop, so short scarves won't tie it; a slim, light scarf ties the neatest knot."),
    ("How long a scarf can I knit with one skein?", "One 200 yd skein of worsted makes a 7 in wide knitted scarf about 40 in long in plain stitches, by our estimate: a child's scarf or a cowl. Use two skeins for an adult scarf, or the checker on this page for your yarn."),
    ("Why did my knitted scarf get longer?", "Knitted fabric stretches under its own weight, more so with heavy yarn, loose gauge and long wear. Washing or wet blocking and drying it flat usually brings it back. Measure a new scarf lying flat, not hanging."),
]
