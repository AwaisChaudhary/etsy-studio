# 29 Dec 2026 RECOVERY run 69: improve /how-to-knit-a-cowl (exec'd from plan23.py just before its SHOP_FOR/page() call).
# Patches kcw (page body) and kcw_faq in place. Drawings, tables, the one-skein tool and wording are ours.
# Sources (read 29 Dec 2026): Dummies "Avoid a gap at the join in circular knitting" (upd. 26 Mar 2016: swap first and last stitch,
# cast on 1 extra and k2tog, knit a few stitches with tail and working yarn held together, tidy with the tail when weaving in);
# Purl Soho "Joining to work in the round" (13 Jul 2023, mod. 4 Mar 2026: stitches must not spiral round the needle; marker; slight
# gap mostly closes and weaving in the tail closes it); Berroco "Ask Amanda: how do I join my knitting in the round?" (Jan 2013: spin the
# stitches to remove a twist before the first stitch is knit; knit 1 row flat first and sew the small gap; a reader found starting over
# the only fix after 5 rounds); Cocoknits "How to join in the round without twisting" (work 1 row flat, then join; an accidental twist
# turns the tube into a moebius); Make: "Crocheted mobius cowl" (21 Feb 2012: a half twist before joining; over-twisting gives a twisted
# loop, not a mobius; a mobius has one side and one edge).
_N9, _B9, _T9, _G9 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"
import math as _m9


def _t9(x, y, t, s=22, a="middle", f=_N9, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _pt9(cx, cy, r, deg):
    a = _m9.radians(deg - 90)
    return cx + r * _m9.cos(a), cy + r * _m9.sin(a)


def _ring9(cx, cy, twisted):
    s = f'<circle cx="{cx}" cy="{cy}" r="110" fill="none" stroke="{_N9}" stroke-width="5"/>'
    # stitches: small loops sitting on the needle
    for d in range(0, 360, 20):
        x, y = _pt9(cx, cy, 110, d)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#f6f1e7" stroke="{_B9}" stroke-width="2.5"/>'
    if not twisted:
        s += f'<circle cx="{cx}" cy="{cy}" r="84" fill="none" stroke="{_T9}" stroke-width="4" stroke-dasharray="8 5"/>'
    else:
        # edge runs inside, then wraps over the needle to the outside and back
        p = "M"
        for d in range(40, 321, 10):
            x, y = _pt9(cx, cy, 84, d)
            p += f"{x:.1f} {y:.1f} L"
        for d, r in ((330, 100), (340, 122), (350, 136), (0, 136), (10, 122), (20, 100), (30, 86), (40, 84)):
            x, y = _pt9(cx, cy, r, d)
            p += f"{x:.1f} {y:.1f} L"
        s += f'<path d="{p[:-2]}" fill="none" stroke="{_T9}" stroke-width="4" stroke-dasharray="8 5"/>'
        x, y = _pt9(cx, cy, 150, 0)
        s += _t9(x, y - 6, "edge crosses the needle", 21, f=_B9, w="600")
    return s


def _join69_svg():
    s = '<rect width="640" height="380" fill="#fff"/>'
    s += _ring9(160, 190, False) + _ring9(480, 190, True)
    s += _t9(160, 350, "Ready to join", 26, f=_T9, w="600") + _t9(480, 350, "Twisted: spin it back", 26, f=_B9, w="600")
    s += _t9(160, 196, "edge all inside", 22, f=_T9)
    return ('<figure class="co-fig"><svg viewBox="0 0 640 380" role="img" aria-label="Two circular needles seen from above. Left: the cast-on edge, drawn as a dashed '
            'line, stays inside the ring all the way round, ready to join. Right: the cast-on edge crosses over the needle at the top, which means the stitches are '
            'twisted and need spinning back before joining">' + s +
            '</svg><figcaption class="note">Our own drawing, looking down on the needle. Before the first stitch of round 1, follow the cast-on edge all the way round: '
            'it must stay on the inside of the ring. If it crosses over the needle anywhere, spin those stitches back.</figcaption></figure>')


def _mob69_svg():
    s = '<rect width="640" height="300" fill="#fff"/>'
    s += f'<rect x="60" y="80" width="520" height="110" rx="6" fill="#f6f1e7" stroke="{_N9}" stroke-width="3"/>'
    for x in range(80, 570, 22):
        s += f'<path d="M{x} 92 V178" stroke="{_B9}" stroke-width="2" opacity=".35"/>'
    s += _t9(48, 92, "1", 26, "end", _B9, "700") + _t9(48, 192, "2", 26, "end", _T9, "700")
    s += _t9(592, 92, "3", 26, "start", _B9, "700") + _t9(592, 192, "4", 26, "start", _T9, "700")
    s += f'<path d="M560 60 C620 30 640 120 600 230" fill="none" stroke="{_G9}" stroke-width="4" marker-end="url(#ar9)"/>'
    s += f'<defs><marker id="ar9" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{_G9}"/></marker></defs>'
    s += _t9(320, 42, "Knitted strip (reversible stitch)", 28, f=_N9, w="600")
    s += _t9(320, 236, "Plain loop: sew 1 to 3 and 2 to 4", 27, f=_N9)
    s += _t9(320, 272, "Twisted: flip one end, sew 1 to 4 and 2 to 3", 25, f=_B9, w="600")
    return ('<figure class="co-fig"><svg viewBox="0 0 640 300" role="img" aria-label="A flat knitted strip with its corners numbered 1 and 2 on the left, 3 and 4 on '
            'the right. Sewing 1 to 3 and 2 to 4 makes a plain loop; flipping one end over first and sewing 1 to 4 and 2 to 3 makes a twisted, mobius-style cowl">' + s +
            '</svg><figcaption class="note">Our own drawing. One half turn of one end, before you sew, is all the twist you need.</figcaption></figure>')


_KC69_TOOL = '''<div class="tool"><div class="sheet">
<h3 style="margin-top:0">One-skein cowl planner</h3>
<p style="margin-top:0">Got one ball (or a part ball) and want to know how tall a cowl it will make? Enter the yardage from the label.</p>
<div class="row2"><div class="field"><label for="kys-yd">Yarn you have (yards)</label><input type="number" id="kys-yd" value="150" min="20" max="2000" step="1" inputmode="numeric"></div>
<div class="field"><label for="kys-y">Yarn weight</label><select id="kys-y"><option value="3">DK / light (3)</option><option value="4">Worsted / aran (4)</option><option value="5" selected>Chunky / bulky (5)</option><option value="6">Super bulky (6)</option><option value="7">Jumbo (7)</option></select></div></div>
<div class="row2"><div class="field"><label for="kys-c">Circumference</label><select id="kys-c"><option value="18">18 in: child neck warmer</option><option value="22">22 in: snug neck warmer</option><option value="26" selected>26 in: classic cowl</option><option value="56">56 in: long loop</option></select></div>
<div class="field"><label for="kys-s">Stitch</label><select id="kys-s"><option value="rib" selected>Rib, seed or garter</option><option value="st">Stockinette with rib edges</option></select></div></div>
</div><div class="result" aria-live="polite" id="kys-out"></div></div>'''

_kc69_join = f'''<h2 id="join">Join in the round without a twist, and close the gap</h2>
<p><strong>Short answer:</strong> before you knit the first stitch, lay the needle on a table and follow the cast-on edge all the way round: it must sit on the inside of the ring and never wrap over the needle. If it does, spin those stitches back. Once you have knitted a round or two, a twist can't be undone, so this check matters more than anything else on a cowl. The small gap at the join closes up when you weave in the tail.</p>
{_join69_svg()}
<ol><li>Cast on, then turn the needle so the working yarn hangs from the right tip and the first cast-on stitch is on the left tip.</li>
<li>Check the edge all round, as in the drawing. On a 16 in needle a long cast on can be crowded; slide the stitches round the cable a few at a time as you check.</li>
<li>Place a marker on the right needle, then knit the first stitch on the left tip, pulling the yarn snug.</li>
<li>Check again after the first few stitches: the edge should still sit inside.</li></ol>
<p><strong>Nervous about twisting?</strong> Knit one row flat first, then join. The extra row makes the edge firm and easy to see, and you sew the tiny step at the bottom closed with the tail later.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Way to close the gap</th><th scope="col">How</th><th scope="col">Good for</th></tr></thead><tbody>
<tr><td>Weave the tail across</td><td>When finishing, take the cast-on tail across the gap to the other side, then weave it in</td><td>Every cowl; often all you need</td></tr>
<tr><td>Extra stitch</td><td>Cast on 1 more than you need, slip it to the left needle and knit it together with the first stitch</td><td>Chunky yarn, where gaps show most</td></tr>
<tr><td>Swap the end stitches</td><td>Slip the first stitch to the right needle, lift the last cast-on stitch over it onto the left needle</td><td>A neat, firm join with no extra count</td></tr>
<tr><td>Knit with two strands</td><td>Knit the first 3 or 4 stitches with the tail and working yarn held together, then drop the tail</td><td>Quick and secure; count those double stitches as one next round</td></tr>
</tbody></table></div>
<p><strong>Found a twist after a few rounds?</strong> There is no way to untwist knitted rounds; the honest fix is to pull the needle out, rip back to the cast on and start again. If the cowl is in rib, seed or garter, which look the same on both sides, you can also keep going and call it a twisted cowl, as long as it still pulls comfortably over your head. That's our tip; stockinette shows its purl side on the twist.</p>
'''

_kc69_skein = f'''<h2 id="one-skein">How big a cowl will one skein make?</h2>
<p><strong>Short answer:</strong> about 150 yards of chunky yarn makes a classic 26 in cowl roughly 8 to 10 in tall in rib, and the same yardage in worsted makes one about 6 to 7 in tall. If one ball isn't enough for the height you want, knit a snugger circumference or switch to stockinette with rib edges, which uses a little less yarn. The planner below works it out from your label, keeping some back for the bind-off and ends.</p>
{_KC69_TOOL}
<p>Yarn use is an estimate from typical gauges for each weight, so for a ball you can't replace, knit until about a tenth of it is left, then work the last rib rounds and bind off. Weighing helps: if 3 in of cowl used 30 g, each further inch uses about 10 g. For a part ball with no label, weigh it and use the <a href="{href("yarn-yardage-calculator.html")}">yarn yardage calculator</a> to get the yards first.</p>
'''

_kc69_twist = f'''<h2 id="twisted">How to knit a twisted (mobius-style) infinity cowl the easy way</h2>
<p><strong>Short answer:</strong> knit a long flat strip in a stitch that looks the same on both sides, such as garter, seed or rib. Give one end a single half turn, then sew the short ends together. The half twist makes the cowl drape in a soft fold at the front and means it has only one edge running all the way round.</p>
{_mob69_svg()}
<ol><li>Pick a size: 26 to 30 in long for a one-wrap twisted cowl, 50 to 60 in for a long loop to wrap twice. Use the writer above for the stitch count, treating the height as the width of your strip.</li>
<li>Cast on for the width (for example 7 to 10 in) and knit flat until the strip is as long as the circumference you want. Leave a long tail for sewing.</li>
<li>Lay the strip flat, flip one end over once (a half turn, not a full one), and sew the cast-on edge to the bind-off edge with mattress stitch or a three-needle bind-off.</li></ol>
<p>A true mobius is knitted from the middle out with a special cast on, which is lovely but fiddly for a first cowl. This flat method gives the same twisted look with only knit and purl. Twist more than once and you get a twisted loop that won't lie flat, so check for one flip before sewing.</p>
'''

_kc69_fix = '''<h2 id="problems">Cowl problems and how to fix them</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Won't pull over your head</td><td>Too few stitches, or a tight cast on or bind-off</td><td>Aim for at least 22 in round for adults; bind off with a needle one or two sizes bigger, in pattern</td></tr>
<tr><td>Twisted after a few rounds</td><td>The cast on wrapped over the needle at the join</td><td>Rip back and rejoin; or, in a reversible stitch, keep it as a twisted cowl</td></tr>
<tr><td>Gap or step at the join</td><td>Normal for the first round</td><td>Weave the tail across the gap; use an extra stitch next time</td></tr>
<tr><td>Edges roll up</td><td>Stockinette curls at both ends</td><td>Add 1 to 2 in of rib or garter at each edge; blocking alone won't stop it</td></tr>
<tr><td>Floppy, holey fabric</td><td>Needles too big for the yarn</td><td>Go down one or two sizes; cowl fabric should feel cushy, not lacy, unless it's meant to be</td></tr>
<tr><td>Stitches won't reach round the needle</td><td>Cable too long for the circumference</td><td>Use a 16 in circular for cowls up to about 28 in, or magic loop on a long cable</td></tr>
<tr><td>Rib looks wonky at the start of the round</td><td>Stitch count isn't a multiple of the rib</td><td>Cast on a multiple of 4 for 2x2 rib, or 2 for 1x1 rib; the writer rounds it for you</td></tr>
<tr><td>Ran out of yarn near the top</td><td>Yardage under-estimated</td><td>Bind off early and add a contrast rib band; check first with the one-skein planner</td></tr>
</tbody></table></div>
'''

# one-skein planner + join section before "Which stitch is best"; twisted cowl after the straight-needles answer; problems before "How long"
_h = '<h2>Which stitch is best for a cowl?</h2>'
_i = kcw.index(_h)
kcw = kcw[:_i] + _kc69_join + _kc69_skein + kcw[_i:]
_h = '<h2>How long does it take to knit a cowl?</h2>'
_i = kcw.index(_h)
kcw = kcw[:_i] + _kc69_twist + _kc69_fix + kcw[_i:]
_q = kcw.index('</div>', kcw.index('<div class="quick">')) + 6
kcw = kcw[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 29 December 2026. Also on this page: '
                  '<a href="#join">joining without a twist</a>, <a href="#one-skein">a one-skein cowl planner</a>, '
                  '<a href="#twisted">an easy twisted infinity cowl</a> and <a href="#problems">cowl problems and fixes</a>.</p>') + kcw[_q:]
_o = kcw[kcw.index('<p class="note">Steps, writer and drawings are our own'):]
_o = _o[:_o.index('</p>') + 4]
kcw = kcw.replace(_o, '<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> typical cowl sizes and the circular-needle construction were checked against '
                  'Dummies, Sheep &amp; Stitch, KnitPro and Handy Little Me; joining and gap-closing methods against Purl Soho, Dummies, Berroco and Cocoknits; the half-twist '
                  'method against Make: magazine\'s mobius cowl. Gauges follow the Craft Yarn Council yarn weight ranges. Stitch counts are exact for your gauge; yarn, '
                  'one-skein heights and hours are our estimates. Drawings, tables, the pattern writer and the planner are our own. Last checked 29 December 2026.</div>')
assert all(x in kcw for x in ('id="join"', 'id="one-skein"', 'id="kys-out"', 'id="twisted"', 'id="problems"', "Updated 29 December 2026", "Last checked 29 December 2026"))
assert 'Steps, writer and drawings are our own' not in kcw
kcw_faq += [
    ("How do you join a cowl in the round without twisting it?", "Before knitting the first stitch, lay the needle flat and follow the cast-on edge all the way round; it must stay on the inside of the ring. Spin any stitches that wrap over the needle, place a marker, then knit the first stitch snugly."),
    ("Can you fix a twisted cowl after knitting a few rounds?", "No, a twist in knitted rounds can't be undone. Rip back and rejoin, or, if the cowl is in rib, seed or garter, keep it as a twisted cowl."),
    ("How many yards do I need for a one-skein cowl?", "About 150 yards of chunky yarn makes a classic 26 in cowl around 8 to 10 in tall in rib, by our estimates. Worsted gives a shorter cowl from the same yardage, so knit it snugger or use two balls."),
    ("How do you make a twisted infinity cowl?", "Knit a long strip in garter, seed or rib, give one end a single half turn, and sew the short ends together. The half twist makes a soft fold at the front."),
]
