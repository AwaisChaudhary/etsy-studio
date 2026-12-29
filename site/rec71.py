# 30 Dec 2026 RECOVERY run 71: improve /crochet-mittens-pattern (exec'd from plan39.py just before its SHOP_FOR/page() call).
# Patches ccm (page body) and ccm_faq in place. Drawings, tables, the second-mitten yarn check and wording are ours.
# Sources (read 30 Dec 2026): Bella Coco "Thermal stitch" (upd. 8 Sep 2026: one of the warmest crochet stitches, thick sturdy fabric,
# worked in the back loop plus the unworked loop of the row below); I Like Crochet "Thermal single crochet stitch" (21 Feb 2025:
# creates a double layer of fabric, thick and cushioned, very dense; readers: a yarn-eater, slow, a hook a couple of sizes larger
# gives a cushier fabric; incs/decs work like sc); AllFreeCrochet "Thermal single crochet stitch" (good weight for padded projects
# such as mittens, hats, scarves); Make and Do Crew "Morning free crochet mitten pattern" (upd. 5 Jul 2026: waistcoat stitch in the
# round for a knit look, crochet loosely, sized hook up three times; wool warm and water resistant but can shrink, hand wash cold, lay
# flat; thumb = skip stitches and chain loosely, thumb worked in the round). Thumb-corner method and fixes table are standard technique
# and our own guidance, labelled as such.
_N71, _B71, _T71, _G71 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"


def _t71(x, y, t, s=22, a="middle", f=_N71, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _thumb71_svg():
    s = '<rect width="780" height="420" fill="#fff"/>'
    s += '<rect x="30" y="30" width="380" height="330" rx="18" fill="#d9eeec"/>'
    # stitch rows (little v shapes)
    for r, y in enumerate(range(55, 350, 28)):
        for x in range(50, 400, 26):
            if 130 <= x <= 300 and 160 <= y <= 215:
                continue
            s += f'<path d="M{x} {y} l8 12 l8 -12" fill="none" stroke="{_T71}" stroke-width="3" stroke-linecap="round"/>'
    # hole
    s += '<rect x="128" y="160" width="190" height="60" rx="8" fill="#fff" stroke="#9fd3cf" stroke-width="2"/>'
    # chains along the top of the hole
    for x in range(140, 310, 30):
        s += f'<ellipse cx="{x + 8}" cy="160" rx="13" ry="7" fill="none" stroke="{_G71}" stroke-width="4"/>'
    # skipped stitches along the bottom
    for x in range(140, 310, 30):
        s += f'<path d="M{x} 214 l8 12 l8 -12" fill="none" stroke="{_N71}" stroke-width="4" stroke-linecap="round"/>'
    # corner stitches
    s += f'<circle cx="124" cy="190" r="11" fill="{_B71}"/><circle cx="322" cy="190" r="11" fill="{_B71}"/>'
    # leaders + labels on the right
    s += f'<path d="M300 160 L430 92" stroke="{_N71}" stroke-width="2"/>' + _t71(440, 82, "Chains: 1 stitch", 28, "start", _N71, "600") + _t71(440, 114, "in each", 28, "start")
    s += f'<path d="M333 190 L430 190" stroke="{_N71}" stroke-width="2"/>' + _t71(440, 182, "+1 stitch at each", 28, "start", _B71, "600") + _t71(440, 214, "corner closes the gap", 28, "start", _B71)
    s += f'<path d="M300 226 L430 290" stroke="{_N71}" stroke-width="2"/>' + _t71(440, 282, "Skipped stitches:", 28, "start", _N71, "600") + _t71(440, 314, "1 stitch in each", 28, "start")
    s += _t71(250, 398, "Thumb opening, seen from the outside", 24, "middle", _N71, "600")
    return ('<figure class="co-fig"><svg viewBox="0 0 780 420" role="img" aria-label="A patch of crochet fabric with a thumb opening. The top edge of the opening is '
            'a row of chains, the bottom edge is the skipped stitches, and a dot at each side corner marks the extra stitch that closes the gap." '
            f'style="width:100%;height:auto">{s}</svg><figcaption><strong>Where the thumb stitches go.</strong> Our own drawing: one stitch in each chain and each '
            'skipped stitch, plus one extra at each corner. For a 5-chain hole that is 12 stitches round the thumb.</figcaption></figure>')


def _layers71_svg():
    s = '<rect width="680" height="300" fill="#fff"/>'
    # single crochet: one layer
    s += f'<rect x="40" y="70" width="270" height="34" rx="10" fill="{_T71}"/>'
    s += _t71(175, 50, "Single crochet", 24, "middle", _N71, "600") + _t71(175, 140, "one layer", 22) + _t71(175, 168, "dense, the usual choice", 22)
    # thermal: two layers locked
    s += f'<rect x="370" y="60" width="270" height="30" rx="10" fill="{_B71}"/><rect x="370" y="96" width="270" height="30" rx="10" fill="#d8678f"/>'
    for x in range(385, 640, 24):
        s += f'<path d="M{x} 82 v22" stroke="{_N71}" stroke-width="3"/>'
    s += _t71(505, 40, "Thermal stitch", 24, "middle", _N71, "600") + _t71(505, 160, "two layers locked together", 22) + _t71(505, 188, "warmest, uses much more yarn", 22)
    s += _t71(340, 260, "Side view of the fabric (not to scale)", 20, "middle", "#55607a")
    return ('<figure class="co-fig"><svg viewBox="0 0 680 290" role="img" aria-label="Side view of two crochet fabrics: single crochet is one layer; thermal stitch '
            'is two layers joined by the stitches between them." style="width:100%;height:auto">' + s + '</svg><figcaption><strong>Why thermal stitch is so warm.</strong> '
            'Our own drawing: each stitch also catches a loop from the row below, which builds a double fabric with air trapped inside.</figcaption></figure>')


_CMS71_TOOL = '''<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Enough yarn for the second mitten?</h3>
<p style="margin-top:0">Finished one mitten (thumb and cuff too)? Weigh it on a kitchen scale, then weigh the yarn you have left.</p>
<div class="row2"><div class="field"><label for="cms-a">First mitten weighs (g)</label><input type="number" id="cms-a" value="45" min="3" max="400" step="1" inputmode="numeric"></div>
<div class="field"><label for="cms-b">Yarn left (g)</label><input type="number" id="cms-b" value="50" min="0" max="2000" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="cms-g">Ball label: grams (optional)</label><input type="number" id="cms-g" placeholder="e.g. 100" min="10" max="1000" step="1" inputmode="numeric"></div>
<div class="field"><label for="cms-y">Ball label: yards (optional)</label><input type="number" id="cms-y" placeholder="e.g. 200" min="10" max="3000" step="1" inputmode="numeric"></div></div>
</div><div class="result" aria-live="polite" id="cms-out"></div></div>'''

_cm71_warm = f'''<h2 id="warm-stitch">Warmest crochet stitch for mittens</h2>
<p><strong>Short answer:</strong> plain single crochet in the round, with a hook a little smaller than the label says, is the best all-round choice: dense, easy and windproof. For the warmest mittens of all, use thermal single crochet, which builds a double layer, but expect to use a lot more yarn and to size your hook up. Waistcoat stitch gives a knitted look and is dense too, as long as you crochet loosely.</p>
{_layers71_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch</th><th scope="col">Warmth and wind</th><th scope="col">Stretch</th><th scope="col">Yarn use</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td>Single crochet (both loops)</td><td>Warm, very little gets through</td><td>Low</td><td>The baseline</td><td>The writer's default; easiest to count</td></tr>
<tr><td>Single crochet in the back loop</td><td>Warm</td><td>More, with ridges</td><td>About the same</td><td>Good for cuffs and for a looser fit over the knuckles</td></tr>
<tr><td>Waistcoat (centre) stitch</td><td>Very dense</td><td>Low</td><td>A little more</td><td>Looks like knit stitches; tight, so go up a hook size or more and crochet loosely</td></tr>
<tr><td>Thermal single crochet</td><td>Warmest: a double fabric</td><td>Low, stiff</td><td>Much more (a yarn-eater)</td><td>Slow and hard on the hands; go up a couple of hook sizes; swatch first</td></tr>
<tr><td>Half double crochet</td><td>Warm, a little airier</td><td>Medium</td><td>About the same or a bit less</td><td>Quicker and softer; in the writer as an option</td></tr>
<tr><td>Double crochet</td><td>Cool: gaps let wind in</td><td>Medium</td><td>Less</td><td>Better for a lacy cuff than the hand</td></tr>
</tbody></table></div>
<p>Yarn use is our rough comparison with single crochet in the same yarn. Using a different stitch from the writer's? Crochet a small swatch in the round, count the stitches over 4 in and type that into the writer's swatch box, so the stitch counts still fit your hand. Wool is warmest and still keeps you warm when damp; hand wash non-superwash wool cool and lay flat, as it can felt and shrink.</p>
'''

_cm71_second = f'''<h2 id="second-mitten">Will I have enough yarn for the second mitten?</h2>
<p><strong>Short answer:</strong> weigh the finished first mitten and the yarn you have left. If the leftover weighs at least about 5% more than the mitten, you're fine. If it's a little short, work the second cuff (and then the first one again) in a contrast colour so the pair still matches.</p>
{_CMS71_TOOL}
<p>Weighing works for any yarn, even a part ball with no label. The 5% spare covers a slightly tighter or looser second mitten and the ends you weave in. The cuff is roughly a fifth to a quarter of a ribbed mitten, by our estimate, which is why a contrast cuff often saves a pair. Buy a second ball from the same dye lot if you can; otherwise alternate rounds from both balls on both mittens so any colour change looks planned.</p>
'''

_cm71_fix = '''<h2 id="problems">Crochet mitten problems and how to fix them</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Small holes either side of the thumb</td><td>Nothing worked into the corners of the opening</td><td>Add 1 stitch at each corner on the first thumb round, then decrease them away; or close with the yarn tail</td></tr>
<tr><td>Mitten is too wide</td><td>Gauge looser than expected, or too many increase rounds</td><td>Go down a hook size, or stop increasing one round earlier; check the circle against your hand</td></tr>
<tr><td>Too tight to get over the knuckles</td><td>Tight gauge or a tight cuff</td><td>Add one more increase round, or crochet the cuff in back-loop stitches, which stretch more</td></tr>
<tr><td>Wind gets through</td><td>Hook too big, or an open stitch</td><td>Drop half to one hook size and use single crochet; fabric should feel firm</td></tr>
<tr><td>Thumb hole too high or too low</td><td>Hand rounds counted, not measured</td><td>Try it on: the opening sits at the base of the thumb. Undo to that round and redo it</td></tr>
<tr><td>Cuff flares or slides down</td><td>Too many stitches for the wrist</td><td>Decrease 2 to 4 stitches on the round before the cuff, or use a hook one size smaller for the rib</td></tr>
<tr><td>Fingertip comes out pointy</td><td>Increases stacked in the same place each round</td><td>Stagger the increases (put the first one mid-way on every other round); the top then looks round</td></tr>
<tr><td>Second mitten a different size</td><td>Tension changed between the two</td><td>Count rounds with a row counter and measure both; make both at once if you can</td></tr>
</tbody></table></div>
<p>These fixes are our own guidance from making mittens; try one change at a time.</p>
'''

_h = '<h2>Mitten size chart</h2>'
_i = ccm.index(_h)
ccm = ccm[:_i] + _cm71_warm + ccm[_i:]
_h = 'Too tight to get your thumb in?'
_i = ccm.index(_h)
_i = ccm.rindex('<p>', 0, _i)
ccm = ccm[:_i] + _thumb71_svg() + '\n' + ccm[_i:]
_h = '<h2>Matching sets and gifts</h2>'
_i = ccm.index(_h)
ccm = ccm[:_i] + _cm71_fix + ccm[_i:]
_h = '<h2>How long do crochet mittens take?</h2>'
_i = ccm.index(_h)
ccm = ccm[:_i] + _cm71_second + ccm[_i:]
_q = ccm.index('</div>', ccm.index('<div class="quick">')) + 6
ccm = ccm[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 30 December 2026. Also on this page: '
                  '<a href="#warm-stitch">the warmest stitch for mittens</a>, <a href="#second-mitten">enough yarn for the second mitten?</a> '
                  'and <a href="#problems">mitten problems and fixes</a>.</p>') + ccm[_q:]
_o = ccm[ccm.index('<p class="note">Pattern, writer and drawings are our own'):]
_o = _o[:_o.index('</p>') + 4]
ccm = ccm.replace(_o, '<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> the top-down construction, chain-and-skip thumb and '
                  'post-stitch cuff were checked against free crochet mitten patterns from EasyCrochet, Jo to the World, Briana K Designs, A Crocheted Simplicity, '
                  'Yarnspirations and Make and Do Crew; the thermal stitch against Bella Coco, I Like Crochet and AllFreeCrochet. Gauges follow the Craft Yarn Council '
                  'yarn weight ranges. Hand sizes are typical figures; stitch counts are exact for your gauge; yarn, time and the stitch comparison are our estimates. '
                  'Drawings, tables, the pattern writer and the yarn check are our own. Last checked 30 December 2026.</div>')
assert all(x in ccm for x in ('id="warm-stitch"', 'id="second-mitten"', 'id="cms-out"', 'id="problems"', "Updated 30 December 2026", "Last checked 30 December 2026", "Where the thumb stitches go"))
assert 'Pattern, writer and drawings are our own' not in ccm
ccm_faq += [
    ("What is the warmest crochet stitch for mittens?", "Thermal single crochet is the warmest because it builds a double layer of fabric, but it uses much more yarn and is slow. Plain single crochet with a slightly small hook is dense, windproof and the best everyday choice."),
    ("How do you stop holes at the thumb of crochet mittens?", "On the first thumb round, work one stitch in each chain and each skipped stitch plus one extra stitch at each corner of the opening. Decrease the extra stitches away on the next round, and pull any small gap closed with the yarn tail."),
    ("How do I know if I have enough yarn for the second mitten?", "Weigh the finished first mitten and the yarn left. If the leftover weighs about 5% more than the mitten, you have enough; if not, work both cuffs in a contrast colour or get a ball from the same dye lot."),
    ("Why are my crochet mittens too big?", "Usually your gauge is looser than the pattern's or the fingertip circle got one increase round too many. Go down a hook size or stop increasing a round earlier, and try the mitten on before working the hand."),
]
