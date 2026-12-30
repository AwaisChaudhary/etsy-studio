# 30 Dec 2026 RECOVERY run 75: improve /crochet-slippers-pattern (exec'd from plan40.py just before its SHOP_FOR/page() call).
# Patches csl (page body) and csl_faq in place. Drawing, tables, the family planner and wording are ours.
# Sources (read 30 Dec 2026): Moogly "10+ great ways to make slippers non slip" (mod. 21 Apr 2026: plastic dip dots, non-skid rug
# backing liquid in two coats, puffy paint (mixed results), hot glue left to set, sewn-on rug pad or shelf liner, silicone, leather,
# suede or felt soles, gripper fabric; keep glued grips out of the dryer; check product labels before using on baby slippers);
# A Crocheted Simplicity "Willow crochet slippers" (upd. 4 Aug 2026: puff paint on soles easiest and cheapest; gentle cycle, lay flat,
# mesh bag; check the yarn label) and "Winter Waves kimono slippers" (upd. 25 Jul 2026: double sole; a tightening round in back loops
# with a smaller hook if the opening is loose); Make and Do Crew "Quick crochet slipper socks" (upd. 5 Jul 2026: size by foot width;
# yarn soles wear out fast; leather soles sewn on with doubled monofilament). Ratings and problems table are our own guidance.
_N75, _B75, _T75, _G75, _P75 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#f4e9dc"


def _t75(x, y, t, s=24, a="middle", f=_N75, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _measure75_svg():
    s = '<rect width="780" height="440" fill="#fff"/>'
    # left: a foot from above, length arrow and the ball-of-foot line
    s += f'<ellipse cx="190" cy="200" rx="64" ry="145" fill="{_P75}" stroke="{_N75}" stroke-width="3"/>'
    for i, (dx, dy, r) in enumerate([(-44, -128, 15), (-18, -146, 13), (6, -150, 12), (28, -144, 11), (48, -130, 10)]):
        s += f'<circle cx="{190 + dx}" cy="{200 + dy}" r="{r}" fill="{_P75}" stroke="{_N75}" stroke-width="3"/>'
    s += f'<line x1="122" y1="118" x2="258" y2="118" stroke="{_B75}" stroke-width="6" stroke-linecap="round"/>'
    s += f'<line x1="300" y1="40" x2="300" y2="345" stroke="{_T75}" stroke-width="5"/>'
    s += f'<path d="M288 56 L300 38 L312 56 M288 329 L300 347 L312 329" fill="none" stroke="{_T75}" stroke-width="5"/>'
    s += f'<line x1="270" y1="40" x2="310" y2="40" stroke="{_T75}" stroke-width="2" stroke-dasharray="5 4"/>'
    s += f'<line x1="250" y1="345" x2="310" y2="345" stroke="{_T75}" stroke-width="2" stroke-dasharray="5 4"/>'
    s += _t75(190, 390, "Length: heel to longest toe", 26, "middle", _T75, "600")
    s += _t75(190, 425, "Around: widest part (pink)", 26, "middle", _B75, "600")
    # right: the slipper from above, toe cup and sole rows
    s += f'<path d="M520 120 Q520 36 590 36 Q660 36 660 120 L660 300 Q660 350 590 350 Q520 350 520 300 Z" fill="{_B75}" opacity=".9" stroke="{_N75}" stroke-width="3"/>'
    s += f'<path d="M520 160 L520 120 Q520 36 590 36 Q660 36 660 120 L660 160 Z" fill="{_T75}" stroke="{_N75}" stroke-width="3"/>'
    s += f'<path d="M552 170 Q590 150 628 170 L628 300 Q628 326 590 326 Q552 326 552 300 Z" fill="{_P75}" stroke="{_N75}" stroke-width="3"/>'
    s += f'<line x1="590" y1="326" x2="590" y2="350" stroke="{_G75}" stroke-width="7"/>'
    s += _t75(700, 105, "40%", 30, "start", _T75, "700") + _t75(700, 265, "60%", 30, "start", _B75, "700")
    s += _t75(590, 390, "Toe cup in rounds, then rows", 26, "middle", _N75, "600")
    s += _t75(590, 425, "Gold = heel seam", 26, "middle", _G75, "600")
    return ('<figure class="co-fig"><svg viewBox="0 0 780 440" role="img" aria-label="Left: a foot seen from above, with a green arrow for the length from the back '
            'of the heel to the longest toe and a pink line across the widest part, the ball of the foot, where you measure around. Right: the slipper seen from '
            'above. The toe cup, worked in rounds, is the first 40 percent of the length; the rows to the heel are the other 60 percent, with the instep left open '
            'and a short seam at the heel." style="width:100%;height:auto">' + s +
            '</svg><figcaption><strong>Two measurements make the whole slipper.</strong> Our own drawing. The distance around the ball of the foot sets the '
            'toe width; the heel-to-toe length sets when the toe cup stops (about 40%) and when the rows stop.</figcaption></figure>')


_csl75_measure = f'''<h2 id="measure">How to measure a foot for slippers</h2>
<p><strong>Short answer:</strong> stand on a sheet of paper and measure from the back of the heel to the tip of the longest toe, then wrap a tape round the widest part of the foot, across the ball, without pulling. Use the bigger foot if the two differ. Those two numbers go into the writer under "My own foot measurements".</p>
{_measure75_svg()}
<ul><li><strong>Measure in the evening, standing up.</strong> Feet spread a little under weight and swell a little through the day, so a slipper that fits then fits all day.</li>
<li><strong>Can't measure the person?</strong> Trace round one of their shoes' insoles, or measure a sock that fits them, laid flat and unstretched (double the width for the distance around).</li>
<li><strong>Thick socks inside?</strong> Add about 1/4 in (6 mm) to the distance around, and make the length the same as the foot rather than a touch shorter.</li></ul>
'''

_csl75_grip = '''<h2 id="non-slip">How to make crochet slippers non-slip</h2>
<p><strong>Short answer:</strong> dots or lines of puffy fabric paint, or a non-slip rug-backing liquid, are the cheapest grip and fine for most people. For slippers that get daily wear, or for children and older people, sew on a suede or leather sole: it grips, and it stops the crochet sole wearing through.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Method</th><th scope="col">Grip</th><th scope="col">Lasts</th><th scope="col">Washing</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td>Puffy fabric paint</td><td>Good</td><td>Months; touch up</td><td>Gentle wash, never the dryer</td><td>Easiest and cheapest; dry flat for a day or two</td></tr>
<tr><td>Non-slip rug-backing liquid</td><td>Very good</td><td>Months</td><td>Gentle wash</td><td>Paint on two thin coats, letting each dry</td></tr>
<tr><td>Liquid rubber dip, dotted on</td><td>Very good</td><td>Long</td><td>Gentle wash</td><td>Dot with a cotton bud; read the safety label first</td></tr>
<tr><td>Suede or leather sole, sewn on</td><td>Good</td><td>Longest</td><td>Hand wash</td><td>Also protects the yarn; sew with strong thread</td></tr>
<tr><td>Rug pad or shelf liner, sewn on</td><td>Good</td><td>Medium</td><td>Gentle wash</td><td>Cut it a little smaller than the sole</td></tr>
<tr><td>Hot glue dots</td><td>Fair</td><td>Short</td><td>Often peels</td><td>Quick, but can feel hard and lift in the wash</td></tr>
</tbody></table></div>
<p>The grip and lasting ratings are our comparison, drawn from the methods yarn companies and slipper designers recommend. Put the slipper on a foot-shaped piece of card first, so the grip goes only on the part that touches the floor. For baby and toddler slippers, choose a sewn-on sole or a product labelled safe for children. For children and older people, grip on the sole is not optional.</p>
'''

_csl75_fix = '''<h2 id="problems">Crochet slipper problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Slips off at the heel</td><td>Opening too wide or slipper too long</td><td>Ribbed collar, a tie cord, or one round of sc in the back loops with a hook a size smaller</td></tr>
<tr><td>Baggy round the foot</td><td>Gauge looser than the writer's</td><td>Go down a hook size, or type your swatch's stitches per 4 in into the writer</td></tr>
<tr><td>Squeezes the toes</td><td>Toe circle too small or tight tension</td><td>Add one more increase round; crochet the toe a little looser</td></tr>
<tr><td>Holes at the corners of the opening</td><td>Gap where the rows start</td><td>Sc2tog across each corner in the edge round, or close it with the yarn tail</td></tr>
<tr><td>Sole wears through</td><td>Yarn takes all the rubbing</td><td>Worsted held double, plus a sewn-on suede sole; darn thin spots early</td></tr>
<tr><td>Stretched out after a week</td><td>Fabric too loose, or cotton yarn</td><td>Firmer gauge, wool blend or acrylic; make the next pair one size smaller</td></tr>
<tr><td>Bulky ridge at the heel</td><td>Seam slip stitched on the outside</td><td>Join with the slipper inside out, or sew the seam flat with the tail</td></tr>
<tr><td>The two slippers differ</td><td>Different row counts or tension</td><td>Count rows on a row counter; make both in one sitting if you can</td></tr>
</tbody></table></div>
<p>Wide feet or a high instep? Leave a few more stitches unworked over the instep (the writer's "left open" number) and work the toe one round shorter. Too long? Undo a row or two before you seam the heel: the heel seam is the last thing you do, so it is easy to change.</p>
'''

_csl75_sizes = [x for x in CSL_SIZES]
_csl75_def = {"child": 2, "women-m": 1, "men-m": 1}
_csl75_rows = "".join(
    f'<tr><td><label for="cfp-{x["id"]}">{e(x["name"])}</label><br><span class="muted">{e(x["shoe"])}</span></td>'
    f'<td><input type="number" class="cfp-n" id="cfp-{x["id"]}" data-c="{x["circ"]:g}" data-l="{_csl_mid(x):g}" data-n="{e(x["name"])}" '
    f'value="{_csl75_def.get(x["id"], 0)}" min="0" max="20" step="1" inputmode="numeric" style="width:4.5em"></td></tr>' for x in _csl75_sizes)

_csl75_family = f'''<h2 id="family">How much yarn for a family set of slippers?</h2>
<p><strong>Short answer:</strong> in chunky yarn, allow roughly 45 to 65 yards for a pair of children's slippers, 80 to 110 for a women's pair and 105 to 145 for a men's pair, by our estimates. Type how many pairs of each size you want and the planner adds it up into skeins and hours, so you can buy one dye lot for the whole set.</p>
<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Family slipper set planner</h3>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Size</th><th scope="col">Pairs</th></tr></thead><tbody>{_csl75_rows}</tbody></table></div>
<div class="row2"><div class="field"><label for="cfp-y">Yarn</label><select id="cfp-y"><option value="4d">Worsted held double</option><option value="5" selected>Chunky / bulky (5)</option><option value="6">Super bulky (6)</option><option value="4">Worsted, one strand (thin slipper)</option></select></div>
<div class="field"><label for="cfp-k">Yards per skein (from the label)</label><input type="number" id="cfp-k" value="150" min="20" max="2000" step="1" inputmode="numeric"></div></div>
</div><div class="result" aria-live="polite" id="cfp-out"></div></div>
<p>The planner uses the same firm single crochet gauge and yarn model as the pattern writer above and rounds skeins up from the top of each range. For worsted held double, the total is both strands together. Pom poms and a ribbed collar need a little more.</p>
'''

_i = csl.index('<h2 id="size-chart">')
csl = csl[:_i] + _csl75_measure + csl[_i:]
_a = csl.index('<h2 id="non-slip">')
_b = csl.index('<h2>Fitting tips</h2>')
_c = csl.index('<h2>Gifts, sets and selling</h2>')
csl = csl[:_a] + _csl75_grip + _csl75_fix + _csl75_family + csl[_c:]
_q = csl.index('</div>', csl.index('<div class="quick">')) + 6
csl = csl[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 30 December 2026. Also on this page: '
                  '<a href="#measure">how to measure a foot</a>, <a href="#non-slip">non-slip soles compared</a>, '
                  '<a href="#problems">slipper problems and fixes</a> and <a href="#family">a family set yarn planner</a>.</p>') + csl[_q:]
_o = csl[csl.index('<p class="note">Pattern, writer and drawings are our own'):]
_o = _o[:_o.index('</p>') + 4]
csl = csl.replace(_o, '<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> the toe-up construction (flat-circle toe, rows over '
                  'part of the stitches, folded heel seam) is standard crochet technique, checked against free beginner slipper patterns from Make and Do Crew, '
                  'Yarnspirations (Bernat and Red Heart), Oombawka Design and A Crocheted Simplicity. Non-slip methods and their care notes were checked against '
                  'Moogly, A Crocheted Simplicity and Make and Do Crew; foot sizes are the same typical figures as our sock size chart. Stitch counts are exact for '
                  'your gauge; yarn, time and the grip ratings are our estimates. Drawings, tables, the pattern writer and the planner are our own. '
                  'Last checked 30 December 2026.</div>')
assert all(x in csl for x in ('id="measure"', 'id="non-slip"', 'id="problems"', 'id="family"', 'id="cfp-out"', "Updated 30 December 2026", "Last checked 30 December 2026"))
assert 'Fitting tips' not in csl and 'Pattern, writer and drawings are our own' not in csl and csl.count('id="non-slip"') == 1
csl_faq += [
    ("Why do my crochet slippers keep falling off?", "Usually the opening is too wide or the slipper is a little long. Add a ribbed collar or a tie cord, or work one round of single crochet in the back loops with a hook a size smaller round the opening. Make the next pair about a quarter inch shorter than the foot."),
    ("How do I measure a foot for crochet slippers?", "Stand on paper and measure from the back of the heel to the longest toe, then measure around the widest part of the foot, across the ball, without pulling. Measure in the evening and use the bigger foot."),
    ("How can I make crochet slippers last longer?", "Use a firm gauge and a hard-wearing yarn such as worsted held double, and sew a suede or leather sole on with strong thread. Darn thin spots as soon as they appear, before a hole opens."),
    ("How much yarn for matching family slippers?", "In chunky yarn, roughly 45 to 65 yards per children's pair, 80 to 110 per women's pair and 105 to 145 per men's pair, by our estimates. The family set planner on this page adds up any mix of sizes into skeins."),
]
