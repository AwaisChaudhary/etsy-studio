# 27 Dec 2026 RECOVERY run 47: shipping section for /how-to-price-a-crochet-blanket (bp47()).
# Executed from build.py just before _BP25 = bp25() (needs bk_yd, _BPB, _bpt, _bp_r, e).
# All drawings are our own SVG. Sources (read 27 Dec 2026):
#   USPS Domestic Mail Manual 283 (Ground Advantage commercial), archive 3 Nov 2025: parcels over 1 cubic foot (1,728 cu in) to zones 1-9
#     are priced on actual or dimensional weight, whichever is greater; L x W x H (whole inches) / 166, rounded up; 70 lb max price;
#     nonstandard fees over 22 in long and over 2 cubic feet.
#   ParcelPath "Best way to mail a blanket" (updated 15 Dec 2026): fold or roll, plastic or vacuum bag, snug box or poly mailer for a thin blanket,
#     a damp blanket sealed in plastic can go musty (its 139 divisor conflicts with the DMM; we use 166).
#   Shopify "How to ship clothes" (22 Feb 2024): poly bags/boxes, snug fit, plastic for moisture, weigh at home on a kitchen scale.
#   Etsy Community "Help with shipping a baby blanket": sellers use poly or bubble mailers for light blankets; flat rate is poor value for light items.
# Blanket weights: our model = yards from the page model x grams per yard at the middle of Yarn.com's (WEBS) metres-per-100 g range for each
#   weight (checked against Red Heart Super Saver 198 g / 364 yd and Bernat Blanket 300 g / 220 yd). Packaging allowance is our estimate.
BP47_M100 = {1: 405, 2: 295, 3: 210, 4: 160, 5: 115, 6: 70, 7: 40}
def bp47_g(b, wn, knit=False): return bk_yd(b, wn, 1 if knit else 1.27) * 100 / (BP47_M100[wn] * 1.0936)
def _lb(g): return g / 453.6
def _bp47_svg():
    N, G, B, T, C = "#1f2a44", "#e39a14", "#b8326a", "#2f8f8a", "#fbf8f1"
    def t(x, y, s, z=12, a="middle", f=N, w="400"): return f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{s}</text>'
    def box(x, y, w, h, d, col):
        # simple 3D box: front, top, side
        return (f'<path d="M{x} {y}h{w}v{h}h-{w}z" fill="#fff" stroke="{col}" stroke-width="2"/>'
                f'<path d="M{x} {y}l{d} -{d * 0.6:.0f}h{w}l-{d} {d * 0.6:.0f}z" fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="2"/>'
                f'<path d="M{x + w} {y}l{d} -{d * 0.6:.0f}v{h}l-{d} {d * 0.6:.0f}z" fill="{col}" fill-opacity=".3" stroke="{col}" stroke-width="2"/>')
    tw = _lb(bp47_g(_bpt, 4)) + 0.5
    s = f'<rect x="0" y="0" width="580" height="270" rx="12" fill="{C}"/>'
    s += t(145, 28, "Folded loosely", 13, w="700") + t(435, 28, "Rolled and squeezed", 13, w="700")
    s += box(55, 85, 150, 95, 34, B)
    for i in range(4): s += f'<path d="M70 {104 + i * 20}q60 -12 120 0" fill="none" stroke="{B}" stroke-width="2" stroke-opacity=".5"/>'
    s += t(130, 200, "18 × 14 × 10 in box", 12) + t(130, 218, "2,520 cu in, over 1 cu ft", 11)
    s += t(130, 240, "billed as 16 lb", 13, f=B, w="700")
    s += box(375, 115, 100, 65, 26, T)
    s += f'<ellipse cx="425" cy="148" rx="34" ry="20" fill="none" stroke="{T}" stroke-width="2"/><ellipse cx="425" cy="148" rx="18" ry="10" fill="none" stroke="{T}" stroke-width="2"/>'
    s += t(435, 200, "12 × 12 × 8 in box", 12) + t(435, 218, "1,152 cu in, under 1 cu ft", 11)
    s += t(435, 240, f"billed as {_m.ceil(tw)} lb (real weight)", 13, f=T, w="700")
    s += f'<path d="M262 135h50" stroke="{N}" stroke-width="2"/><path d="M306 129l7 6-7 6" fill="none" stroke="{N}" stroke-width="2"/>'
    return ('<figure class="ts-fig"><svg viewBox="0 0 580 270" style="max-width:640px" role="img" aria-label="The same worsted throw folded loosely in an 18 by 14 by 10 inch box is billed as 16 pounds; rolled and squeezed into a 12 by 12 by 8 inch box it is billed on its real weight">'
            + s + '</svg><figcaption class="note">Our drawing: the same worsted throw in two boxes, USPS Ground Advantage dimensional weight (length × width × height ÷ 166 when over 1 cubic foot).</figcaption></figure>')

def bp47():
    ids = ("baby", "throw", "twin", "queen")
    def cell(g, pack):
        lb = _lb(g); return f'{lb:.1f} lb ({g / 1000:.1f} kg)<br><span class="muted">packed about {_m.ceil(lb + pack)} lb</span>'
    rows = "".join(f'<tr><th scope="row">{e(_BPB[i]["name"])}<br><span class="muted">{_BPB[i]["w"]} × {_BPB[i]["l"]} in</span></th><td>{cell(bp47_g(_BPB[i], 4), 0.5)}</td><td>{cell(bp47_g(_BPB[i], 6), 0.5)}</td><td>{cell(bp47_g(_BPB[i], 4, True), 0.5)}</td></tr>' for i in ids)
    tw, tq = _lb(bp47_g(_bpt, 4)), _lb(bp47_g(_BPB["queen"], 4))
    d = {}
    d["SHIP"] = f'''<h2 id="shipping">How much does it cost to ship a crochet blanket?</h2>
<p>Postage depends on the packed weight and, for a big box, its size. By our estimate a worsted crochet throw weighs about <strong>{tw:.1f} lb</strong> and a queen about <strong>{tq:.0f} lb</strong>, before packaging. Weigh yours on a kitchen scale once it's packed, then put that weight into the carrier's or Etsy's postage calculator.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Blanket</th><th scope="col">Crochet, worsted (4)</th><th scope="col">Crochet, super bulky (6)</th><th scope="col">Knit, worsted (4)</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:12px">Our estimates: the page's yarn amounts × the typical weight of each yarn (middle of Yarn.com's length per 100 g range; close to Red Heart Super Saver and Bernat Blanket labels). "Packed" adds about half a pound for a bag, tissue and a box or mailer and rounds up to the next pound, as postage is priced. Cotton and wool are heavier than acrylic, so weigh the real thing.</p></div>
<div class="narrow prose">
<h3>Why a big box can cost more than the blanket weighs</h3>
<p>USPS prices a Ground Advantage parcel bigger than <strong>1 cubic foot</strong> (1,728 cubic inches) on whichever is greater, its real weight or its <strong>dimensional weight</strong>: length × width × height in inches, divided by 166 and rounded up (USPS Domestic Mail Manual 283). A blanket is light for its bulk, so a loose box gets billed as if it were much heavier:</p>
{_bp47_svg()}
<ol><li><strong>Wash it first and let it dry fully.</strong> A damp blanket sealed in plastic can go musty on the way (ParcelPath).</li>
<li><strong>Fold or roll it tight</strong> and put it in a clear plastic or vacuum bag, pressing the air out, so rain and dirt can't reach it.</li>
<li><strong>Use the smallest box it fits snugly</strong>, ideally under 12 × 12 × 12 in. A baby blanket or thin throw often goes in a poly mailer, which weighs next to nothing; Etsy sellers use poly or bubble mailers for light blankets and skip flat rate boxes, which are poor value for something light.</li>
<li><strong>Add a care card</strong> with the washing instructions from the yarn label.</li>
<li><strong>Weigh it packed</strong> and charge that postage, or build it into the price if you offer free shipping.</li></ol>
<p>Very big parcels also pick up extra fees: USPS adds a nonstandard fee for parcels over 22 in long and over 2 cubic feet. A queen or king blanket squeezed into a vacuum bag usually avoids both. Outside the US, the same idea holds: carriers price by weight and size bands, so the smaller and tighter the parcel, the cheaper it goes.</p>'''
    d["FAQ"] = [
        ("How much does a crochet blanket weigh?", f"By our estimate a worsted acrylic crochet throw (50 × 60 in) weighs about {tw:.1f} lb, a baby blanket about {_lb(bp47_g(_BPB['baby'], 4)):.1f} lb and a queen about {tq:.0f} lb. Super bulky and cotton blankets are heavier. Weigh yours on a kitchen scale to be sure."),
        ("How much does it cost to ship a crochet blanket?", f"It depends on the carrier, the distance and the packed weight. A worsted throw packs to about {_m.ceil(tw + 0.5)} lb by our estimate. Keep the box under 1 cubic foot, because USPS bills bigger Ground Advantage parcels on length × width × height ÷ 166 if that's more than the real weight."),
        ("What's the best way to ship a blanket?", "Wash and dry it, fold or roll it tight into a plastic or vacuum bag, and send it in a poly mailer or the smallest box it fits snugly. Add a care card, weigh the parcel and charge the real postage or build it into the price."),
    ]
    return d
