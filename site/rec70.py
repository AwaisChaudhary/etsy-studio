# 29 Dec 2026 RECOVERY run 70: improve /sock-size-chart (exec'd from build.py just before its page() call).
# Patches sk (page body) and sk_faq in place. Drawing, tables, the skein checker and wording are ours.
# Sources (read 29 Dec 2026): Dummies "How to knit a gusset heel" (upd. 26 Mar 2016: flap on half the stitches in a slipped-stitch
# pattern for thickness and durability; one pick-up per slipped edge stitch; 2 more flap rows = 1 more pick-up per side; an extra
# pick-up at each flap/instep corner prevents a hole); Knitty, Kate Atherley "Sock secrets: top-down sock gussets" (2025: slip the
# first stitch of each flap row; don't pick up in the corner gap, it widens the hole; take the extra stitch from the leg a round or two
# above; knit the picked-up stitches through the back loop on the next round); LoveCrafts "How to knit a sock: step 6 working a gusset"
# (10 Jun 2025: pick up a few extra stitches if needed to close gaps); Southern Skeins "Sock SOS" (5 Aug 2025: extra pick-up then
# decrease it away; fit problems are usually gauge, go down a needle; wool/nylon hugs the foot better than 100% wool or cotton; nylon
# reinforcing thread held with the yarn at heel and toe; at least ~20% nylon; darn thin patches early; ladders: tug the first
# stitches); Knit Picks "Guide to Knit Picks sock yarns" (27 Mar 2024: 75/25 wool/nylon, 80/20 high-twist, mohair adds durability,
# silk used for strength instead of nylon, tight-spun yarns have fewer yards per gram); Love Life Yarn "Best yarn for socks"
# (mod. 14 Jan 2026: wool/nylon usual, nylon for stretch and durability, superwash to machine wash, acrylic doesn't breathe, silk
# won't hold up as well, cotton can stretch out when wet; 100 g sock skeins about 420-440 yd).
_N0, _B0, _T0, _G0 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"


def _t0(x, y, t, s=22, a="middle", f=_N0, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _anat70_svg():
    d = "M150 40 H250 V250 H560 Q610 252 612 290 Q610 330 560 332 H190 Q140 332 140 290 L150 250 Z"
    s = '<rect width="680" height="430" fill="#fff"/>'
    s += f'<defs><clipPath id="skA"><path d="{d}"/></clipPath><marker id="ar0" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{_N0}"/></marker></defs>'
    s += f'<path d="{d}" fill="#d9eeec"/>'
    s += '<g clip-path="url(#skA)">'
    s += f'<rect x="130" y="40" width="140" height="44" fill="{_T0}"/>'
    for x in range(158, 250, 12):
        s += f'<path d="M{x} 42 V82" stroke="#fff" stroke-width="3" opacity=".6"/>'
    s += f'<rect x="120" y="180" width="70" height="100" fill="{_G0}"/>'
    for y in range(188, 280, 10):
        s += f'<path d="M124 {y} H186" stroke="#fff" stroke-width="2" opacity=".45"/>'
    s += f'<path d="M120 280 H200 V340 H120 Z" fill="#c07d0c"/>'
    s += f'<path d="M190 180 L330 332 H190 Z" fill="#9fd3cf"/>'
    s += f'<rect x="505" y="230" width="120" height="120" fill="{_B0}"/>'
    s += '</g>'
    s += f'<path d="{d}" fill="none" stroke="{_N0}" stroke-width="4"/>'
    s += f'<path d="M505 236 V346" stroke="{_N0}" stroke-width="3" stroke-dasharray="7 5"/>'
    # leaders + labels
    s += f'<path d="M255 62 H300" stroke="{_N0}" stroke-width="2"/>' + _t0(306, 70, "cuff (rib)", 24, "start", w="600")
    s += f'<path d="M255 140 H300" stroke="{_N0}" stroke-width="2"/>' + _t0(306, 148, "leg", 24, "start", w="600")
    s += f'<path d="M150 228 H100" stroke="{_N0}" stroke-width="2"/>' + _t0(94, 222, "heel", 22, "end", _G0, "700") + _t0(94, 246, "flap", 22, "end", _G0, "700")
    s += f'<path d="M150 318 H100" stroke="{_N0}" stroke-width="2"/>' + _t0(94, 312, "heel", 22, "end", "#9a6208", "700") + _t0(94, 336, "turn", 22, "end", "#9a6208", "700")
    s += f'<path d="M262 300 L300 214" stroke="{_N0}" stroke-width="2"/>' + _t0(300, 206, "gusset", 24, "start", "#1f6f6a", "700")
    s += _t0(410, 298, "foot", 24, w="600")
    s += f'<path d="M565 236 L585 196" stroke="{_N0}" stroke-width="2"/>' + _t0(600, 190, "toe", 24, "middle", _B0, "700")
    s += _t0(505, 226, "start toe here", 20, "end", _B0, "600")
    # dimension lines
    s += f'<path d="M30 40 V250" stroke="{_N0}" stroke-width="2.5" marker-start="url(#ar0)" marker-end="url(#ar0)"/>'
    s += f'<text x="22" y="145" font-size="22" text-anchor="middle" fill="{_N0}" font-weight="700" font-family="Inter,sans-serif" transform="rotate(-90 22 145)">leg height</text>'
    s += f'<path d="M142 375 H610" stroke="{_N0}" stroke-width="2.5" marker-start="url(#ar0)" marker-end="url(#ar0)"/>' + _t0(376, 410, "whole foot length", 23, w="700")
    s += f'<path d="M505 358 H610" stroke="{_B0}" stroke-width="2.5"/>' + _t0(557, 352, "2 in", 20, f=_B0, w="700")
    return ('<figure class="co-fig"><svg viewBox="0 0 680 430" role="img" aria-label="Side view of a cuff-down sock with each part shaded: ribbed cuff and leg at '
            'the top, heel flap and heel turn at the back, the triangular gusset where the heel meets the foot, the foot, and the toe. Arrows mark the leg height '
            'and the whole foot length; a dashed line 2 inches before the tip shows where to start the toe">' + s +
            '</svg><figcaption class="note">Our own drawing. The chart above gives the leg height and foot length for each size; the calculator gives the stitch '
            'counts for every part.</figcaption></figure>')


_SK70_OPTS = "".join(f'<option value="{x["id"]}"{" selected" if x["id"] == "women-m" else ""}>{e(x["name"])} ({e(x["shoe"])})</option>' for x in SK)
_SK70_TOOL = f'''<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Will my skein make a pair?</h3>
<p style="margin-top:0">Enter what the label says. The checker uses the same yarn model as the chart, so it's an estimate for plain socks.</p>
<div class="row2"><div class="field"><label for="sks-size">Size</label><select id="sks-size">{_SK70_OPTS}</select></div>
<div class="field"><label for="sks-leg">Leg</label><select id="sks-leg"><option value="ankle">Ankle (about 1.5 in)</option><option value="short">Short (about 4 in)</option><option value="crew" selected>Crew (chart height)</option><option value="tall">Tall, mid-calf (1.5 x crew)</option></select></div></div>
<div class="row2"><div class="field"><label for="sks-y">Yarn</label><select id="sks-y"><option value="1" selected>Fingering / sock</option><option value="0.8">Sport</option><option value="0.65">DK</option></select></div>
<div class="field"><label for="sks-n">Skeins</label><input type="number" id="sks-n" value="1" min="1" max="6" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="sks-yd">Yards per skein</label><input type="number" id="sks-yd" value="420" min="50" max="2000" step="1" inputmode="numeric"></div>
<div class="field"><label for="sks-g">Grams per skein</label><input type="number" id="sks-g" value="100" min="10" max="500" step="1" inputmode="numeric"></div></div>
</div><div class="result" aria-live="polite" id="sks-out"></div></div>'''

_sk70_skein = f'''<h2 id="skein">Will one skein make a pair? Check before you cast on</h2>
<p><strong>Short answer:</strong> a 100 g skein of fingering sock yarn (most are about 400 to 460 yards) makes a pair of plain crew socks for children and most women's sizes, by our estimate. Women's large and men's medium need around 430 to 445 yards, so check the label; men's large feet, tall legs, cables and textured stitches can run out. If it's close, shorten the leg, or knit the heels and toes in a second colour.</p>
{_SK70_TOOL}
<p><strong>Splitting one skein for two socks:</strong> weigh the skein and wind it into two balls of equal weight before you start, then knit each sock until its ball is nearly gone. Knitting toe-up? Make both feet first, then work the legs until the yarn runs out, so the legs come out as tall as the yarn allows and match. A kitchen scale that reads single grams is the most useful sock tool you can own.</p>
'''

_sk70_yarn = '''<h2 id="yarn">Which yarn makes socks that last?</h2>
<p><strong>Short answer:</strong> a wool and nylon blend, usually 75% wool to 25% nylon or 80/20, knitted at a firm gauge. The wool keeps feet warm and springs back; the nylon adds strength where heels and toes rub. Superwash versions can go in the washing machine.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Yarn</th><th scope="col">How it wears</th><th scope="col">Fit and feel</th><th scope="col">Worth knowing</th></tr></thead><tbody>
<tr><td><strong>Wool/nylon, 75/25 or 80/20</strong></td><td>The standard for everyday socks</td><td>Stretches and springs back, hugs the foot</td><td>Most "sock yarn" is this; superwash types are machine washable</td></tr>
<tr><td><strong>High-twist sock yarn</strong></td><td>Very hard-wearing</td><td>Firm, crisp stitches</td><td>Spun tightly, so fewer yards per gram: check the yardage, not just the weight</td></tr>
<tr><td><strong>Wool/mohair/nylon</strong></td><td>Hard-wearing; mohair adds strength</td><td>Slightly fuzzy, warm</td><td>Good for boot socks</td></tr>
<tr><td><strong>Wool/silk, no nylon</strong></td><td>Opinions differ: some makers use silk for strength, others find it wears faster</td><td>Soft, smooth, drapey</td><td>Usually hand wash; nice for dress or bed socks</td></tr>
<tr><td><strong>100% wool (not superwash)</strong></td><td>Wears through sooner at the heel without nylon</td><td>Warm, very elastic</td><td>Hand wash or it felts; reinforce heels and toes</td></tr>
<tr><td><strong>Cotton or bamboo blends</strong></td><td>Fine, but can stretch out</td><td>Little bounce, can sag when wet</td><td>Pick a blend with some elastic or nylon for summer socks</td></tr>
<tr><td><strong>Acrylic</strong></td><td>Hard-wearing</td><td>Doesn't breathe, so feet get sweaty</td><td>Better for bed socks and slipper socks than everyday wear</td></tr>
</tbody></table></div>
<p><strong>Four habits that make any sock last longer:</strong> knit firmly (a dense fabric rubs less than a loose one; our tip); work the heel flap in slip-stitch, which makes it thicker; hold a fine nylon reinforcing thread together with the yarn for the heel and toe; and darn thin patches as soon as you see them, before they become holes.</p>
'''

_sk70_fix = '''<h2 id="problems">Sock fit problems and how to fix them</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Hole where the heel flap meets the instep</td><td>A gap left at the corner when picking up the gusset</td><td>Pick up one extra stitch at each corner, taken from the leg a round or two above rather than in the gap itself, and decrease it away later. Knit the picked-up stitches through the back loop on the next round to tighten them</td></tr>
<tr><td>Loose, sloppy gusset stitches</td><td>Picking up through a loose edge</td><td>Slip the first stitch of every heel flap row so there's a neat chain to pick up through: one stitch per slipped stitch</td></tr>
<tr><td>Sock slides down or bags at the ankle</td><td>Too little negative ease, or yarn with little bounce</td><td>Go down a needle size or 4 stitches; use wool/nylon rather than cotton; a ribbed leg grips better than stockinette (our tip)</td></tr>
<tr><td>Hard to pull over the heel</td><td>Tight cast on, or a heel flap too short for a high instep</td><td>Use a stretchy cast on; add rows to the flap (every 2 extra rows = 1 more stitch to pick up each side)</td></tr>
<tr><td>Heel sits under the foot, sock pulls down at the back</td><td>Heel flap too shallow</td><td>Make the flap as many rows as it has stitches, or a few more</td></tr>
<tr><td>Ladders between needles</td><td>Loose stitches where needles change</td><td>Tug the second stitch on each new needle; shift a few stitches along every few rounds</td></tr>
<tr><td>Foot too long after washing</td><td>Row gauge changed in the wash</td><td>Wash your swatch first, and knit the foot to the measured length, not a row count</td></tr>
<tr><td>Heels and toes wear through fast</td><td>Soft yarn with no nylon, or a loose gauge</td><td>Wool/nylon yarn, a slip-stitch heel flap and reinforcing thread at heel and toe; darn thin spots early</td></tr>
</tbody></table></div>
'''

_a = 'makes a pair of plain adult socks in most sizes up to a men\'s medium.'
assert _a in sk
sk = sk.replace(_a, 'makes a pair of plain socks in most children\'s and women\'s sizes; a women\'s large or men\'s medium is close, so check the yardage.')
_h = '<h2>Heel flap, gusset and toe: the numbers</h2>'
_i = sk.index(_h)
sk = sk[:_i] + '<h2 id="anatomy">Parts of a sock, and where each measurement goes</h2>\n<p><strong>Short answer:</strong> a cuff-down sock goes cuff, leg, heel flap, heel turn, gusset, foot and toe. Leg height runs from the top of the cuff to the heel; the toe starts about 2 in before the end of the whole foot on adult socks.</p>\n' + _anat70_svg() + "\n" + sk[_i:]
_h = '<h2 id="slippers">'
_i = sk.index(_h)
sk = sk[:_i] + _sk70_skein + _sk70_yarn + sk[_i:]
_h = '<h2>What about crochet socks?</h2>'
_i = sk.index(_h)
sk = sk[:_i] + _sk70_fix + sk[_i:]
_q = sk.index('</div>', sk.index('<div class="quick">')) + 6
sk = sk[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 29 December 2026. Also on this page: '
                '<a href="#anatomy">parts of a sock</a>, <a href="#skein">will one skein make a pair?</a>, '
                '<a href="#yarn">yarn that lasts</a> and <a href="#problems">sock fit problems and fixes</a>.</p>') + sk[_q:]
_end = sk.rindex('</div></section>')
sk = sk[:_end] + ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> foot sizes and leg heights are from the Craft Yarn Council foot size chart; '
                  'negative ease against Knitty and Mary Maxim; heel flap, pick-up and gusset-hole fixes against Dummies, Knitty (Kate Atherley) and LoveCrafts; fit and '
                  'durability tips against Southern Skeins; yarn fibres against Knit Picks and Love Life Yarn. Stitch counts are plain maths from your gauge; yarn amounts '
                  'and the skein checker are our estimates. Drawing, tables, the calculator and the checker are our own. Last checked 29 December 2026.</div>') + sk[_end:]
assert all(x in sk for x in ('id="anatomy"', 'id="skein"', 'id="sks-out"', 'id="yarn"', 'id="problems"', "Updated 29 December 2026", "Last checked 29 December 2026"))
sk_faq += [
    ("How do I stop holes at the gusset of my socks?", "Pick up one extra stitch at each corner where the heel flap meets the instep, taking it from the leg a round or two above rather than in the gap, then decrease it away. Knitting the picked-up stitches through the back loop on the next round tightens them."),
    ("What is the best yarn for hand-knit socks that last?", "A wool and nylon blend, usually 75/25 or 80/20, knitted at a firm gauge. A slip-stitch heel flap and nylon reinforcing thread at the heel and toe help them last longer."),
    ("How do I split one skein evenly for two socks?", "Weigh the skein and wind it into two balls of equal weight, then knit one sock from each. Toe-up, you can knit both feet first and then work the legs until the yarn runs out."),
    ("Why do my hand-knit socks slide down?", "Usually there's too little negative ease or the yarn has little bounce. Knit about 10% smaller than the foot, go down a needle size or 4 stitches, and use wool/nylon yarn with a ribbed leg."),
]
