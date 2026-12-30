# 30 Dec 2026 RECOVERY run 73: improve /how-to-knit-a-headband (exec'd from plan26.py just before its SHOP_FOR/page() call).
# Patches khb (page body) and khb_faq in place. Drawing, tables, the leftover-yarn tool and wording are ours.
# Sources (read 30 Dec 2026): Sheep & Stitch "How to knit a twisted headband" (upd. 3 Apr 2025: double stockinette is extra warm and,
# unlike regular stockinette, doesn't curl; fisherman's rib is super stretchy; wrap test before casting off; backstitch seam, any seam OK;
# the twist = the ends hooked into each other, four edges flush, then seamed); Marly Bird "Triple twist knit ear warmer" (mod. 2 Dec 2026:
# about 3/4 to 1 1/2 in smaller than the head; safety-pin and try on before joining; 3-needle bind-off with a provisional cast-on for a
# nearly seamless join, mattress or whipstitch as alternatives; don't stretch hard when blocking, superwash can grow); Dummies "How to knit
# an ear warmer" (upd. 26 Mar 2016: k3 p1 rib in the round, worsted, 45 yd, bind off loosely in pattern; wool or alpaca warmer than cotton);
# Love Life Yarn "25 knit ear warmer patterns" (mod. 27 Apr 2024: stretchy rib so it fits; mattress stitch, whip stitch or crochet join).
# Stitch comparison and problems table are our own guidance.
_N73, _B73, _T73, _G73 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"


def _t73(x, y, t, s=22, a="middle", f=_N73, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _edges73_svg():
    s = '<rect width="780" height="330" fill="#fff"/>'
    # 1. stockinette: the cut edge seen end-on curls into a roll
    cx = 130
    s += (f'<path d="M{cx - 100} 130 C{cx - 100} 80 {cx - 40} 80 {cx - 40} 110 C{cx - 40} 128 {cx - 70} 128 {cx - 70} 112 '
          f'M{cx - 100} 130 L{cx + 100} 130 '
          f'M{cx + 100} 130 C{cx + 100} 80 {cx + 40} 80 {cx + 40} 110 C{cx + 40} 128 {cx + 70} 128 {cx + 70} 112" fill="none" stroke="{_B73}" stroke-width="12" stroke-linecap="round"/>')
    s += _t73(cx, 200, "Stockinette", 34, "middle", _N73, "600") + _t73(cx, 244, "edges roll in;", 30) + _t73(cx, 284, "not for a strip", 30)
    # 2. garter: flat, ridged
    cx = 390
    s += f'<path d="M{cx - 110} 120 H{cx + 110}" stroke="{_T73}" stroke-width="22" stroke-linecap="round"/>'
    for k in range(-96, 100, 16):
        s += f'<circle cx="{cx + k}" cy="{108 if (k // 16) % 2 else 132}" r="6" fill="{_T73}"/>'
    s += _t73(cx, 200, "Garter or seed", 34, "middle", _N73, "600") + _t73(cx, 244, "lies flat, same", 30) + _t73(cx, 284, "on both sides", 30)
    # 3. rib: pleats like an accordion, stretches open
    cx = 650
    pts = " ".join(f"{cx - 100 + i * 20},{100 if i % 2 else 140}" for i in range(11))
    s += f'<polyline points="{pts}" fill="none" stroke="{_G73}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>'
    s += f'<path d="M{cx - 110} 160 h220" stroke="{_N73}" stroke-width="2.5" marker-end="url(#ar73)" marker-start="url(#ar73)"/>'
    s += _t73(cx, 200, "Rib", 34, "middle", _N73, "600") + _t73(cx, 244, "pulls in, then", 30) + _t73(cx, 284, "stretches open", 30)
    defs = f'<defs><marker id="ar73" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{_N73}"/></marker></defs>'
    return ('<figure class="co-fig"><svg viewBox="0 0 780 330" role="img" aria-label="Three knitted fabrics seen end on: stockinette with both edges rolled into curls, '
            'garter stitch lying flat with ridges, and ribbing folded like an accordion with an arrow showing it stretches open." style="width:100%;height:auto">' + defs + s +
            '</svg><figcaption><strong>Seen from the end of the strip.</strong> Our own drawing. Stockinette rolls because the knit side and purl side pull differently; '
            'garter, seed and rib balance knits and purls, so they stay flat.</figcaption></figure>')


_KHL73_TOOL = '''<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Leftover yarn headband check</h3>
<p style="margin-top:0">Weigh what's left of the ball on a kitchen scale, copy the weight and length from the label, and see how wide a band it will make.</p>
<div class="row2"><div class="field"><label for="khl-gl">Yarn left (grams)</label><input type="number" id="khl-gl" value="40" min="1" max="1000" step="1" inputmode="numeric"></div>
<div class="field"><label for="khl-h">Head round the forehead and ears (in)</label><input type="number" id="khl-h" value="22" min="13" max="26" step="0.25" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="khl-bg">Label: ball weight (g)</label><input type="number" id="khl-bg" value="100" min="10" max="500" step="1" inputmode="numeric"></div>
<div class="field"><label for="khl-by">Label: ball length (yd)</label><input type="number" id="khl-by" value="200" min="10" max="2000" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="khl-y">Yarn weight</label><select id="khl-y"><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky / bulky (5)</option><option value="6">Super bulky (6)</option></select></div>
<div class="field"><label for="khl-s">Stitch</label><select id="khl-s"><option value="garter" selected>Garter strip</option><option value="seed">Seed stitch strip</option><option value="rib">2x2 rib in the round</option><option value="dbl">Double stockinette strip (two layers)</option></select></div></div>
</div><div class="result" aria-live="polite" id="khl-out"></div></div>'''

_kb73_stitch = f'''<h2 id="best-stitch">Best stitch for a knitted ear warmer (and why stockinette curls)</h2>
<p><strong>Short answer:</strong> for a flat strip, use garter stitch (easiest), seed stitch or a rib: they lie flat and look good on both sides. For the warmest band, use double stockinette, a two-layer fabric that doesn't curl. Avoid plain stockinette for a flat strip, because both edges roll in and no amount of blocking keeps them flat for long.</p>
{_edges73_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch</th><th scope="col">Lies flat?</th><th scope="col">Stretch</th><th scope="col">Warmth</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td>Garter (knit every row)</td><td>Yes</td><td>Good</td><td>Warm, squishy</td><td>Best first project; reversible</td></tr>
<tr><td>Seed stitch</td><td>Yes</td><td>Low</td><td>Warm, firm</td><td>Shows a twist well; make it a little longer, since it stretches less</td></tr>
<tr><td>1x1 or 2x2 rib</td><td>Yes</td><td>Very good</td><td>Warm</td><td>Pulls in, so it hugs a range of heads; the classic in the round</td></tr>
<tr><td>Fisherman's rib</td><td>Yes</td><td>Very good</td><td>Thick, squishy</td><td>Uses noticeably more yarn than plain rib</td></tr>
<tr><td>Double stockinette</td><td>Yes</td><td>Medium</td><td>Warmest (two layers)</td><td>Uses about twice the yarn; slower; blocks wind best</td></tr>
<tr><td>Plain stockinette</td><td>No, edges roll</td><td>Medium</td><td>Medium</td><td>Only as a tube in the round, flattened, or with garter borders</td></tr>
</tbody></table></div>
<p>The stretch and warmth ratings are our comparison in the same worsted yarn. Any stitch changes your gauge, so knit a small swatch and type its stitches per 4 in into the writer above.</p>
'''

_kb73_join = '''<h2 id="join">How to join the ends: seam or no seam</h2>
<p><strong>Short answer:</strong> a beginner can simply whip stitch or backstitch the ends together through the edge stitches; the twist hides the seam anyway. For a join you can barely see, start with a provisional cast-on, then put both ends on needles and close them with a three-needle bind-off. A ribbed band knitted in the round needs no join at all.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Join</th><th scope="col">Difficulty</th><th scope="col">How it looks</th><th scope="col">Use it for</th></tr></thead><tbody>
<tr><td>Whip stitch</td><td>Easiest</td><td>Small ridge</td><td>Twisted bands, where the twist covers it</td></tr>
<tr><td>Backstitch</td><td>Easy</td><td>Firm, slight ridge inside</td><td>Twisted bands sewn through all 4 layers</td></tr>
<tr><td>Mattress stitch</td><td>Medium</td><td>Neat, flat on the right side</td><td>Plain bands where the seam sits at the back</td></tr>
<tr><td>Provisional cast-on + three-needle bind-off</td><td>Medium</td><td>Nearly seamless</td><td>Cabled or patterned bands; no sewing</td></tr>
<tr><td>Knit in the round</td><td>Easy</td><td>No seam</td><td>Ribbed ear warmers</td></tr>
</tbody></table></div>
<p>Whichever you choose, pin the ends with a safety pin and try the band on first. If it sits snugly without sliding, join it; if not, pull out or add a few rows now. Leave a 12 in tail at the cast-on and bind-off so you can sew without joining new yarn.</p>
'''

_kb73_left = f'''<h2 id="leftover">Can I knit a headband from leftover yarn?</h2>
<p><strong>Short answer:</strong> usually yes. A slim 2.5 in adult garter band takes about 55 yards of worsted, so 30 to 35 g left from a 100 g / 200 yd ball is usually enough for it, and about 45 g makes a full 3.5 in band. Check your own ball below.</p>
{_KHL73_TOOL}
<p>The check keeps about 10% spare plus a sewing tail, because running out two rows from the end is the worst outcome. If the band comes out too narrow, add a stripe in a second leftover colour: join it at the start of a row and <a href="{href("how-to-weave-in-ends.html")}">weave in the ends</a> afterwards.</p>
'''

_kb73_fix = f'''<h2 id="problems">Knitted headband problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Edges curl in</td><td>Stockinette strip</td><td>Use garter, seed, rib or double stockinette, or add 3 garter stitches at each edge</td></tr>
<tr><td>Slides off the head</td><td>Strip too long</td><td>Pin and try on before joining; aim for a band about 1 to 2 in shorter than the head</td></tr>
<tr><td>Squeezes or leaves a red line</td><td>Too short, or a tight bind-off</td><td>Add rows; bind off loosely in pattern, or with a needle one or two sizes bigger</td></tr>
<tr><td>Ribbed band flares at the bind-off</td><td>Bind-off looser than the rib</td><td>Bind off in pattern with your normal needle, or use a stretchy bind-off only if it's too tight</td></tr>
<tr><td>Stretched out after a few wears</td><td>Loose gauge, or a yarn with little bounce (cotton, some superwash)</td><td>Go down a needle size, use wool or a wool blend, and don't stretch it hard when you block it</td></tr>
<tr><td>Ragged, loopy side edges</td><td>Uneven edge stitches</td><td>Slip the first stitch of every row purlwise with the yarn in front, then bring it to the back</td></tr>
<tr><td>Twist looks bulky</td><td>Band too wide or thick for a twist</td><td>Use a narrower band or a lighter yarn, or skip the twist and seam it flat</td></tr>
<tr><td>Cold or windy over the ears</td><td>Band too narrow or fabric too open</td><td>Make it 4 in wide for adults; use wool or alpaca and garter or double stockinette</td></tr>
</tbody></table></div>
<p>These fixes are our own guidance; change one thing at a time. Want a hat instead? See <a href="{href("how-to-knit-a-hat.html")}">how to knit a hat</a>, or crochet the <a href="{href("crochet-headband-pattern.html")}">crochet ear warmer</a> version. Give it with a matching <a href="{href("how-to-knit-a-cowl.html")}">knitted cowl</a> as a set.</p>
'''

# 1) best stitch before the size chart
_i = khb.index('<h2>Headband size chart</h2>')
khb = khb[:_i] + _kb73_stitch + khb[_i:]
# 2) replace the old loose/tight section with join + leftover + problems
_s = khb.index('<h2>Why is my knitted headband too loose or too tight?</h2>')
_e = khb.index('</p>', _s) + 4
khb = khb[:_s] + _kb73_join + _kb73_left + _kb73_fix + khb[_e:]
# 3) size chart note: back up the 10% figure with published ease
khb = khb.replace('The strip is about 10% shorter than the head so it hugs without slipping;',
                  'The strip is about 10% shorter than the head so it hugs without slipping (published patterns use about 1 to 2 in less than the head; less for firm stitches like seed or cables);')
# 4) updated line + jump links under the quick answer
_q = khb.index('</div>', khb.index('<div class="quick">')) + 6
khb = khb[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 30 December 2026. Also on this page: '
                  '<a href="#best-stitch">the best stitch (and why stockinette curls)</a>, <a href="#join">how to join the ends</a>, '
                  '<a href="#leftover">a leftover-yarn check</a> and <a href="#problems">fixes</a>.</p>') + khb[_q:]
# 5) how we checked
_o = khb[khb.index('<p class="note">Steps, writer and drawings are our own.'):]
_o = _o[:_o.index('</p>') + 4]
khb = khb.replace(_o, '<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> head sizes follow the Craft Yarn Council hat and head chart '
                  '(as on our hat size chart) and gauges are typical Craft Yarn Council knitting ranges. Band length, stitches, joins and the twist were checked against '
                  'free patterns and guides from Sheep &amp; Stitch, Marly Bird, Dummies and Love Life Yarn: they agree that ribbed and garter fabrics suit a strip, '
                  'that plain stockinette curls, that the band should be a little smaller than the head, and that you should try it on before joining. '
                  'Stitch counts are exact for your gauge; rows, yarn, time and the stitch comparison are our estimates. Drawings, tables, the pattern writer '
                  'and the leftover-yarn check are our own. Last checked 30 December 2026.</div>')
assert all(x in khb for x in ('id="best-stitch"', 'id="join"', 'id="leftover"', 'id="khl-out"', 'id="problems"', "Updated 30 December 2026",
                              "Last checked 30 December 2026", "Seen from the end of the strip", "Edges curl in", "1 to 2 in less than the head"))
assert 'Why is my knitted headband too loose or too tight?' not in khb and 'Steps, writer and drawings are our own.' not in khb
khb_faq = [q for q in khb_faq if not q[0].startswith("What is the best stitch")]
khb_faq += [
    ("What is the best stitch for a knitted ear warmer?", "Garter stitch is the easiest and lies flat; seed stitch shows a twist well; 1x1 or 2x2 rib stretches the most and is the classic in the round; double stockinette is the warmest because it is two layers."),
    ("Why does my knitted headband curl?", "It is probably in stockinette stitch, which always rolls at the edges. Knit the strip in garter, seed, rib or double stockinette, or add three garter stitches at each edge. Blocking only flattens stockinette for a while."),
    ("How do you join a knitted headband without a seam?", "Start with a provisional cast-on, knit the strip, then put the cast-on stitches back on a needle and join both ends with a three-needle bind-off. Or knit a ribbed band in the round, which has no join at all."),
    ("Can I knit a headband with one ball of leftover yarn?", "Often. A slim 2.5 in adult garter band takes about 55 yards of worsted and a full 3.5 in band about 75 to 80 yards, by our estimates, so 30 to 45 g left from a 100 g / 200 yd ball is usually enough. Weigh it and use the leftover-yarn check."),
    ("How do you make a knitted headband warmer?", "Use wool or alpaca rather than cotton, a dense stitch such as garter or double stockinette, a slightly smaller needle, and a width of about 4 in so it covers the whole ear."),
]
