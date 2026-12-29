# 29 Dec 2026 RECOVERY run 67: improve /how-to-knit-mittens (exec'd from plan21.py just before its SHOP_FOR/page() call).
# Patches mkm (page body) and mkm_faq in place. Drawings, tables, the fit checker and wording are ours.
# Sources (read 29 Dec 2026): Pacific Knit Co "Tutorial: afterthought thumb" (29 Apr 2026: waste yarn knit across the thumb
# stitches, slipped back and knitted over; pick up the row below and above on 2 needles, pick up 2 at each corner, knit to ~1 cm
# short, k2tog round to 5-6 sts; simpler, doesn't interrupt charts; place on a plain round); Pacific Knit Co "Tutorial: thumb
# gusset" (5 May 2026: M1L/M1R either side of markers, 2 plain rounds, repeat; gusset sts on waste yarn, cast on 3 over the gap;
# roomier, more comfortable shape, a little more work); Berroco "Emily explains: afterthought thumb" (Oct 2015: knit roughly half the
# thumb stitches in waste yarn; keeps colourwork going); Love Life Yarn "Best yarn for mittens" (upd. 11 Dec 2026: wool warmest, holds
# heat when damp; acrylic washes well but less warm when wet; cotton not for warmth; non-superwash merino mitten felted in the
# washer; adult worsted mittens ~150-220 yd); The Creative Folk "Yarn for knitting mittens" (upd. 12 Apr 2026: wool breathes,
# wicks and insulates; cotton not very elastic; mohair can itch).
_N7, _B7, _T7, _G7 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"


def _t7(x, y, t, s=22, a="middle", f=_N7, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _mit7(ox, gusset):
    # one mitten outline, cuff at the bottom
    s = f'<path d="M{ox + 60} 300 L{ox + 60} 120 C{ox + 60} 40 {ox + 190} 40 {ox + 190} 120 L{ox + 190} 300 Z" fill="#f6f1e7" stroke="{_N7}" stroke-width="2.5"/>'
    s += "".join(f'<path d="M{ox + x} 250 V300" stroke="{_T7}" stroke-width="5"/>' for x in range(70, 190, 14))
    if gusset:
        s += f'<path d="M{ox + 60} 240 L{ox + 60} 170 C{ox + 30} 165 {ox + 18} 150 {ox + 20} 120 C{ox + 22} 100 {ox + 50} 100 {ox + 60} 130" fill="#f6f1e7" stroke="{_N7}" stroke-width="2.5"/>'
        s += f'<path d="M{ox + 62} 240 L{ox + 92} 175 L{ox + 62} 175 Z" fill="{_G7}" opacity=".55" stroke="{_G7}" stroke-width="2"/>'
        s += _t7(ox + 125, 338, "gusset from the cuff", 22)
    else:
        s += f'<path d="M{ox + 60} 205 C{ox + 30} 200 {ox + 18} 170 {ox + 22} 140 C{ox + 26} 115 {ox + 52} 112 {ox + 60} 140" fill="#f6f1e7" stroke="{_N7}" stroke-width="2.5"/>'
        s += f'<path d="M{ox + 62} 205 H{ox + 96}" stroke="{_B7}" stroke-width="6"/><path d="M{ox + 62} 140 H{ox + 96}" stroke="{_B7}" stroke-width="2" stroke-dasharray="4 4"/>'
        s += _t7(ox + 125, 338, "waste yarn row", 22)
    return s


def _thumb67_svg():
    s = '<rect width="640" height="352" fill="#fff"/>'
    s += _mit7(20, True) + _mit7(340, False)
    s += _t7(145, 30, "Thumb gusset", 26, w="700") + _t7(465, 30, "Afterthought thumb", 26, w="700")
    return ('<figure class="co-fig"><svg viewBox="0 0 640 352" role="img" aria-label="Two mittens: on the left a triangle of gusset stitches grows '
            'from the cuff to the thumb; on the right a straight line of waste yarn marks where an afterthought thumb is picked up later">' + s +
            '</svg><figcaption class="note">Our own drawing. Gold: the gusset triangle. Berry: the waste yarn row of an afterthought thumb.</figcaption></figure>')


_MK67_TOOL = '''<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Mitten fit checker</h3>
<p style="margin-top:0">Using a pattern, or your mitten is already on the needles? Check how wide it will come out on your hand.</p>
<div class="row2"><div class="field"><label for="mkf-n">Stitches around the hand (not counting the thumb)</label><input type="number" id="mkf-n" value="40" min="12" max="120" step="1" inputmode="numeric"></div>
<div class="field"><label for="mkf-g">Your gauge: stitches per 4 in (10 cm)</label><input type="number" id="mkf-g" value="20" min="8" max="40" step="0.5" inputmode="decimal"></div></div>
<div class="field"><span class="label" id="mkf-u-l">Hand measured in</span><div class="seg" role="group" aria-labelledby="mkf-u-l" id="mkf-u"><button type="button" data-v="in" aria-pressed="true">inches</button><button type="button" data-v="cm" aria-pressed="false">cm</button></div></div>
<div class="field"><label for="mkf-h">Hand around the knuckles</label><input type="number" id="mkf-h" value="7.5" min="4" max="11" step="0.25" inputmode="decimal"></div>
</div><div class="result" aria-live="polite" id="mkf-out"></div></div>'''

_mk67_fit = f'''<h2 id="fit">Will my mittens fit? Check the stitch count</h2>
<p><strong>Short answer:</strong> divide the stitches around the hand by your stitches per inch. That is the mitten's width all the way round. Aim for your hand measurement or up to half an inch more. More than about an inch bigger and the cold gets in; more than an inch smaller and the mitten is tight over the knuckles. Measure your gauge on a swatch knitted in the round with the needles you will use, because mitten fabric is knitted firm.</p>
{_MK67_TOOL}
'''

_mk67_yarn = f'''<h2 id="yarn">Warmest yarn for mittens</h2>
<p><strong>Short answer:</strong> wool. It keeps you warm even when it gets damp from snow, and a firm wool fabric blocks the wind. Superwash wool or a wool blend is the easy-care choice for children's mittens. Acrylic washes well but is less warm once it is wet, and cotton is the one to avoid for winter: it soaks up water and holds the cold.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Yarn</th><th scope="col">Warm when wet?</th><th scope="col">Washing</th><th scope="col">Good for</th></tr></thead><tbody>
<tr><td><strong>Wool (not superwash)</strong></td><td>Yes, the warmest</td><td>Hand wash; felts and shrinks in a hot wash</td><td>Snow, outdoor work, mittens you will felt on purpose</td></tr>
<tr><td><strong>Superwash wool / merino</strong></td><td>Yes</td><td>Machine washable (check the label)</td><td>Children's mittens, everyday wear</td></tr>
<tr><td><strong>Wool and acrylic blend</strong></td><td>Mostly</td><td>Usually machine washable</td><td>A budget middle ground</td></tr>
<tr><td><strong>Acrylic</strong></td><td>Less warm when wet</td><td>Machine washable, very hard-wearing</td><td>Dry cold, wool allergies, school mittens that get lost</td></tr>
<tr><td><strong>Mohair or angora blends</strong></td><td>Yes, and fluffy</td><td>Hand wash cold</td><td>An extra-warm halo; can itch sensitive skin</td></tr>
<tr><td><strong>Cotton</strong></td><td>No, stays cold and wet</td><td>Machine washable</td><td>Not for winter mittens</td></tr>
</tbody></table></div>
<p>Whatever the fibre, knit it on a needle one or two sizes smaller than the label so the stitches close up. A loose, open mitten is cold in any yarn. If you knit with a 100% wool that isn't superwash, keep it out of the washing machine unless you want it smaller and thicker.</p>
'''

_mk67_thumb = f'''<h2 id="thumb-styles">Thumb gusset or afterthought thumb?</h2>
<p><strong>Short answer:</strong> a <strong>gusset</strong> (what the writer above uses) adds a growing triangle of stitches at the base of the thumb, so the mitten has room where your hand is widest. An <strong>afterthought thumb</strong> skips the shaping: you knit one row of the thumb stitches in waste yarn, finish the whole mitten, then pull the waste yarn out and knit the thumb from the live stitches. The gusset fits more comfortably; the afterthought thumb is simpler and leaves stripes and colourwork unbroken.</p>
{_thumb67_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col"></th><th scope="col">Thumb gusset</th><th scope="col">Afterthought thumb</th></tr></thead><tbody>
<tr><td><strong>How it's made</strong></td><td>Increase 2 stitches every third round between markers, then hold the gusset stitches</td><td>Knit the thumb stitches with waste yarn, slip them back and knit them again, carry on</td></tr>
<tr><td><strong>Fit</strong></td><td>Roomier across the palm, follows the hand</td><td>Straighter; can pull a little at the base of the thumb</td></tr>
<tr><td><strong>Effort</strong></td><td>A bit more counting</td><td>Easiest: no shaping at all</td></tr>
<tr><td><strong>Stripes and colourwork</strong></td><td>The gusset interrupts the pattern</td><td>Pattern runs straight across the palm</td></tr>
<tr><td><strong>Can you place it later?</strong></td><td>No, it is planned from the cuff</td><td>Yes, you can even cut in a thumb on a finished tube</td></tr>
</tbody></table></div>
<h3>How to knit an afterthought thumb</h3>
<ol><li><strong>Mark the thumb</strong> where the gusset would end: knit about half as many stitches as the thumb needs (7 to 9 for an adult worsted mitten of 36 to 40 stitches) with a contrast waste yarn, because you pick up stitches above and below them later, slip them back to the left needle and knit them again with your main yarn. Keep this on a plain round if you are working a colour chart.</li>
<li><strong>Finish the hand and the top</strong> as usual.</li>
<li><strong>Pick up the thumb:</strong> slide one needle through the stitches below the waste yarn and one through the stitches above, then pull the waste yarn out.</li>
<li><strong>Close the corners:</strong> knit around, picking up 2 extra stitches at each corner where the holes form.</li>
<li><strong>Knit the thumb</strong> until it reaches about 1/4 in (0.5 cm) short of your thumb tip, then k2tog all round until 5 or 6 stitches remain and draw the tail through them.</li></ol>
'''

_mk67_fix = f'''<h2 id="problems">Mitten problems and how to fix them</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Mitten flaps round the hand</td><td>Gauge looser than planned, or too many stitches</td><td>Check it with the <a href="#fit">fit checker</a>; go down a needle size or cast on 4 fewer</td></tr>
<tr><td>Tight over the knuckles</td><td>Too few stitches, or a firm swatch measured flat</td><td>Cast on 4 more, or go up a needle size for the hand</td></tr>
<tr><td>Cuff slides down the wrist</td><td>Rib knitted on the hand needle size</td><td>Work the cuff one size smaller, or switch to k1, p1 rib</td></tr>
<tr><td>Holes either side of the thumb</td><td>Gap where the thumb meets the hand</td><td>Pick up 2 or 3 stitches in each gap and k2tog them on the next round (see below)</td></tr>
<tr><td>Thumb too short or too long</td><td>Thumbs vary more than hands</td><td>Try it on: start the decreases when it reaches the middle of your thumbnail</td></tr>
<tr><td>Fingers hit the end of the mitten</td><td>Top decreases started too early</td><td>Knit the hand until it covers the tip of the little finger before decreasing</td></tr>
<tr><td>Pointy top</td><td>Decreasing every round from the start</td><td>Decrease every other round at first, then every round for the last few</td></tr>
<tr><td>Second mitten a different size</td><td>Tension changed, or rounds not counted</td><td>Write the round counts on the first mitten and use the same needles</td></tr>
</tbody></table></div>
'''

_h = '<h2>Mitten size chart</h2>'
_i = mkm.index(_h)
mkm = mkm[:_i] + _mk67_yarn + _h + mkm[_i + len(_h):]
_h = '<h2>How the thumb gusset works</h2>'
_i = mkm.index(_h)
mkm = mkm[:_i] + _mk67_fit + _h + mkm[_i + len(_h):]
_h = '<h2>Fixing holes at the thumb</h2>'
_i = mkm.index(_h)
mkm = mkm[:_i] + _mk67_thumb + _mk67_fix + _h + mkm[_i + len(_h):]
_q = mkm.index('</div>', mkm.index('<div class="quick">')) + 6
mkm = mkm[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 29 December 2026. Also on this page: <a href="#yarn">warmest yarn for mittens</a>, '
                  '<a href="#fit">a fit checker</a>, <a href="#thumb-styles">gusset vs afterthought thumb</a> and <a href="#problems">mitten problems and fixes</a>.</p>') + mkm[_q:]
_old = mkm[mkm.index('<p class="note">Pattern, drawings and wording are our own'):]
_old = _old[:_old.index('</p>') + 4]
mkm = mkm.replace(_old, '<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> the construction (rib cuff, M1 thumb gusset every third round, '
                  'band decreases) was checked against Yarnspirations, Gathered and Handy Little Me beginner mittens; the gusset and afterthought thumb steps against Pacific Knit Co and Berroco; '
                  'the yarn table against Love Life Yarn and The Creative Folk. Hand sizes are typical figures and gauges are firm versions of the Craft Yarn Council ranges; '
                  'round counts, lengths and yardage are our estimates, so try the mitten on as you go. Drawings, tables, the pattern writer and the fit checker are our own. '
                  'Last checked 29 December 2026.</div>')
assert all(x in mkm for x in ('id="yarn"', 'id="fit"', 'id="mkf-out"', 'id="thumb-styles"', 'id="problems"', "Updated 29 December 2026", "Last checked 29 December 2026"))
assert 'Pattern, drawings and wording are our own' not in mkm
mkm_faq += [
    ("What is the warmest yarn for mittens?", "Wool. It stays warm even when damp and a firm wool fabric blocks wind. Superwash wool is the machine-washable version; acrylic is less warm once wet, and cotton isn't a good choice for winter."),
    ("What is an afterthought thumb?", "A thumb with no gusset: you knit the thumb stitches with waste yarn, finish the mitten, then pull the waste yarn out and knit the thumb from the opened stitches. It is simpler and keeps stripes unbroken, but a gusset fits more comfortably."),
    ("How do I know if my mittens will fit?", "Divide the stitches around the hand by your stitches per inch. The result should match your hand around the knuckles, or be up to half an inch bigger. The fit checker on this page does the sum."),
    ("Why are there holes by my mitten thumb?", "The corners where the thumb joins the hand open up when you pick up the thumb. Pick up 2 or 3 extra stitches in each corner and knit them together on the next round, then close any small gap with the yarn tail."),
]
