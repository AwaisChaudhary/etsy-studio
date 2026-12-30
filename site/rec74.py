# 30 Dec 2026 RECOVERY run 74: improve /how-to-crochet-a-cowl (exec'd from plan25.py just before its SHOP_FOR/page() call).
# Patches ccw (page body) and ccw_faq in place. Drawing, tables, the one-skein tool and wording are ours.
# Sources (read 30 Dec 2026): Blue Star Crochet "How to crochet straight seam when working in rounds" (mod. 13 Jun 2022: the slant
# builds round by round because each stitch's top leans to one side; fix by alternating a round that starts in the stitch at the base of
# the chain with a round that skips it and ends in it; hide the seam at the back or side); Nicki's Homemade Crafts "Half double crochet
# in the round to get perfect straight seams" (30 Mar 2025: hdc is a "half stitch" whose tops don't stack, so the shift adds up; skip the
# first stitch and add it back at the end); TL Yarn Crafts "How to crochet in the round" (mod. 2 Dec 2021: chain and turn after each
# joined round to stop a curving seam); KnitPro "How to make the camel stitch" (11 Feb 2024: hdc worked into the third loop below the top
# loops; knit-like ribbed look; stretchy and dense; good for round projects such as hats and scarves; can be tight, keep tension even).
# Stitch comparison and problems table are our own guidance.
_N74, _B74, _T74, _G74 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"


def _t74(x, y, t, s=22, a="middle", f=_N74, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _tube74(cx, slant, col):
    # a cowl seen flat: rows of stitch bars, with the join stitch of each round marked in gold
    s = ''
    for r in range(7):
        y = 40 + r * 26
        for i in range(10):
            s += f'<rect x="{cx - 125 + i * 25}" y="{y}" width="17" height="19" rx="4" fill="{col}" opacity=".85"/>'
        jx = cx - 10 + (r * 14 if slant else 0)
        s += f'<circle cx="{jx}" cy="{y + 9}" r="9" fill="{_G74}" stroke="{_N74}" stroke-width="2"/>'
    x1 = cx - 10
    x2 = cx - 10 + (6 * 14 if slant else 0)
    s += f'<path d="M{x1} 49 L{x2} 205" stroke="{_N74}" stroke-width="3" stroke-dasharray="7 5"/>'
    return s


def _seam74_svg():
    s = '<rect width="780" height="320" fill="#fff"/>'
    s += _tube74(200, True, _B74) + _tube74(580, False, _T74)
    s += _t74(200, 258, "Same start each round", 34, "middle", _N74, "600") + _t74(200, 300, "join drifts sideways", 32)
    s += _t74(580, 258, "Turn or alternate", 34, "middle", _N74, "600") + _t74(580, 300, "join stays straight", 32)
    return ('<figure class="co-fig"><svg viewBox="0 0 780 320" role="img" aria-label="Two cowls seen flat. On the left the gold join stitch of each round '
            'moves a little to one side, so the dashed seam line runs on a slant. On the right the join stitches sit in a straight vertical line." '
            'style="width:100%;height:auto">' + s +
            '</svg><figcaption><strong>Gold = the join of each round.</strong> Our own drawing. Each stitch leans a little, so if every round starts the same way the join '
            'creeps over; turning, or alternating where the first stitch goes, cancels the lean.</figcaption></figure>')


_ccw74_stitch = '''<h2 id="best-stitch">Best crochet stitch for a cowl</h2>
<p><strong>Short answer:</strong> half double crochet in joined rounds is the best first choice: quick, warm and simple. For stretch and a knitted look, use the camel stitch (half double crochet worked into the third loop) in rounds, or half double crochet in the back loop only worked sideways as a rib. Double crochet is fastest but lets the wind through, so save it for a lighter, drapier cowl.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch</th><th scope="col">Look</th><th scope="col">Stretch</th><th scope="col">Warmth</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td>Half double crochet rounds</td><td>Plain, even</td><td>Low</td><td>Warm</td><td>Easiest; the writer's default</td></tr>
<tr><td>Camel stitch (hdc in the third loop)</td><td>Knit-look ridges</td><td>Good</td><td>Warm, dense</td><td>Can work up tight: use a hook a size bigger</td></tr>
<tr><td>Hdc back loop only, sideways</td><td>Vertical rib</td><td>Very good</td><td>Warm</td><td>Hugs the neck; one seam at the end</td></tr>
<tr><td>Moss / linen stitch</td><td>Woven, flat</td><td>Low</td><td>Medium</td><td>Lovely in stripes; needs an even number of chains</td></tr>
<tr><td>Single crochet</td><td>Tight, firm</td><td>Very low</td><td>Warmest, windproof</td><td>Stiff unless the hook is big; slow</td></tr>
<tr><td>Double crochet</td><td>Open, tall</td><td>Low</td><td>Light</td><td>Quickest; drapes, but gaps between stitches</td></tr>
</tbody></table></div>
<p>The stretch and warmth ratings are our comparison in the same chunky yarn. Every stitch changes the gauge, so crochet a small swatch and type its stitches per 4 in into the writer above.</p>
'''

_ccw74_seam = f'''<h2 id="seam">Why the join slants, and how to keep it straight</h2>
<p><strong>Short answer:</strong> the top of each crochet stitch leans slightly to one side, so if every round starts in the same place the join creeps sideways and the seam spirals. Turn your work after every round, or alternate where the first stitch goes, and the join stays in a straight line you can hide at the back.</p>
{_seam74_svg()}
<ol><li><strong>Turn every round.</strong> After the slip stitch join, chain up and turn, so you crochet back the other way. The lean of one round undoes the lean of the last. The writer's pattern does this by default.</li>
<li><strong>Or alternate the first stitch.</strong> If you don't want to turn (the two sides of the fabric look different), work the first stitch into the stitch at the base of the chain on one round, then skip that stitch on the next round and put the last stitch of the round into it instead.</li>
<li><strong>Mark it.</strong> A stitch marker in the first stitch of every round shows where to join and keeps the count right.</li>
<li><strong>Hide it.</strong> Wear the seam at the back of the neck. In stripes, change colour at the join so the jog sits there too.</li></ol>
'''

_ccw74_skein = '''<h2 id="one-skein">How big a cowl will one skein make?</h2>
<p><strong>Short answer:</strong> a 200 yd skein of chunky yarn makes a classic 26 in cowl about 8 to 9 in tall in half double crochet, by our estimates. A ball of super bulky with less yardage makes a similar cowl, because thicker yarn covers more ground per yard. Type the length from your label to check.</p>
<div class="tool"><div class="sheet">
<h3 style="margin-top:0">One-skein crochet cowl planner</h3>
<div class="row2"><div class="field"><label for="cos-yd">Yarn you have (yd)</label><input type="number" id="cos-yd" value="200" min="20" max="2000" step="1" inputmode="numeric"></div>
<div class="field"><label for="cos-y">Yarn weight</label><select id="cos-y"><option value="4">Worsted / aran (4)</option><option value="5" selected>Chunky / bulky (5)</option><option value="6">Super bulky (6)</option><option value="7">Jumbo (7)</option></select></div></div>
<div class="row2"><div class="field"><label for="cos-c">Circumference</label><select id="cos-c"><option value="18">Child, 18 in</option><option value="22">Snug, 22 in</option><option value="26" selected>Classic, 26 in</option><option value="56">Long loop, 56 in</option></select></div>
<div class="field"><label for="cos-s">Stitch</label><select id="cos-s"><option value="hdc" selected>Half double crochet rounds</option><option value="moss">Moss / linen stitch rounds</option><option value="dc">Double crochet rounds</option><option value="rib">Ribbed: hdc back loop, sideways</option></select></div></div>
</div><div class="result" aria-live="polite" id="cos-out"></div></div>
<p>The planner uses the same yarn model as the pattern writer and keeps about a tenth of the yarn back for the join, edging and ends. For yardage by weight, see the <a href="{href("yarn-calculator.html")}">yarn calculator</a>.</p>
'''.replace('{href("yarn-calculator.html")}', href("yarn-calculator.html"))

_ccw74_fix = '''<h2 id="problems">Crochet cowl problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Twisted ring after round 1</td><td>The chain rolled over before the join</td><td>Pull out and rejoin with every chain bump facing the same way; or crochet row 1 flat and sew the small gap</td></tr>
<tr><td>Seam spirals round the cowl</td><td>Every round starts the same way</td><td>Turn each round, or alternate the first stitch (see above)</td></tr>
<tr><td>Bottom edge pulls in</td><td>Starting chain too tight</td><td>Chain with a hook one or two sizes bigger, or use a foundation stitch instead of a chain</td></tr>
<tr><td>Cowl grows or shrinks</td><td>Extra or missed stitch at the join</td><td>Marker in the first stitch; count the first three rounds</td></tr>
<tr><td>Stiff, like cardboard</td><td>Hook too small for a cowl</td><td>Go up one or two hook sizes; cowls should drape</td></tr>
<tr><td>Won't go over the head</td><td>Crochet stretches little</td><td>Make it at least 22 in round, or switch to the ribbed or camel stitch version</td></tr>
<tr><td>Ribbed seam is bulky</td><td>Sewn with thick yarn through both loops</td><td>Slip stitch the seam on the inside, or sew it with a thinner matching yarn</td></tr>
<tr><td>Ran out near the top</td><td>Yardage under-estimated</td><td>Finish with a round of single crochet in a contrast colour; check first with the one-skein planner</td></tr>
</tbody></table></div>
'''

# best stitch before "Rounds or ribbed rows"; seam + problems after the wider/narrower section; planner before "How long"
_h = '<h2>Rounds or ribbed rows: which should I make?</h2>'
_i = ccw.index(_h)
ccw = ccw[:_i] + _ccw74_stitch + ccw[_i:]
_h = '<h2>How long does it take to crochet a cowl?</h2>'
_i = ccw.index(_h)
ccw = ccw[:_i] + _ccw74_seam + _ccw74_fix + _ccw74_skein + ccw[_i:]
_q = ccw.index('</div>', ccw.index('<div class="quick">')) + 6
ccw = ccw[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 30 December 2026. Also on this page: '
                  '<a href="#best-stitch">the best stitch for a cowl</a>, <a href="#seam">keeping the join straight</a>, '
                  '<a href="#problems">cowl problems and fixes</a> and <a href="#one-skein">a one-skein cowl planner</a>.</p>') + ccw[_q:]
_o = ccw[ccw.index('<p class="note">Steps, writer and drawings are our own'):]
_o = _o[:_o.index('</p>') + 4]
ccw = ccw.replace(_o, '<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> typical sizes and construction were checked against '
                  'The Crochet Crowd, Sigoni Macaroni and EasyCrochet beginner cowl patterns; the straight-seam methods against Blue Star Crochet, '
                  'Nicki\'s Homemade Crafts and TL Yarn Crafts; the camel stitch against KnitPro. Gauges follow the Craft Yarn Council crochet ranges. '
                  'Stitch counts are exact for your gauge; rounds, yarn, one-skein heights and hours are our estimates. Drawings, tables, the pattern writer '
                  'and the planner are our own. Last checked 30 December 2026.</div>')
assert all(x in ccw for x in ('id="best-stitch"', 'id="seam"', 'id="problems"', 'id="one-skein"', 'id="cos-out"', "Updated 30 December 2026", "Last checked 30 December 2026"))
assert 'Steps, writer and drawings are our own' not in ccw
ccw_faq += [
    ("Why does my crochet cowl seam slant?", "The top of each stitch leans a little to one side, so when every round starts in the same place the join drifts. Chain up and turn after each round, or alternate between working into and skipping the stitch at the base of the chain, and the seam stays straight."),
    ("What crochet stitch looks like knitting for a cowl?", "The camel stitch: half double crochet worked into the third loop, the bar just below the top two loops. In rounds it makes knit-look ridges and a stretchy, dense fabric. Use a hook a size bigger, since it can be tight."),
    ("Can I make a crochet cowl with one skein?", "Usually, yes. About 200 yards of chunky yarn makes a classic 26 in cowl around 8 to 9 in tall in half double crochet, by our estimates. The one-skein planner on this page checks your yarn."),
    ("How do I stop my crochet cowl chain from twisting?", "Lay the chain flat with all the bumps on the same side before you slip stitch to join. If that's hard, crochet the first row flat, join at the end of it, and sew the small gap when you weave in the tail."),
]
