# 29 Dec 2026 RECOVERY run 68: improve /how-to-knit-slippers (exec'd from plan41.py just before its SHOP_FOR/page() call).
# Patches ksl (page body) and ksl_faq in place. Drawing, tables, the converter and wording are ours.
# Sources (read 29 Dec 2026): Whistle and Ivy "7 tried and tested ways to make knit and crochet slippers non slip" (upd. 4 Nov 2023:
# hot glue, puffy paint, silicone caulk, felt, shelf liner, Plasti-Dip, suede; suede most durable; puffy paint needs about a day and can
# peel; silicone 24 h and can be too grippy; hot glue hard and melts in a dryer; felt alone isn't grippy); Moogly "Make slippers non
# slip" (mod. 21 Apr 2026: dots of puffy paint or Plasti-Dip, rug backing liquid in 2 coats, sewn-on rug pad, ready-made knit/crochet or
# suede soles with blanket stitch, anti-skid gripper fabric, sock-stop liquid; comments: waxed thread outlasts yarn, use non-toxic grip
# for children); Gina Michele "How to make and attach non slip soles to knit slippers" (5 Jun 2026: trace the sole, cut fleece, whip
# stitch, then small puffy paint dots, cure overnight, wash cold and air dry, refresh dots when worn).
_N8, _B8, _T8, _G8 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"


def _t8(x, y, t, s=22, a="middle", f=_N8, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _sole8(ox):
    return (f'<path d="M{ox + 80} 70 C{ox + 80} 30 {ox + 180} 30 {ox + 180} 80 L{ox + 175} 230 C{ox + 172} 290 {ox + 168} 330 {ox + 130} 330 '
            f'C{ox + 92} 330 {ox + 88} 290 {ox + 86} 230 Z" fill="#f6f1e7" stroke="{_N8}" stroke-width="2.5"/>')


def _grip68_svg():
    s = '<rect width="640" height="400" fill="#fff"/>'
    # left: dots on ball and heel, none in the arch
    s += _sole8(20)
    dots = [(115, 75), (145, 75), (105, 105), (130, 105), (155, 105), (115, 135), (145, 135),
            (115, 270), (140, 270), (120, 300), (140, 300)]
    s += "".join(f'<circle cx="{x + 20}" cy="{y}" r="7" fill="{_B8}"/>' for x, y in dots)
    s += _t8(150, 375, "Paint dots: ball and heel", 27)
    # right: two suede pads sewn on
    ox = 340
    s += _sole8(ox)
    s += f'<path d="M{ox + 92} 70 C{ox + 92} 42 {ox + 168} 42 {ox + 168} 80 L{ox + 165} 150 H{ox + 95} Z" fill="{_G8}" opacity=".6" stroke="{_G8}" stroke-width="2" stroke-dasharray="5 4"/>'
    s += f'<path d="M{ox + 97} 250 H{ox + 163} C{ox + 162} 300 {ox + 158} 318 {ox + 130} 318 C{ox + 102} 318 {ox + 98} 300 {ox + 97} 250 Z" fill="{_G8}" opacity=".6" stroke="{_G8}" stroke-width="2" stroke-dasharray="5 4"/>'
    s += _t8(ox + 130, 375, "Suede pads, sewn round", 27)
    s += _t8(150, 24, "Toe", 22, f=_T8) + _t8(470, 24, "Toe", 22, f=_T8)
    return ('<figure class="co-fig"><svg viewBox="0 0 640 400" role="img" aria-label="Two slipper soles seen from below. Left: small grip dots on the '
            'ball of the foot and the heel, none under the arch. Right: two suede patches sewn onto the ball and the heel">' + s +
            '</svg><figcaption class="note">Our own drawing. Grip goes where the foot presses down: the ball and the heel. Two small suede pieces use less leather than one whole sole.</figcaption></figure>')


_KS68_TOOL = '''<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Slipper pattern gauge converter</h3>
<p style="margin-top:0">Your yarn knits up thicker or thinner than the pattern's? Enter the pattern's numbers and your swatch to get your cast on.</p>
<div class="row2"><div class="field"><label for="ksc-n">Pattern cast on (stitches)</label><input type="number" id="ksc-n" value="26" min="6" max="200" step="1" inputmode="numeric"></div>
<div class="field"><label for="ksc-p">Pattern gauge: stitches per 4 in (10 cm)</label><input type="number" id="ksc-p" value="14" min="4" max="40" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="ksc-g">Your gauge: stitches per 4 in (10 cm)</label><input type="number" id="ksc-g" value="16" min="4" max="40" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="ksc-e">Round to</label><select id="ksc-e"><option value="2" selected>An even number (gathered toe, k2tog rows)</option><option value="1">Any whole number</option><option value="4">A multiple of 4 (k2, p2 rib cuff)</option></select></div></div>
</div><div class="result" aria-live="polite" id="ksc-out"></div></div>'''

_ks68_conv = f'''<h2 id="convert">Using a different yarn than the pattern</h2>
<p><strong>Short answer:</strong> the width of a slipper comes from the cast on, so change the stitch count, not the needle, when your yarn is thicker or thinner. Divide the pattern's cast on by the pattern's stitches per 4 in to get the width it was meant to be, then multiply by your own stitches per 4 in. Length needs no maths: knit to the measurement the pattern gives, not the row count.</p>
{_KS68_TOOL}
<p>Knit a garter swatch at least 4 in (10 cm) wide with the needles you will use, and measure it lying flat without stretching. Slipper fabric should feel firm and thick; if your swatch is floppy, go down a needle size and swatch again before converting.</p>
'''

_ks68_grip = f'''<h2 id="non-slip">Make the soles non-slip</h2>
<p><strong>Short answer:</strong> knitted soles are slippery on wooden floors, tiles and stairs, so add grip before anyone wears them. Sewn-on suede or leather soles last longest. Dots of puffy fabric paint or a sock-grip liquid are the quickest, but they wear off and need topping up. Whatever you use, put it on the ball of the foot and the heel, and keep dots small so they don't feel like pebbles.</p>
{_grip68_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Method</th><th scope="col">Grip</th><th scope="col">Lasts</th><th scope="col">Washing</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td><strong>Suede or leather soles</strong>, sewn on</td><td>Good, never sticky</td><td>Longest</td><td>Hand wash, dry flat</td><td>Punch holes round the edge first, then sew with waxed thread or strong yarn in blanket or whip stitch</td></tr>
<tr><td><strong>Puffy fabric paint</strong> dots</td><td>Good</td><td>Weeks to months; can peel</td><td>Cold, gentle, air dry, once fully dry</td><td>Leave to dry flat overnight or a full day; add more dots when they wear</td></tr>
<tr><td><strong>Sock-grip liquid</strong> (latex or rubber)</td><td>Good</td><td>Medium</td><td>Follow the bottle</td><td>Made for socks, so it stays flexible; check the label if the wearer has a latex allergy</td></tr>
<tr><td><strong>Grip fabric or rug-pad</strong> sewn on</td><td>Good</td><td>Medium to long</td><td>Usually machine washable</td><td>Cut to the sole shape and whip stitch round; removable later</td></tr>
<tr><td><strong>Brush-on rug backing</strong> or rubber dip</td><td>Very grippy</td><td>Medium</td><td>Varies; can stay tacky</td><td>Two or three thin coats; strong smell, so not our pick for children</td></tr>
<tr><td><strong>Silicone sealant</strong> or <strong>hot glue</strong></td><td>Can be too grippy, or hard</td><td>Short to medium</td><td>Hot glue melts in a tumble dryer</td><td>Can catch on carpet and trip you; silicone needs 24 hours to set</td></tr>
<tr><td><strong>Felt sole</strong> on its own</td><td>Not much</td><td>Medium</td><td>Hand wash</td><td>Adds thickness and warmth; still add dots or suede for grip</td></tr>
</tbody></table></div>
<p>For children, older people and anyone using stairs, grip is a must. Choose a soft, washable product meant for fabric, and let it dry completely before the slippers are worn or washed. The crochet version of this page has <a href="{{CR}}#non-slip">more non-slip ideas</a>.</p>
'''

_ks68_fix = '''<h2 id="problems">Slipper problems and how to fix them</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Slipper falls off at the heel</td><td>Opening too long, or the fabric is loose</td><td>Sew the top seam a little further back, or add the tie cord or crochet edge from the writer</td></tr>
<tr><td>Too wide, foot slides about</td><td>Gauge looser than the writer assumed</td><td>Knit a swatch and enter it in the writer, or go down a needle size; or cast on 2 fewer</td></tr>
<tr><td>Tight over the top of the foot</td><td>Top seam too long, or a high instep</td><td>Undo a few stitches of the seam; next time cast on 2 more</td></tr>
<tr><td>Toes hit the end, heel hangs out</td><td>Too few rows before the toe</td><td>Undo the toe, knit 2 to 4 more ridges, redo the toe</td></tr>
<tr><td>Hole at the toe tip</td><td>Gathered loosely</td><td>Run the tail through the last stitches twice, pull tight and stitch across the tip</td></tr>
<tr><td>Bulky ridge at the heel</td><td>Cast-on edges sewn on top of each other</td><td>Lay the edges side by side and use mattress stitch, not an overcast seam</td></tr>
<tr><td>Grew longer after wearing</td><td>Garter stitch relaxes, especially in acrylic</td><td>Knit them slightly short, use worsted held double or wool, or add a crochet edge</td></tr>
<tr><td>Second slipper a different size</td><td>Ridges not counted on the first</td><td>Count the garter ridges on slipper one and knit the same number</td></tr>
</tbody></table></div>
'''

# the old short non-slip section is replaced by the fuller one (keep its crochet link target)
_a = ksl.index('<h2 id="non-slip">')
_b = ksl.index('<h2>Fitting tips</h2>')
_old = ksl[_a:_b]
_cr = _old[_old.index('<a href="') + 9:]
_cr = _cr[:_cr.index('#non-slip')]
ksl = ksl[:_a] + _ks68_grip.replace("{CR}", _cr) + ksl[_b:]
# converter after the size chart notes (before "Why this shape works"), problems before "Fitting tips"
_h = '<h2>Why this shape works</h2>'
_i = ksl.index(_h)
ksl = ksl[:_i] + _ks68_conv + ksl[_i:]
_h = '<h2>Fitting tips</h2>'
_i = ksl.index(_h)
ksl = ksl[:_i] + _ks68_fix + ksl[_i:]
_q = ksl.index('</div>', ksl.index('<div class="quick">')) + 6
ksl = ksl[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 29 December 2026. Also on this page: '
                  '<a href="#size-chart">size chart</a>, <a href="#convert">a gauge converter for other patterns</a>, '
                  '<a href="#non-slip">non-slip soles compared</a> and <a href="#problems">slipper problems and fixes</a>.</p>') + ksl[_q:]
_o = ksl[ksl.index('<p class="note">Pattern, writer and drawings are our own'):]
_o = _o[:_o.index('</p>') + 4]
ksl = ksl.replace(_o, '<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> the flat construction (garter rectangle knitted heel to toe, '
                  'gathered toe, top and heel seams) was checked against free flat-knit slipper patterns from Make and Do Crew, AllFreeKnitting, FaveCrafts, Purl Soho and '
                  'Utah State University Extension; the non-slip table against Whistle and Ivy (seven methods tested side by side), Moogly and Gina Michele. Needle sizes follow '
                  'the Craft Yarn Council yarn weight guidelines, a size or so smaller for a firm fabric. Foot sizes are typical figures; gauges, yarn and time are our estimates, '
                  'so try the slipper on before you sew the top. Drawings, tables, the pattern writer and the gauge converter are our own. Last checked 29 December 2026.</div>')
assert all(x in ksl for x in ('id="convert"', 'id="ksc-out"', 'id="non-slip"', 'id="problems"', "Updated 29 December 2026", "Last checked 29 December 2026", "crochet-slippers-pattern"))
assert ksl.count('id="non-slip"') == 1 and 'Pattern, writer and drawings are our own' not in ksl and "{CR}" not in ksl
ksl_faq += [
    ("What is the best non-slip sole for knitted slippers?", "Sewn-on suede or leather soles last longest and are never sticky. Dots of puffy fabric paint or sock-grip liquid are quicker but wear off and need topping up. Put the grip on the ball of the foot and the heel."),
    ("Can I use a different yarn than the slipper pattern says?", "Yes, if you change the cast on. Divide the pattern's cast on by its stitches per 4 in and multiply by yours, then knit to the length in inches rather than the row count. The converter on this page does the sum."),
    ("Why do my knitted slippers fall off?", "Usually the opening is too long or the fabric too loose. Sew the top seam a little further towards the heel, knit on smaller needles, or add a tie cord or crochet edge round the opening."),
    ("Can you put knitted slippers in the washing machine?", "Acrylic and superwash yarn slippers can usually go in on a gentle cool wash; dry them flat. Wool that isn't superwash can felt and shrink, and painted or glued grip lasts longer with a cold wash and air drying."),
]
