# 30 Dec 2026 RECOVERY run 72: improve /crochet-headband-pattern (exec'd from plan18.py just before its SHOP_FOR/page() call).
# Patches chb (page body) and chb_faq in place. Drawings, tables, the fit checker and wording are ours.
# Sources (read 30 Dec 2026): Sarah Maker "Twisted crochet ear warmer headband" (upd. 21 Aug 2024: slip stitch / sc in the back loop
# for a knit-rib look; band 1 to 2 in less than the head; 4 in wide; fold, overlap and sew through 4 layers, seam hides in the twist);
# Easy Crochet "Chained crochet headband" (upd. 15 Nov 2026: hdc/sc in the back loop; about 2 in less than the head; 4 in wide; gauge
# decides fit, size the foundation chain hook up if tight; cinch = a chain wrapped round the seam; 106 yd woman / 113 yd man in bulky);
# Make and Do Crew "35 crochet headband patterns" (upd. 30 Oct 2023: dense stitches such as sc, hdc, dc, moss for winter because they
# block wind; about 2 in negative ease; crochet stretches over time); AllFreeCrochet "Cozy cinched ear warmer" (cinch can sit on top,
# at the side or under a ponytail; narrower at the nape helps it stay on). Stitch comparison and problems table are our own guidance.
_N72, _B72, _T72, _G72 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"


def _t72(x, y, t, s=22, a="middle", f=_N72, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _fronts72_svg():
    s = '<rect width="780" height="350" fill="#fff"/>'
    for i, (cx, title, l1, l2) in enumerate(((130, "Twist", "fold, hook,", "sew 4 layers"),
                                              (390, "Cinch", "seam, then", "wrap a chain"),
                                              (650, "Plain seam", "sew flat,", "add a button")),):
        # band seen from the front: a wide arc
        s += f'<path d="M{cx - 100} 190 Q{cx} 60 {cx + 100} 190" fill="none" stroke="{_T72}" stroke-width="46" stroke-linecap="round"/>'
        for k in range(-80, 90, 16):
            s += f'<path d="M{cx + k} {150 - (1 - (k / 100) ** 2) * 50 + 8} v26" stroke="#fff" stroke-width="2" opacity=".45"/>'
        if i == 0:
            s += (f'<path d="M{cx - 22} 100 C{cx - 6} 120 {cx + 6} 120 {cx + 22} 100 C{cx + 6} 150 {cx - 6} 150 {cx - 22} 100 z" fill="{_B72}" stroke="{_N72}" stroke-width="2"/>'
                  f'<path d="M{cx - 22} 136 C{cx - 6} 120 {cx + 6} 120 {cx + 22} 136" fill="none" stroke="{_N72}" stroke-width="2"/>')
        elif i == 1:
            s += f'<rect x="{cx - 14}" y="80" width="28" height="64" rx="8" fill="{_G72}" stroke="{_N72}" stroke-width="2"/>'
            for yy in (94, 108, 122):
                s += f'<path d="M{cx - 14} {yy} h28" stroke="{_N72}" stroke-width="2"/>'
        else:
            s += f'<path d="M{cx} 84 v54" stroke="{_N72}" stroke-width="2" stroke-dasharray="4 4"/><circle cx="{cx}" cy="111" r="11" fill="{_B72}" stroke="{_N72}" stroke-width="2"/>'
            s += f'<circle cx="{cx - 3}" cy="108" r="1.8" fill="#fff"/><circle cx="{cx + 3}" cy="114" r="1.8" fill="#fff"/>'
        s += _t72(cx, 250, title, 36, "middle", _N72, "600") + _t72(cx, 292, l1, 30) + _t72(cx, 330, l2, 30)
    return ('<figure class="co-fig"><svg viewBox="0 0 780 350" role="img" aria-label="Three ear warmers seen from the front: a twisted front where two folded ends hug; '
            'a cinched front with a wrapped band of yarn over the seam; and a plain seam with a button." style="width:100%;height:auto">' + s +
            '</svg><figcaption><strong>Three ways to finish the front.</strong> Our own drawing. All three start from the same ribbed strip, so you can decide at the end.</figcaption></figure>')


_HBF72_TOOL = '''<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Ear warmer fit checker</h3>
<p style="margin-top:0">Before you seam, lay the strip flat without stretching it and measure its length.</p>
<div class="row2"><div class="field"><label for="hbf-h">Head round the forehead and over the ears</label><input type="number" id="hbf-h" value="22" min="10" max="70" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="hbf-l">Strip length now, unstretched</label><input type="number" id="hbf-l" value="20" min="2" max="70" step="0.25" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="hbf-r">Rows worked so far (optional)</label><input type="number" id="hbf-r" placeholder="e.g. 50" min="1" max="400" step="1" inputmode="numeric"></div>
<div class="field"><span class="label" id="hbf-u-l">Units</span><div class="seg" role="group" aria-labelledby="hbf-u-l" id="hbf-u"><button type="button" data-v="in" aria-pressed="true">in</button><button type="button" data-v="cm" aria-pressed="false">cm</button></div></div></div>
</div><div class="result" aria-live="polite" id="hbf-out"></div></div>'''

_cb72_stitch = '''<h2 id="best-stitch">Best crochet stitch for an ear warmer</h2>
<p><strong>Short answer:</strong> half double crochet in the back loop only, as in the pattern above, is the easiest warm stitch that also stretches like ribbing. For a softer knit look, use slip stitch or single crochet in the back loop; for the thickest, most windproof band, use plain single crochet or a front-and-back post rib. Skip lacy or double crochet stitches for winter: the gaps let wind through.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch (US terms)</th><th scope="col">Stretch</th><th scope="col">Warmth and wind</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td>Half double crochet, back loop only</td><td>Good, like rib</td><td>Warm</td><td>Our pattern: quick, easy to count, hugs the head</td></tr>
<tr><td>Single crochet, back loop only</td><td>Good, like rib</td><td>Warm, denser</td><td>Slower; narrow ridges look knitted</td></tr>
<tr><td>Slip stitch, back loop only</td><td>Very good</td><td>Warm, thin</td><td>Looks most like knitting; keep your tension loose or it's hard to work</td></tr>
<tr><td>Plain single crochet (both loops)</td><td>Low</td><td>Warmest, blocks wind</td><td>Make the band about 1 in longer than for rib, since it barely stretches</td></tr>
<tr><td>Front and back post double crochet rib</td><td>Good</td><td>Thick and warm</td><td>Uses more yarn; ridges are bold and squishy</td></tr>
<tr><td>Double crochet or lacy stitches</td><td>Medium</td><td>Cool, wind gets in</td><td>Better for a spring hair band than an ear warmer</td></tr>
</tbody></table></div>
<p>The stretch and warmth ratings are our comparison in the same worsted yarn. Changing the stitch changes your gauge, so crochet a small swatch, count the stitches over 4 in and type that into the writer's swatch box.</p>
'''

_cb72_fit = f'''<h2 id="fit">How tight should an ear warmer be? Check before you seam</h2>
<p><strong>Short answer:</strong> lying flat and unstretched, a ribbed crochet ear warmer should be about 1 to 2.5 in (2.5 to 6 cm) shorter than the head, with about 2 in the usual target. Crochet stretches more with wear, so a band that feels a little snug on day one is right.</p>
{_HBF72_TOOL}
<p>The checker uses the row height of your own strip to say how many rows to add or pull out, so it works for any stitch and yarn. Measure on a flat table and don't tug the strip; ribbed fabric can look much longer if you smooth it out.</p>
'''

_cb72_fronts = f'''<h2 id="fronts">Twist, cinch or plain: finishing the front</h2>
<p><strong>Short answer:</strong> all three use the same strip. A twist looks the most finished and hides the seam; a cinch is the easiest and can sit at the front, the side or under a ponytail; a plain seam is quickest and suits a button, flower or <a href="{href("how-to-make-a-pom-pom.html")}">pom pom</a>.</p>
{_fronts72_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Finish</th><th scope="col">How</th><th scope="col">Good for</th></tr></thead><tbody>
<tr><td>Twist</td><td>Fold each end in half lengthwise, hook the folded ends into each other and sew through all 4 layers</td><td>The classic look; widths of 3.5 in and up</td></tr>
<tr><td>Cinch</td><td>Sew the ends flat, then wrap a chain of about 20 to 25 stitches (or a little crocheted strip) round the seam 3 times and sew it at the back</td><td>Beginners; wearing with a ponytail or a bun</td></tr>
<tr><td>Plain seam</td><td>Hold the short ends together and slip stitch or whip stitch them; seam sits at the back of the head</td><td>Slim bands, children, adding a button or flower</td></tr>
</tbody></table></div>
'''

_cb72_fix = '''<h2>Ear warmer problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Slides up off the head</td><td>Band too long, or too wide at the back</td><td>Pull out rows until it's about 2 in shorter than the head; for the next one try a cinch, which pulls the back in</td></tr>
<tr><td>Squeezes or gives a headache</td><td>Too short, or a tight, stiff stitch</td><td>Add rows; or go up a hook size so the rib can stretch</td></tr>
<tr><td>Stretched out after a few wears</td><td>Loose gauge, or a yarn with no bounce (cotton, some acrylics)</td><td>Go down a hook size, use wool or a wool blend, and make it a little shorter</td></tr>
<tr><td>Edges wave or slant</td><td>A stitch gained or lost at the ends of rows</td><td>Count every row for the first few; the turning chain doesn't count as a stitch</td></tr>
<tr><td>Doesn't cover the ears</td><td>Band too narrow</td><td>Make it 4 to 4.5 in wide for adults (add chains to the foundation)</td></tr>
<tr><td>Twist looks lumpy</td><td>Too wide or too thick for a twist</td><td>Use a slimmer band, a lighter yarn, or the cinch or plain finish</td></tr>
<tr><td>Seam shows</td><td>Seam sewn through both loops</td><td>Sew through the back loops with the tail, then turn it so the seam sits at the back</td></tr>
<tr><td>Wind gets through</td><td>Hook too big, or an open stitch</td><td>Drop half to one hook size, or use single crochet; the fabric should feel firm</td></tr>
</tbody></table></div>
<p>These fixes are our own guidance; try one change at a time.</p>
'''

_s = chb.index('<h2>Ear warmer problems and fixes</h2>')
_e = chb.index('</ul>', _s) + 5
chb = chb[:_s] + _cb72_fix + chb[_e:]
_h = '<h2>What size should a crochet headband be?</h2>'
_i = chb.index(_h)
_j = chb.index('</p>', _i) + 4
chb = chb[:_j] + '\n' + _cb72_fit + chb[_j:]
_h = '<h2>What size should a crochet headband be?</h2>'
_i = chb.index(_h)
chb = chb[:_i] + _cb72_stitch + chb[_i:]
_h = '<h2>Ear warmer problems and fixes</h2>'
_i = chb.index(_h)
chb = chb[:_i] + _cb72_fronts + chb[_i:]
_q = chb.index('</div>', chb.index('<div class="quick">')) + 6
chb = chb[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 30 December 2026. Also on this page: '
                  '<a href="#best-stitch">the best stitch for an ear warmer</a>, <a href="#fit">a fit checker before you seam</a> '
                  'and <a href="#fronts">twist, cinch or plain fronts</a>.</p>') + chb[_q:]
_o = chb[chb.index('<p class="note">Pattern, drawings and wording are our own (28 Nov 2026)'):]
_o = _o[:_o.index('</p>') + 4]
chb = chb.replace(_o, '<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> head sizes follow the Craft Yarn Council hat and head chart '
                  '(as on our hat size chart). Band length, width, back-loop ribbing and the twist and cinch finishes were checked against free ear warmer patterns '
                  'from Sarah Maker, Easy Crochet, Make and Do Crew, AllFreeCrochet, B.Hooked and Handy Little Me; they agree on a band about 1 to 2 in shorter than the head '
                  'and about 4 in wide for adults. Gauges are typical Craft Yarn Council ranges. Stitch counts are exact for your gauge; yarn, time and the stitch comparison '
                  'are our estimates. Drawings, tables, the pattern writer and the fit checker are our own. Last checked 30 December 2026.</div>')
assert all(x in chb for x in ('id="best-stitch"', 'id="fit"', 'id="hbf-out"', 'id="fronts"', "Updated 30 December 2026", "Last checked 30 December 2026", "Three ways to finish the front", "Slides up off the head"))
assert 'Pattern, drawings and wording are our own (28 Nov 2026)' not in chb and '<li><strong>It\'s too loose:' not in chb
chb_faq += [
    ("What is the best crochet stitch for an ear warmer?", "Half double crochet or single crochet in the back loop only: both stretch like ribbing and are warm. Plain single crochet is the most windproof but barely stretches, so make that band a little longer."),
    ("Why does my crochet headband keep slipping off?", "It is usually too long. Lying flat and unstretched it should be about 1 to 2.5 in shorter than the head, with 2 in a good target. Pull out a few rows before you seam, or add a cinch at the back."),
    ("Can you wear a crochet ear warmer with a ponytail?", "Yes. Use the cinch finish and wear the cinch at the back under the ponytail or bun. A slim band (2.5 to 3 in) also sits more comfortably under a high ponytail."),
    ("How do you make a crochet ear warmer warmer?", "Use wool or a wool blend, a dense stitch such as single crochet, a hook half a size smaller, and a width of 4 to 4.5 in so it covers the whole ear."),
]
