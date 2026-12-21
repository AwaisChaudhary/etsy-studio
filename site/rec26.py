# 21 Dec 2026 RECOVERY run 26: new blocks for /yarn-calculator (YC26_*) and /how-to-price-amigurumi (am26()).
# Executed from build.py just before the yarn calculator page; am26() is called once the am_* model exists.
# All drawings are our own SVG. Sources (read 21 Dec 2026):
# Held double: gather here "Knitting with yarn held double" (2 lace ~ fingering, 2 fingering ~ DK, 2 sport ~ light worsted, 2 DK ~ worsted/heavy worsted,
#   2 worsted ~ bulky); Lion Brand support (2 fingering = sport, 2 sport = worsted, 2 worsted = chunky to super bulky, swatch). Bulky pair is our estimate.
# One skein: Marly Bird "One ball projects" (worsted hat about 100-150 yd, basic cowl 150-250 yd). Skein lengths: this page's own ranges.
# Plush at craft fairs: TheCraftMap "How to sell plushies at craft fairs" (May 2026: 2-4 in $15-25, 5-8 in $30-55, 9 in+ $60-120; 40 to 80 pieces a day;
#   category price sign); Ribblr "Pricing" (bee, half an hour, $12; cow, 3 hours, about $45). Patterns: Ribblr (simple patterns $1-3, 2023), Sellfy
#   (designer Linda Skuja's best seller 9.99 euros, simpler ones about half). Hours and prices per animal are our own model.
YC_DBL = {0: 1, 1: 3, 2: 4, 3: 4, 4: 5, 5: 6}   # weight of one strand -> rough weight of two held together
_yw26 = {w["n"]: w for w in D["weights"]}
def _d26(pid, wn): return yc_yd(pid, YC_DBL[wn]) * 2
_y26s = {1: "Fingering (1)", 2: "Sport (2)", 3: "DK (3)", 4: "Worsted (4)", 5: "Bulky (5)"}
_y26r = {1: "Sport to DK (2 to 3)", 2: "Worsted, on the light side (4)", 3: "Worsted or heavy worsted (4)", 4: "Bulky (5), sometimes super bulky (6)", 5: "Super bulky (6), our estimate"}
_y26drows = "".join(f'<tr><th scope="row">{_y26s[n]}</th><td>{_y26r[n]}</td><td>{_d26("hat", n)} yd <span class="muted">({_d26("hat", n) // 2} a strand)</span></td><td>{_d26("scarf", n)} yd</td></tr>' for n in (1, 2, 3, 4, 5))
def _s26ball(x, y, c, d): return f'<circle cx="{x}" cy="{y}" r="26" fill="{c}"/><path d="M{x-20} {y-12}q20 11 40 0M{x-25} {y+2}q25 13 50 0M{x-19} {y+15}q19 9 38 0" fill="none" stroke="{d}" stroke-width="2"/>'
_y26svg = ('<figure class="ts-fig"><svg viewBox="0 0 360 170" role="img" aria-label="Drawing: one strand from each of two balls run side by side and are worked together as one thicker yarn">'
    '<text x="180" y="20" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1f2a44">Two strands, worked as one</text>'
    + _s26ball(44, 66, "#2f8f8a", "#1f6e6a") + _s26ball(44, 130, "#b8326a", "#84204a")
    + '<path d="M70 66C120 66 130 94 170 94H226" fill="none" stroke="#2f8f8a" stroke-width="4"/><path d="M70 130C120 130 130 101 170 101H226" fill="none" stroke="#b8326a" stroke-width="4"/>'
    + "".join(f'<path d="M{236 + i * 22} {62 + j * 20}l10 14 10-14" fill="none" stroke="#2f8f8a" stroke-width="4" stroke-linecap="round"/><path d="M{236 + i * 22} {67 + j * 20}l10 14 10-14" fill="none" stroke="#b8326a" stroke-width="4" stroke-linecap="round"/>' for i in range(5) for j in range(4))
    + '<text x="198" y="122" text-anchor="middle" font-size="11" fill="#1f2a44">hold both</text></svg><figcaption class="note">Our drawing. Every stitch uses both strands, so you need the full length twice.</figcaption></figure>')
# one skein: (weight, label, typical yards)
_Y26SK = [(1, "Fingering, 100 g", 420), (3, "DK, 100 g", 230), (4, "Worsted, 100 g", 200), (4, "Worsted, big 198 g skein (Red Heart Super Saver)", 364), (5, "Bulky, 100 g", 120)]
_y26n = {"hat": "adult beanie", "kidhat": "child's hat", "scarf": "6 ft scarf", "cowl": "cowl", "mitts": "adult mittens", "socks": "adult socks", "shawl": "medium shawl", "amig": "small toy", "babyb": "baby blanket", "babysw": "baby sweater"}
def _y26fit(wn, yd):
    ok, tight = [], []
    for p in D["projects"]:
        if p["id"] not in _y26n: continue
        need = p["yd"] * YC_M[wn]
        if need * 1.1 <= yd: ok.append(_y26n[p["id"]])
        elif need <= yd * 1.12: tight.append(_y26n[p["id"]])
    cap = lambda l: (", ".join(l)[:1].upper() + ", ".join(l)[1:]) if l else "–"
    return cap(ok), cap(tight)
_y26srows = "".join(f'<tr><th scope="row">{l}<br><span class="muted">about {y} yd ({round(y * 0.9144)} m)</span></th><td>{_y26fit(w, y)[0]}</td><td>{_y26fit(w, y)[1]}</td></tr>' for w, l, y in _Y26SK)
YC26_BLOCK = f'''<section style="padding-top:0"><div class="narrow prose"><h2 id="double">How much yarn do I need if I hold it double?</h2>
<p>Work out the yarn for the <strong>thicker weight the two strands make</strong>, then double it, because every stitch uses both strands. Two strands of DK behave roughly like worsted, so a knitted beanie needs about {yc_yd("hat", 4)} yards of each strand, <strong>{_d26("hat", 3)} yards in all</strong>. Set "Strands held together" to 2 in the calculator and it does this for you.</p>
{_y26svg}</div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Two strands of</th><th scope="col">Work up roughly like</th><th scope="col">Knitted adult beanie, total</th><th scope="col">Knitted scarf, total</th></tr></thead><tbody>{_y26drows}</tbody></table></div>
<p class="note" style="margin-top:12px">Weight pairs from gather here and Lion Brand, who don't fully agree (fingering doubled is sport for one, DK for the other); the yardage uses the thicker one. Yards are our estimates. If your doubled fabric comes out thinner, you'll need more, so swatch first.</p></div>
<div class="narrow prose"><ul><li><strong>Two balls, one of each strand,</strong> is the simplest way. With only one ball, use the end from the middle and the end from the outside together, or wind it into two equal balls first.</li>
<li><strong>Mixing yarns?</strong> Buy each one for its own strand: half the total each.</li>
<li><strong>Pick the needle or hook for the thicker weight,</strong> then swatch and change size if the fabric is too stiff or too loose.</li></ul>
<h2 id="one-skein">What can I make with one skein of yarn?</h2>
<p>Go by the length on the label, not the weight in grams. A 100 g skein of worsted (about 200 yards) covers a child's hat or a small toy with yarn to spare, and an adult beanie or mittens if you weigh as you go.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">One skein of</th><th scope="col">Fits, with 10% spare</th><th scope="col">Tight: weigh as you go</th></tr></thead><tbody>{_y26srows}</tbody></table></div>
<p class="note" style="margin-top:12px">Knitted, plain stitches, from the same model as the calculator; crochet takes about a quarter more. We lean cautious: Marly Bird puts a worsted hat at about 100 to 150 yards and a basic cowl at 150 to 250. Got several part skeins? The <a href="{href("yarn-yardage-calculator.html")}#stash">stash checker</a> adds them up and lists what they'll make.</p></div></section>'''
YC26_FAQ = [
    ("How much yarn do I need if I hold two strands together?", f"Estimate the project in the thicker weight the two strands make, then double it. Two strands of DK work up roughly like worsted, so a knitted beanie that takes {yc_yd('hat', 4)} yards of worsted needs about {_d26('hat', 3)} yards of DK in total, half for each strand."),
    ("What weight do two strands of worsted yarn make?", "Roughly bulky (5). Lion Brand says a lighter worsted doubled is close to chunky and a heavier one can reach super bulky (6), so make a swatch before you buy for the whole project."),
    ("What can I make with 200 yards of worsted yarn?", "Knitted, a child's hat or a small toy with yarn to spare. An adult beanie, a pair of adult mittens or a small cowl is possible but tight by our cautious estimate, so weigh the yarn as you go. Crochet takes about a quarter more."),
]

def am26():
    d = {}
    # (name, height in, parts, complexity, materials $)
    A = [("Bee", 3, 3, 1.0, 2.5), ("Mushroom", 3, 1, 1.0, 2.5), ("Chick", 4, 4, 1.0, 3.5), ("Octopus, curly legs", 4, 0, 1.3, 3.5), ("Turtle", 5, 6, 1.3, 4.5),
         ("Bunny or cat", 6, 7, 1.3, 5.5), ("Cow", 6, 11, 1.7, 6), ("Teddy bear", 10, 8, 1.3, 11), ("Dinosaur", 10, 12, 1.3, 11)]
    rows = ""; got = {}
    for n, h, p, cx, m in A:
        hr = am_hours(h, 4, cx, p); fast = am_hours(h, 4, cx, p) * 0.75
        got[n] = (hr, pr_base(m, hr), pr_base(m, fast))
        rows += f'<tr><th scope="row">{e(n)}<br><span class="muted">{h} in, {p or "no"} part{"" if p == 1 else "s"} to sew on</span></th><td>{hr:.1f} h</td><td><strong>{_am_r(got[n][1])}</strong></td><td>{_am_r(got[n][2])}</td></tr>'
    T = [("Small", "2 to 4 in", 15, 25, 2.5), ("Medium", "5 to 8 in", 30, 55, 5.5), ("Large", "9 in and up", 60, 120, 11)]
    def fit(p, m): return (p * 0.97 / 1.1 - m) / 15
    trows = "".join(f'<tr><th scope="row">{n}<br><span class="muted">{s}</span></th><td>${a} to ${b}</td><td>{fit(a, m):.1f} to {fit(b, m):.1f} h</td></tr>' for n, s, a, b, m in T)
    d["ANIMALS"] = f'''<section style="padding-top:0"><div class="narrow prose"><h2 id="animals">How much should I charge for a crochet bee, octopus, bunny or cow?</h2>
<p>The animal matters less than its <strong>size and how many parts you sew on</strong>. By our estimate, at $15 an hour, a 3 in bee is about <strong>{_am_r(got["Bee"][1])}</strong>, a 6 in bunny about <strong>{_am_r(got["Bunny or cat"][1])}</strong>, and a 6 in cow about <strong>{_am_r(got["Cow"][1])}</strong> because of its patches, horns and extra pieces.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Toy</th><th scope="col">Hours</th><th scope="col">Price at $15/h</th><th scope="col">If you're speedy</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:12px">Our estimates for worsted yarn, sold directly with no fees, from the same model as the table above. "Speedy" takes 25% less time. Makers vary a lot: one on the Ribblr forum makes a bee in half an hour and works it out at $12, and allows 3 hours and about $45 for a cow. Your own timing beats any table.</p></div></section>'''
    d["MARKET"] = f'''<h2 id="market">What prices work at a craft fair?</h2>
<p>TheCraftMap, a craft fair directory, gave these typical ranges for crochet toys in 2026. The last column turns them round: how long the toy can take if you still want $15 an hour.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Toy</th><th scope="col">Typical fair price</th><th scope="col">Hours that still pay $15/h</th></tr></thead><tbody>{trows}</tbody></table></div>
<p class="note" style="margin-top:12px">Prices are one site's guide, not a rule, and small local markets are often lower (see above). Hours are our working after a 3% card fee, 10% overheads and about $2.50, $5.50 or $11 of materials; your table fee is extra.</p></div>
<div class="narrow prose"><ul><li><strong>Bring a mix.</strong> The same guide suggests 40 to 80 pieces for a one-day fair, about 70% small and medium, with a few big show pieces.</li>
<li><strong>Use one clear sign</strong> with a price for each group, so shy shoppers don't have to ask.</li>
<li><strong>Cover the table first.</strong> The <a href="{href("craft-fair-profit-calculator.html")}">craft fair profit calculator</a> shows how many toys pay for your spot.</li></ul>
<h3 id="price-list">Make a price sign for your table</h3>
<p>Set up a toy in the calculator above, name it here and add it. Change any price, then print the sign. The list stays on this device.</p>
<div class="sheet" id="am-list-box">
<div class="row2"><div class="field"><label for="am-ln">Toy name</label><input type="text" id="am-ln" maxlength="40" placeholder="e.g. Mini bee"></div>
<div class="field"><label for="am-lp">Price</label><input type="number" id="am-lp" min="0" step="1" inputmode="decimal"><span class="note">Filled in from the calculator.</span></div></div>
<div class="btns"><button type="button" class="btn" id="am-ladd">Add to my sign</button> <button type="button" class="btn ghost" id="am-lprint" hidden>Print the sign</button></div>
<p class="note" id="am-lmsg" role="status"></p>
<div id="am-sign" hidden><h4>Handmade crochet toys</h4><ul id="am-llist"></ul></div></div>'''
    d["FAQ"] = [
        ("How much should I sell a crochet bee for?", f"By our estimate a 3 in bee takes about {got['Bee'][0]:.1f} hours and comes to about {_am_r(got['Bee'][1])} at $15 an hour. Makers who can finish one in half an hour can charge less; one on the Ribblr forum works theirs out at $12."),
        ("How many crochet toys should I bring to a craft fair?", "TheCraftMap suggests 40 to 80 pieces for a one-day fair, depending on your prices, with about 70% of them small or medium. Bring fewer if your toys are bigger or dearer, and take orders for the ones that sell out."),
        ("How much should I charge for an amigurumi pattern?", "It depends on how complex it is. One maker on the Ribblr forum saw simple patterns at about $1 to $3 in 2023; designer Linda Skuja's most popular crochet pattern is €9.99 and her simpler ones are about half that (Sellfy). Only sell patterns you designed yourself."),
    ]
    return d
