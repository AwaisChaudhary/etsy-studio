# 1 Jan 2027 RECOVERY run 86: improve /how-to-make-a-pom-pom (exec'd from plan16.py just before its SHOP_FOR/page() call).
# Patches ppp (page body) and pp_faq in place. Drawing, tables and wording are ours.
# Sources (read 1 Jan 2027): Clover USA blog "How to use a Clover pom-pom maker" (6 Jan 2021: open arms, wrap one pair until full, close,
# wrap the other, cut along each arm holding it closed, 12-14 in tie through the gap, knot tight, wrap and knot again, open and pull apart,
# trim, tails attach); Moogly "Clover pom pom maker tutorial" (2017: wind until even with the straight part / curve filled, 12 in tie,
# wrap twice before pulling tight, two colours = hold 2 strands); Lion Brand "Clover Pom-Pom Maker" product page (sizes: XS 20 + 25 mm,
# S 35 + 45 mm, L 65 + 85 mm, XL 115 mm); All About Ami "Clover pom pom maker sizes" (mod. 2020: same sizes in inches; 3 3/8 in adult hats,
# 2 1/2 in child hats; tie with thinner yarn); Red Ted Art "How to use a Clover pom pom maker" (mod. 2021: overfilled maker can pop open,
# string ties stronger than yarn, maker slightly oval so trim); Briana K Designs "Quick faux fur pompom tutorial" (upd. 22 Nov 2026:
# 6 in circle adult hat, 8-9 in bigger, 3-4 in baby; cut backing only; running stitch through backing; stuffing; removable with a snap
# or yarn ties for washing); Crochet 365 Knit Too "How to make a fur pom pom" (upd. 25 Oct 2021: 5 in medium, 6 in larger; cut backing
# with snips; double thread; stuff before closing); See Kate Sew "How to make faux fur pom poms" (11 Jan 2024: finished ~2.5 / 3 / 4 in;
# 1/4 in running stitches; size varies with fabric and stuffing); Heather Handmade "How to make fur pompoms" (upd. 5 Jul 2023: basting
# stitch round the edge, gather, tie off). Finished fur sizes and the comparison/problems tables are our estimates/guidance, labelled.
_N86, _B86, _T86, _G86, _F86 = "#1f2a44", "#b8326a", "#2f8f8a", "#9a6c00", "#e9dcc8"


def _tx86(x, y, t, s=17, a="middle", f=_N86, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _fur86_svg():
    """Three panels: fur circle with a running stitch near the edge; gathered cup with a stuffing ball; finished pom with thread tail."""
    import math
    s = '<rect width="660" height="270" fill="#fff"/>'
    # panel 1: circle, backing side up
    cx, cy, r = 110, 120, 78
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{_F86}" stroke="{_N86}" stroke-width="2"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r - 10}" fill="none" stroke="{_B86}" stroke-width="3" stroke-dasharray="9 8"/>'
    s += f'<path d="M{cx - 30} {cy} h60 M{cx} {cy - 30} v60" stroke="#c9b89c" stroke-width="1.5"/>'
    s += _tx86(cx, cy + 6, "back", 18, "middle", "#6b6250", "500")
    s += _tx86(cx, 236, "1. cut the backing only", 19) + _tx86(cx, 258, "stitch 1/4 in in", 17, "middle", _B86, "500")
    # panel 2: gathered cup with stuffing
    cx = 330
    fur = "".join(f'<path d="M{cx + 60 * math.cos(a / 10 * math.pi):.1f} {140 + 40 * math.sin(a / 10 * math.pi):.1f} l{8 * math.cos(a / 10 * math.pi):.1f} {8 * math.sin(a / 10 * math.pi):.1f}" stroke="#b9a27a" stroke-width="2"/>' for a in range(0, 20))
    s += f'<path d="M{cx - 68} 110 Q{cx - 74} 190 {cx} 196 Q{cx + 74} 190 {cx + 68} 110 Z" fill="{_F86}" stroke="{_N86}" stroke-width="2"/>' + fur
    s += f'<ellipse cx="{cx}" cy="112" rx="68" ry="14" fill="#f7f1e6" stroke="{_N86}" stroke-width="2"/>'
    s += f'<circle cx="{cx}" cy="100" r="30" fill="#ffffff" stroke="#9aa3b5" stroke-width="2" stroke-dasharray="4 4"/>'
    s += f'<path d="M{cx - 68} 112 q-18 -20 -26 -46" fill="none" stroke="{_B86}" stroke-width="3"/><path d="M{cx + 68} 112 q18 -20 26 -46" fill="none" stroke="{_B86}" stroke-width="3"/>'
    s += _tx86(cx, 60, "stuffing", 17, "middle", "#4a5470", "500")
    s += _tx86(cx, 236, "2. pull to a cup, stuff", 19) + _tx86(cx, 258, "then pull tight, knot", 17, "middle", _B86, "500")
    # panel 3: finished pom
    cx = 550
    s += f'<circle cx="{cx}" cy="112" r="54" fill="{_F86}" stroke="{_N86}" stroke-width="2"/>'
    s += "".join(f'<path d="M{cx + 50 * math.cos(a / 12 * math.pi):.1f} {112 + 50 * math.sin(a / 12 * math.pi):.1f} l{10 * math.cos(a / 12 * math.pi):.1f} {10 * math.sin(a / 12 * math.pi):.1f}" stroke="#b9a27a" stroke-width="2.5"/>' for a in range(0, 24))
    s += f'<path d="M{cx} 172 q10 20 -4 40" fill="none" stroke="{_B86}" stroke-width="3"/>'
    s += _tx86(cx, 236, "3. finished pom", 19) + _tx86(cx, 258, "long tail to sew on", 17, "middle", _B86, "500")
    return ('<figure class="ts-fig" style="margin:16px 0"><svg style="max-width:620px" viewBox="0 0 660 270" role="img" aria-label="Three steps of a faux fur '
            'pom pom: a fur circle cut from the back with a running stitch a quarter inch in from the edge; the circle pulled up into a cup around a ball of '
            'stuffing; the finished round pom pom with a long thread tail for sewing it on.">' + s + '</svg><figcaption class="note">Our drawing: a faux fur '
            'pom pom is a gathered circle, not a cut yarn bundle.</figcaption></figure>')


_t = lambda rows: "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)

_pp86_compare = '''<h2 id="compare">Which pom pom method should you use?</h2>
<p><strong>Short answer:</strong> card rings for any size and no cost, a pom pom maker if you make lots of hats, a fork for tiny ones, and faux fur for a big, soft, washable-off pom pom. Fingers are quickest but least even.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Method</th><th scope="col">Good sizes</th><th scope="col">Speed</th><th scope="col">How even</th><th scope="col">Best for</th></tr></thead><tbody>
''' + _t([
    ("Card rings", "1 to 5 in", "10 to 20 min", "Good", "Any size; free; the helper above prints the template"),
    ("Pom pom maker", "3/4 to 4 1/2 in (set sizes)", "5 to 10 min", "Very good", "Lots of hat pom poms the same size"),
    ("Fork", "About 1 in", "5 min", "Fair", "Garlands, gift tags, baby booties"),
    ("Fingers", "2 to 3 in", "5 min", "Fair (trim more)", "Quick one-offs when you have nothing else"),
    ("Faux fur circle", "About 2.5 to 4 in", "15 min + sewing", "Very good", "Big fluffy hat pom poms you can take off to wash"),
]) + '''</tbody></table></div>
<p class="note" style="margin-top:12px">Times and evenness are our own guidance. Maker sizes are Clover's; faux fur sizes are from the tutorials in the box at the end of the page.</p>
'''

_pp86_maker = '''<h2 id="maker">How to use a pom pom maker</h2>
<p><strong>Short answer:</strong> open both pairs of arms, wrap one pair until full, close it, wrap the other pair, close it, cut along the groove round the edge, tie a strong strand tightly through the middle (wrap it twice, knot, then knot again), open the arms, pull the halves apart and trim.</p>
<ol><li>Pull all the arms out straight. Hold the yarn end against one pair and wrap back and forth evenly until the curve is filled.</li>
<li>Close that side and carry the yarn across to the other pair. Wrap it the same amount, close it and cut the yarn.</li>
<li>Holding the maker shut, slide small sharp scissors into the groove and cut all the way round both halves.</li>
<li>Pass a 12 in (30 cm) piece of strong yarn or string into the groove, wrap it round twice, pull as tight as you can and knot, then knot again.</li>
<li>Open the arms and pull the two halves of the maker apart. Roll the pom pom in your hands and trim. The tie ends attach it to your hat.</li></ol>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Clover maker</th><th scope="col">Pom pom size</th><th scope="col">Good for</th></tr></thead><tbody>
''' + _t([
    ("Extra small (pack of 2)", "20 mm (3/4 in) and 25 mm (1 in)", "Garlands, gift tags, charms, baby booties"),
    ("Small (pack of 2)", "35 mm (1 3/8 in) and 45 mm (1 5/8 in)", "Baby hats, keyrings, bag charms"),
    ("Large (pack of 2)", "65 mm (2 1/2 in) and 85 mm (3 3/8 in)", "Child hats (65 mm) and adult beanies (85 mm)"),
    ("Extra large (1)", "115 mm (4 1/2 in)", "Big bobble hats, cushions, pom pom rugs"),
]) + '''</tbody></table></div>
<p>A maker's pom pom is a little oval, so trim the ends to round it. Don't overfill it: a packed maker can pop open while you cut. For two colours, hold two strands together while you wrap, or wrap a different colour on each half. Sizes above are Clover's stated diameters; other brands are similar but check the pack.</p>
'''

_pp86_fur = '''<h2 id="faux-fur">How to make a faux fur pom pom</h2>
<p><strong>Short answer:</strong> draw a circle about 6 in (15 cm) across on the back of the faux fur, cut through the backing only, sew a running stitch about 1/4 in from the edge with doubled thread, pull it up into a cup, push in a ball of stuffing, pull tight and knot. It makes a pom pom roughly 3 to 4 in across for an adult hat.</p>
''' + _fur86_svg() + '''
<div class="tbl-wrap"><table><thead><tr><th scope="col">Circle to cut</th><th scope="col">Finished pom pom (about)</th><th scope="col">Good for</th></tr></thead><tbody>
''' + _t([
    ("3 to 4 in (8 to 10 cm)", "1.5 to 2 in", "Baby hats, bunny tails"),
    ("5 in (13 cm)", "2.5 to 3 in", "Child hats, keyrings"),
    ("6 in (15 cm)", "3 to 4 in", "Adult beanies"),
    ("8 to 9 in (20 to 23 cm)", "4 to 5 in", "Big, extra-fluffy hat pom poms"),
]) + '''</tbody></table></div>
<p class="note" style="margin-top:12px">Circle sizes are from Briana K Designs and Crochet 365 Knit Too; finished sizes are our estimate and change with the fur's thickness and how much you stuff it. Try it on the hat before you sew it on.</p>
<p>Cut with small snips or a craft knife, sliding the point under the pile so you only cut the fabric backing; the fur stays long and hides the seam. Use strong or doubled thread. Leave a long tail and sew the pom pom through the top of the hat, knotting it inside, or sew on a snap or use yarn ties so you can take it off before washing the hat.</p>
'''

_pp86_fix = '''<h2 id="problems">Pom pom problems and fixes</h2>
<p><strong>Short answer:</strong> most flat, gappy or shedding pom poms need more wraps and a tighter middle tie. Wrap until the hole is full, tie with strong yarn or string and pull hard.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>
''' + _t([
    ("Flat, floppy or see-through", "Too few wraps", "Wrap until the hole is completely full; next time use a smaller centre hole"),
    ("Falls apart or sheds strands", "Middle tie too loose", "Tie with string, dental floss or strong yarn; wrap twice, pull hard, double knot"),
    ("Tie snapped while pulling", "Weak or thick yarn", "Use a thinner, stronger strand (cotton string or floss) for the tie"),
    ("Lopsided or oval", "Uneven wrapping, or a maker's oval shape", "Roll it in your hands, then trim the long side in small snips, turning as you go"),
    ("Much smaller than expected", "Trimmed too much", "Cut rings about 1/4 in bigger than you want; trim a little at a time"),
    ("Stringy, not fluffy", "Smooth cotton, silk or tightly spun yarn", "Use wool or acrylic; hold a steam iron above wool (don't touch) to fluff it"),
    ("Card ring tore while cutting", "Thin card or a wide slot", "Use cereal-box card or two layers; make the slot narrow"),
    ("Pom pom droops on the hat", "Tied to only one stitch, or too heavy", "Take the ties through two stitches either side of the top and knot inside; choose a smaller pom pom"),
]) + '''</tbody></table></div>
<p class="note" style="margin-top:12px">Our own guidance, drawn from the tutorials in the box below.</p>
'''

_pp86_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> the card, fork and finger methods were checked against '
             'Mary Maxim, Purl Soho and Treasurie; pom pom maker steps against Clover USA\'s own guide, Moogly and Red Ted Art; Clover maker sizes against '
             'Lion Brand\'s product listing and All About Ami; faux fur pom poms against Briana K Designs, Crochet 365 Knit Too, See Kate Sew and Heather '
             'Handmade. Ring sizes, wraps, yarn amounts, finished fur sizes, times and the two tables of guidance are our own estimates. The helper, '
             'drawings and tables are ours. Last checked 1 January 2027.</div>\n')

# 1. updated line + jump links after the quick answer
_q = ppp.index('</div>', ppp.index('<div class="quick">')) + 6
ppp = ppp[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 1 January 2027. Also on this page: '
                  '<a href="#compare">which method to use</a>, <a href="#maker">using a pom pom maker</a>, '
                  '<a href="#faux-fur">faux fur pom poms</a> and <a href="#problems">problems and fixes</a>.</p>') + ppp[_q:]
# 2. comparison table after the card steps, before the finger method
_i = ppp.index('<h2>How to make a pom pom with your fingers</h2>')
ppp = ppp[:_i] + _pp86_compare + ppp[_i:]
# 3. maker + faux fur before the yarn section
_i = ppp.index('<h2>Which yarn makes the best pom pom?</h2>')
ppp = ppp[:_i] + _pp86_maker + _pp86_fur + ppp[_i:]
# 4. problems table replaces the old list
_a = ppp.index('<h2>Pom pom problems and fixes</h2>')
_b = ppp.index('<h2>What to make with pom poms</h2>')
ppp = ppp[:_a] + _pp86_fix + ppp[_b:]
# 5. how-we-checked box replaces the old note
_a = ppp.index('<p class="note">The methods are standard craft technique')
_b = ppp.index('</p>', _a) + 4
ppp = ppp[:_a] + _pp86_box + ppp[_b:]
assert all(x in ppp for x in ('id="compare"', 'id="maker"', 'id="faux-fur"', 'id="problems"', "Updated 1 January 2027", "Last checked 1 January 2027"))
assert ppp.count('id="problems"') == 1

pp_faq += [
    ("How do you use a pom pom maker?", "Open both pairs of arms, wrap one pair until full, close it, wrap the other pair and close it. Cut round the groove, tie a strong strand tightly through the middle (wrap twice, knot, knot again), open the arms, pull the halves apart and trim."),
    ("What size Clover pom pom maker for a hat?", "The 85 mm (3 3/8 in) maker for an adult beanie, 65 mm (2 1/2 in) for a child's hat and 35 to 45 mm for a baby hat. Both the 65 and 85 mm come in the Large pack."),
    ("How do you make a faux fur pom pom?", "Cut a circle about 6 in across from the back of the fur, cutting the backing only. Sew a running stitch about 1/4 in from the edge, pull it into a cup, add a ball of stuffing, pull tight and knot. It makes a pom pom about 3 to 4 in across."),
    ("How do you attach a pom pom so you can remove it?", "Sew a small snap or button to the top of the hat and a loop or the other half of the snap to the pom pom, or tie it on with yarn ties you can undo. Then take it off before washing the hat, which is useful for faux fur."),
]
