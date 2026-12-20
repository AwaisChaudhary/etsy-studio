# 20 Dec 2026 RECOVERY run 25: new blocks for /yarn-substitution-calculator (YS25_*) and /how-to-price-a-crochet-blanket (bp25()).
# Executed from build.py just before the yarn substitution page. The blanket blocks are built by bp25(), called after the bp_* model exists.
# All drawings are our own SVG. Sources (read 20 Dec 2026):
# Yarn specs: Yarnspirations Bernat Blanket page (300 g, 201 m / 220 yd, 100% polyester, #6); Ravelry Lion Brand Hometown (solids 142 g, 81 yd / 74 m,
#   acrylic, super bulky); Ravelry Lily Sugar'n Cream Original solids (70.9 g = 120 yd, 100% cotton, worsted); Walmart listings for
#   Caron Simply Soft (170 g, 315 yd), Lion Brand Pound of Love (454 g, 1,020 yd), Red Heart Super Saver (198 g, 364 yd); Lion Brand Wool-Ease (85 g, 197 yd).
# Discontinued yarns: Elizabeth Smith Knits "What if a yarn is discontinued?" (Ravelry pattern ideas -> yarn ideas, yarnsub.com, local yarn shop);
#   Yarnspirations "Why we don't recommend substitute yarns" (no two yarns are an exact match; gauge rarely identical); Hobbii (a stitch or two out is fine).
# Length per 100 g, matches and every price/hour figure are our own working from the page models.
_N5, _G5, _B5, _T5, _C5, _S5 = "#1f2a44", "#e39a14", "#b8326a", "#2f8f8a", "#fbf8f1", "#5b6b94"
def _t5(x, y, t, s=12, a="middle", f=_N5, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

# ---------- yarn substitution: popular yarns ----------
# (name, short label, weight number, weight name, fibre, grams, yards)
YS25_Y = [("Red Heart Super Saver", "Super Saver", 4, "Worsted", "Acrylic", 198, 364),
          ("Caron Simply Soft", "Simply Soft", 4, "Worsted", "Acrylic", 170, 315),
          ("Lion Brand Pound of Love", "Pound of Love", 4, "Worsted", "Acrylic", 454, 1020),
          ("Lion Brand Wool-Ease", "Wool-Ease", 4, "Worsted", "80% acrylic, 20% wool", 85, 197),
          ("Lily Sugar'n Cream", "Sugar'n Cream", 4, "Worsted", "Cotton", 71, 120),
          ("Bernat Blanket", "Bernat Blanket", 6, "Super bulky", "Polyester chenille", 300, 220),
          ("Lion Brand Hometown", "Hometown", 6, "Super bulky", "Acrylic", 142, 81)]
def _ys25_m100(y): return y[6] * 0.9144 / y[5] * 100
def _ys25_close(a, b): return a[2] == b[2] and abs(_ys25_m100(a) - _ys25_m100(b)) / max(_ys25_m100(a), _ys25_m100(b)) <= 0.10
def _ys25_note(y):
    near = [z for z in YS25_Y if z is not y and _ys25_close(y, z)]
    if not near:
        other = [z for z in YS25_Y if z is not y and z[2] == y[2]]
        z = min(other, key=lambda z: abs(_ys25_m100(z) - _ys25_m100(y)))
        d = (_ys25_m100(z) - _ys25_m100(y)) / _ys25_m100(y) * 100
        return f"No close match here. {e(z[1])} has {abs(d):.0f}% {'more' if d > 0 else 'less'} length per 100 g, so swatch first."
    parts = []
    for z in near:
        same = z[4].split()[-1] == y[4].split()[-1] or (z[4] == "Acrylic" and "acrylic" in y[4]) or (y[4] == "Acrylic" and "acrylic" in z[4])
        parts.append(f"{e(z[1])} ({_ys25_m100(z):.0f} m){'' if same else ', different fibre'}")
    return "Close in thickness: " + "; ".join(parts)
_ys25_rows = "".join(f'<tr><td><strong>{e(y[0])}</strong><br><span class="muted">{y[2]} {e(y[3])}, {e(y[4])}</span></td><td>{y[5]} g, {y[6]:,} yd ({y[6] * 0.9144:,.0f} m)</td><td><strong>{_ys25_m100(y):.0f} m</strong> ({y[6] / y[5] * 100:.0f} yd)</td><td>{_ys25_note(y)}</td></tr>' for y in YS25_Y)
def _ys25_svg():
    X0, X1, lo, hi = 40, 540, 40, 230
    def px(v): return X0 + (v - lo) / (hi - lo) * (X1 - X0)
    s = f'<rect x="0" y="0" width="580" height="250" rx="12" fill="{_C5}"/>'
    bands = [(50, 90, "Super bulky range", _S5), (140, 180, "Worsted range", _T5), (180, 230, "DK range", _G5)]
    for a, b, n, c in bands:
        s += f'<rect x="{px(a):.0f}" y="40" width="{px(b) - px(a):.0f}" height="150" fill="{c}" opacity=".13"/>' + _t5(f"{(px(a) + px(b)) / 2:.0f}", 34, n, 11, f=c, w="700")
    s += f'<path d="M{X0} 190H{X1}" stroke="{_N5}" stroke-width="1.5"/>'
    for v in range(50, 231, 30):
        s += f'<path d="M{px(v):.0f} 190v6" stroke="{_N5}"/>' + _t5(f"{px(v):.0f}", 210, v, 11)
    s += _t5(290, 236, "metres per 100 g (more metres = thinner or lighter yarn)", 12, w="700")
    order = sorted(YS25_Y, key=_ys25_m100)
    for i, y in enumerate(order):
        x = px(_ys25_m100(y)); yy = 58 + i * 20
        c = _B5 if y[2] == 6 else _N5
        s += f'<path d="M{x:.0f} {yy + 4}V190" stroke="{c}" stroke-dasharray="2 3" opacity=".5"/><circle cx="{x:.0f}" cy="{yy}" r="5" fill="{c}"/>'
        anchor = "end" if x > 430 else "start"
        s += _t5(f"{x - 8 if anchor == 'end' else x + 8:.0f}", yy + 4, f"{e(y[1])} {_ys25_m100(y):.0f}", 11, a=anchor, f=c)
    return ('<figure class="ts-fig"><svg viewBox="0 0 580 250" style="max-width:640px" role="img" aria-label="Chart of length per 100 grams for seven popular yarns, with the worsted, DK and super bulky ranges shaded">'
            + s + '</svg><figcaption class="note">Our chart from the label numbers in the table. Pound of Love and Wool-Ease are labelled worsted but sit in the DK range by length, so they are lighter worsteds.</figcaption></figure>')
YS25_POP = f'''<h2 id="popular">Popular yarns compared: which ones swap?</h2>
<p>The quickest check is <strong>length per 100 g</strong>. Two yarns with the same weight number and within about 10% of each other are usually close enough to try with a swatch. Here are seven yarns people often want to swap, worked out from their labels:</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Yarn</th><th scope="col">Label</th><th scope="col">Per 100 g</th><th scope="col">Close swaps (same weight, within 10%)</th></tr></thead><tbody>{_ys25_rows}</tbody></table></div>
<p class="note">Label figures from Yarnspirations, Lion Brand, Ravelry and Walmart listings, checked December 2026. Makers change put-ups, so check the label in your hand. Length per 100 g and the matches are our own sums.</p>
{_ys25_svg()}
<ul><li><strong>Red Heart Super Saver and Caron Simply Soft</strong> have almost the same length per 100 g, so stitch counts usually carry over. Simply Soft is the softer, drapier of the two, so it suits garments and baby things; swatch if the pattern relies on stiffness, like a basket.</li>
<li><strong>Lion Brand Pound of Love and Wool-Ease</strong> are lighter worsteds. Swapping either for Super Saver can make the fabric a little thicker, so you may need a smaller piece or a bigger hook.</li>
<li><strong>Sugar'n Cream</strong> is close in thickness to Super Saver, but it's cotton: heavier, no stretch. Fine for dishcloths and bags, not for a stretchy hat.</li>
<li><strong>Bernat Blanket and Hometown</strong> are both super bulky (6), but Hometown has about {(1 - _ys25_m100(YS25_Y[6]) / _ys25_m100(YS25_Y[5])) * 100:.0f}% less length per 100 g and isn't chenille. A chenille blanket pattern worked in Hometown comes out firmer, so swatch and expect to buy by length, not skeins.</li></ul>
<p>Put the two labels into the calculator at the top of the page to get the number of balls.</p>'''

def _ys25_svg2():
    steps = [("1", "Look up the old yarn", "weight, m per 100 g, fibre"), ("2", "Find candidates", "yarn ideas, YarnSub, yarn shop"), ("3", "Compare", "same weight, within 10%"), ("4", "Swatch", "wash, dry, measure")]
    s = f'<rect x="0" y="0" width="580" height="150" rx="12" fill="{_C5}"/>'
    for i, (n, a, b) in enumerate(steps):
        x = 20 + i * 140
        s += f'<rect x="{x}" y="30" width="120" height="90" rx="10" fill="#fff" stroke="{[_N5, _T5, _G5, _B5][i]}" stroke-width="2"/>'
        s += f'<circle cx="{x + 60}" cy="30" r="13" fill="{[_N5, _T5, _G5, _B5][i]}"/>' + _t5(x + 60, 35, n, 13, f="#fff", w="700")
        s += _t5(x + 60, 70, a, 11, w="700") + _t5(x + 60, 92, b.split(", ")[0] + ("," if ", " in b else ""), 11) + _t5(x + 60, 107, ", ".join(b.split(", ")[1:]), 11)
        if i < 3: s += f'<path d="M{x + 122} 75h14" stroke="{_N5}" stroke-width="2"/><path d="M{x + 132} 70l5 5-5 5" fill="none" stroke="{_N5}" stroke-width="2"/>'
    return ('<figure class="ts-fig"><svg viewBox="0 0 580 150" style="max-width:640px" role="img" aria-label="Four steps to replace a discontinued yarn: look up the old yarn, find candidates, compare, swatch">'
            + s + '</svg><figcaption class="note">Our drawing of the four steps.</figcaption></figure>')
YS25_DISC = f'''<h2 id="discontinued">How do I find a substitute for a discontinued yarn?</h2>
<p>Yarns are dropped all the time, and old patterns often name one you can't buy. You don't need the same yarn, just one that behaves the same:</p>
{_ys25_svg2()}
<ol><li><strong>Look up the old yarn.</strong> Ravelry's yarn pages keep the weight, grams, length and fibre of discontinued yarns. Work out its length per 100 g.</li>
<li><strong>Find candidates.</strong> Elizabeth Smith Knits suggests three places: on Ravelry, open the old yarn's pattern ideas, pick a popular pattern and see which other yarns people used for it; search the old yarn on <strong>YarnSub</strong> (yarnsub.com), which lists similar yarns and how they differ; or ask a local yarn shop, who often know newer yarns a database misses.</li>
<li><strong>Compare.</strong> Same weight number, length per 100 g within about 10%, a similar fibre and a similar look (plied, single, fuzzy). Use the <a href="#popular">comparison table</a> above as a model.</li>
<li><strong>Swatch.</strong> Yarnspirations points out that no two yarns are an exact match and gauge is rarely identical, so knit or crochet a square, wash and dry it, and measure. Being a stitch or two out over 4 in is usually fixed by changing the needle or hook.</li></ol>
<p>Then put the old yarn's length per ball and your new yarn's into the calculator to see how many balls to buy. If you only know the old yarn's grams, see <a href="#grams">patterns that only give grams</a>.</p>'''

YS25_FAQ = [
    ("What is a good substitute for Red Heart Super Saver?", f"Caron Simply Soft is the closest of the common acrylic worsteds by length: about {_ys25_m100(YS25_Y[1]):.0f} m per 100 g against Super Saver's {_ys25_m100(YS25_Y[0]):.0f} m. It's softer and drapier, so swatch if the pattern needs a stiff fabric. Buy by total length, not by skeins."),
    ("What can I use instead of Bernat Blanket yarn?", f"Another super bulky (6) yarn, ideally another chenille. Lion Brand Hometown is super bulky but not chenille and has about {(1 - _ys25_m100(YS25_Y[6]) / _ys25_m100(YS25_Y[5])) * 100:.0f}% less length per 100 g, so it makes a firmer fabric. Swatch, then buy by length: a 220 yd ball of Bernat Blanket is almost 3 skeins of Hometown."),
    ("How do I replace a discontinued yarn?", "Look up the old yarn's weight, length per 100 g and fibre on Ravelry, find candidates through Ravelry's yarn ideas, YarnSub or a yarn shop, pick one in the same weight within about 10% length per 100 g, then swatch and check gauge before buying the lot."),
]

# ---------- blanket pricing (needs the bp_* model) ----------
def bp25():
    ids = ("baby", "throw", "twin", "queen")
    krows = "".join(f'<tr><th scope="row">{e(_BPB[i]["name"])}<br><span class="muted">{_BPB[i]["w"]} × {_BPB[i]["l"]} in</span></th><td>{bp_hours(_BPB[i], 4):.0f} h, {_bp_r(bp_price(_BPB[i], 4))}</td><td>{bp_hours(_BPB[i], 4, True):.0f} h, <strong>{_bp_r(bp_price(_BPB[i], 4, knit=True))}</strong></td><td>{_bp_r(bp_price(_BPB[i], 5, knit=True))}</td></tr>' for i in ids)
    kt = bp_price(_bpt, 4, knit=True)
    d = {}
    d["KNIT"] = f'''<h2 id="knit">How much should I charge for a knitted blanket?</h2>
<p>Use the same formula, but expect more hours: knitting a plain blanket usually takes longer than crocheting it, and our model allows <strong>twice the hours</strong>. Knitting uses a little less yarn than crochet, which barely dents the price, because time is most of it. By our estimate a worsted knitted throw comes to about <strong>{_bp_r(kt)}</strong> at $15 an hour.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Blanket</th><th scope="col">Crochet, worsted</th><th scope="col">Knit, worsted</th><th scope="col">Knit, bulky (5)</th></tr></thead><tbody>{krows}</tbody></table></div>
<p class="note" style="margin-top:12px">Our estimates at $15 an hour, before selling fees, from the same model as the price table above. Pick "Knitting" in the calculator to price your own; machine-knitted blankets take far less time, so use your real hours.</p></div>
<div class="narrow prose">'''
    d["FRIENDS"] = f'''<h2 id="friends">What should I charge friends and family?</h2>
<p>There's no rule, but decide before they ask, so you're not pricing on the spot. Four ways makers handle it:</p>
<ul><li><strong>Yarn plus a lower hourly rate.</strong> For a throw, yarn plus $5 an hour is still about {_bp_r(bp_mat(_bpt, 4) + bp_hours(_bpt, 4) * 5)}: tell them the full price is about {_bp_r(bp_price(_bpt, 4))} so they see the gift in it.</li>
<li><strong>They buy the yarn.</strong> They pick and pay for the yarn, you give your time. Simple, and they choose the colours.</li>
<li><strong>A smaller blanket.</strong> A baby or lap blanket at a fair price instead of a throw at a cut price.</li>
<li><strong>Make it a gift.</strong> If you'd rather not charge, say so, and only take on what you can finish without resenting it.</li></ul>
<p>Whatever you pick, agree the size, colours and date in writing, as you would with a customer.</p>'''
    d["QUOTE"] = f'''<h2 id="quote">How do I write a quote for a custom blanket?</h2>
<p>Fill in <strong>Hours a week you can give it</strong> in the calculator and it writes a short quote you can copy: the price, a deposit, the balance and a finish date with a spare week built in. A good quote also says:</p>
<ul><li><strong>Size, yarn and colours</strong>, so there's no argument later about what was ordered.</li>
<li><strong>The deposit</strong>, paid before you buy the yarn. Our quote asks for half, and never less than the yarn cost, so a cancelled order doesn't leave you out of pocket.</li>
<li><strong>The finish date</strong>, with some slack. Count only the hours you can really give it each week.</li>
<li><strong>Changes</strong>: a different size or colour after you start is new work, quoted separately.</li>
<li><strong>Care</strong>: how to wash it, from the yarn label.</li></ul>'''
    d["FAQ"] = [
        ("How much should I charge for a knitted blanket?", f"More than a crocheted one, because knitting usually takes longer; our model allows twice the hours. By our estimate a worsted knitted throw comes to about {_bp_r(kt)} at $15 an hour before fees. Bulky yarn brings the hours down."),
        ("How much should I charge family for a crochet blanket?", "Many makers charge the yarn plus a lower hourly rate, or ask family to buy the yarn and give their time. Decide before you're asked, tell them the full price so they see the gift, and agree size, colours and date."),
        ("Should I take a deposit for a custom blanket?", "Yes. Take at least the yarn cost before you buy anything; many makers ask for half the price up front and the rest when it's finished. The calculator's quote works this out for you."),
    ]
    return d
