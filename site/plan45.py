# ---------------- 5 Dec 2026 run 47: HOW TO KNIT SOCKS (cuff-down sock pattern writer) + HOW TO CROCHET A BAG (tote bag writer) ----------------
# Executed from build.py after plan44.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27 from plan27,
# SK / sk_mid from build.py = the Craft Yarn Council foot sizes used on /sock-size-chart).
# Quality rules (DEMAND.md 30 Nov): 2 new pages on 5 Dec (cap 3), plus an improvement (embroider a name on a stocking, plan22.py).
# Demand: AG1 'how to knit socks for beginners step by step' (SERP 5 Dec: eHow, Nimble Needles, LoveCrafts sock knitting, B.Hooked first socks,
# HGTV socks 101, Sockclub, Skillshare x3, Ravelry Super Simple Beginners Socks / Basic Sock Recipe / Let the Yarn Shine). Fixed-size patterns or
# videos; none writes every count (cuff, flap, heel turn, gusset, toe) for YOUR foot and gauge.
# AG2 'how to crochet a bag for beginners tote' (SERP 5 Dec: Mary Maxim guide, Make and Do Crew beginner tote + Suzette + Audrey, Jo to the World,
# Viv Crochets, Daisy Cottage Designs, Hands That Bless, Yarnspirations Bernat market bag, Ribblr, Ravelry x3, AllFreeCrochet). All fixed sizes.
# Construction is standard (cuff-down heel-flap sock with round heel; rectangle-base tote worked up in rounds). Gauges, yarn and time are estimates.
# JS in assets/app.js (skn-*, ctb-*).

_SKC, _SKC2 = "#d9e6ea", "#3f7f8c"
_SOCK = "M90 20 H150 V108 L232 112 Q262 116 262 138 Q262 160 232 162 L104 162 Q78 160 80 136 Q82 118 90 104 Z"
_SOCK_PARTS = {
    1: ("M90 20 H150 V104 H90 Z", "cuff and leg: knit in the round"),
    2: ("M90 92 H122 V146 Q100 156 84 142 Q80 118 90 104 Z", "heel flap on half the stitches"),
    3: ("M84 128 Q92 158 120 160 L122 140 Q100 146 84 128 Z", "turn the heel: a little cup"),
    4: ("M122 104 L150 108 L176 112 L122 146 Z", "gusset: pick up, then decrease"),
    5: ("M222 112 Q262 116 262 138 Q262 160 222 162 Z", "wedge toe: 4 decreases a round"),
}


def _skn_svg(step, label):
    if step == 6:
        s = (f'<path d="M40 70 H240" stroke="{_WOOD}" stroke-width="6" stroke-linecap="round"/><path d="M40 120 H240" stroke="{_WOOD}" stroke-width="6" stroke-linecap="round"/>'
             + "".join(f'<ellipse cx="{70 + i * 30}" cy="70" rx="10" ry="12" fill="none" stroke="{_SKC2}" stroke-width="5"/><ellipse cx="{70 + i * 30}" cy="120" rx="10" ry="12" fill="none" stroke="{_SKC2}" stroke-width="5"/>' for i in range(6))
             + f'<path d="M70 120 Q78 95 70 70 Q85 58 100 70 Q92 95 100 120 Q115 132 130 120 Q122 95 130 70" fill="none" stroke="{_BERRY}" stroke-width="3"/>'
             + f'<text x="140" y="164" {_T12} text-anchor="middle">Kitchener stitch: the yarn copies a row</text><text x="140" y="180" {_T12} text-anchor="middle">of knitting between the two needles</text>')
        return _svg12(s, label)
    d, t = _SOCK_PARTS[step]
    s = f'<path d="{_SOCK}" fill="{_SKC}" stroke="{_INK}" stroke-width="2"/>'
    if step == 1:
        s += "".join(f'<path d="M{94 + i * 7} 22 V40" stroke="{_SKC2}" stroke-width="3"/>' for i in range(8))
    s += f'<path d="{d}" fill="{_BERRY}" fill-opacity=".75" stroke="{_INK}" stroke-width="2"/>'
    s += f'<text x="140" y="188" {_T12} text-anchor="middle">{t}</text>'
    return _svg12(s, label)


SKN_STEPS = [(1, "1. Cuff and leg", "Cast on loosely, join in the round and work rib for the cuff, then knit every round until the leg is as tall as you want."),
             (2, "2. Heel flap", "Work back and forth on half the stitches only, slipping the first stitch of every row. The slipped edge makes loops you pick up later."),
             (3, "3. Turn the heel", "Short rows with a decrease at each end of the middle section make a small cup that sits under the heel. The writer gives every row."),
             (4, "4. Gusset", "Pick up stitches along both sides of the flap, then decrease 2 stitches every other round until you're back to the cast-on count."),
             (5, "5. Foot and toe", "Knit the foot straight until it's a toe-length short of the foot, then decrease 4 stitches a round to shape a wedge toe."),
             (6, "6. Graft the toe", "Put the last stitches on two needles, top and bottom, and join them with Kitchener stitch so the toe has no seam ridge.")]

skn_opts = "".join(f'<option value="{x["id"]}" data-c="{x["circ"]:g}" data-l="{sk_mid(x):g}" data-g="{x["leg"]:g}"{" selected" if x["id"] == "women-m" else ""}>{e(x["name"])} ({e(x["shoe"])})</option>' for x in SK) + '<option value="m">My own foot measurements</option>'


def _skn_co(c, spi): return max(16, int(c * 0.9 * spi / 4 + 0.5) * 4)


def _skn_row(x):
    n1, n2 = _skn_co(x["circ"], 8), _skn_co(x["circ"], 5.5)
    return (f'<tr><td><strong>{e(x["name"])}</strong><br><span class="muted">{e(x["shoe"])}</span></td><td>{x["circ"]:g} in<br><span class="muted">{round(x["circ"] * 2.54, 1):g} cm</span></td>'
            f'<td>{n1}</td><td>{n1 // 2}</td><td>{n2}</td><td>{n2 // 2}</td></tr>')


skn_rows = "".join(_skn_row(x) for x in SK)
_skw = next(x for x in SK if x["id"] == "women-m")

skn = top("How to knit socks for beginners (pattern for any size)", "Your first pair of cuff-down socks, step by step: cuff, leg, heel flap, heel turn, gusset, foot and toe. Pick a shoe size and yarn and the writer gives every stitch count and row for your foot and gauge, with the yarn and time.", "How to knit socks") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to knit socks, <strong>cast on about 10% fewer stitches than the foot measures around</strong> ({_skn_co(_skw["circ"], 8)} stitches for a women's medium in fingering yarn), join in the round and knit a ribbed cuff and the leg. Work a <strong>heel flap</strong> back and forth on half the stitches, <strong>turn the heel</strong> with short rows, <strong>pick up stitches</strong> along the flap and decrease the gusset back to the cast-on count. Knit the foot until it's about <strong>2 in (5 cm) shorter than the foot</strong>, decrease for the toe and <strong>graft it closed</strong>. A first pair in DK yarn is quicker and easier to see than fingering.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Sock pattern writer</h3>
<div class="row2"><div class="field"><label for="skn-z">Size</label><select id="skn-z">{skn_opts}</select></div>
<div class="field" id="skn-own" hidden><label for="skn-c">Foot around x heel to toe (in)</label><div class="row2"><input type="number" id="skn-c" value="8" min="4" max="12" step="0.25" inputmode="decimal" aria-label="Foot circumference in inches"><input type="number" id="skn-l" value="9.5" min="3" max="13" step="0.25" inputmode="decimal" aria-label="Foot length heel to toe in inches"></div></div></div>
<div class="row2"><div class="field"><label for="skn-y">Yarn</label><select id="skn-y"><option value="dk">DK (3): easiest first socks, thicker</option><option value="sp">Sport (2)</option><option value="fp" selected>Fingering / sock yarn (1): classic socks</option></select></div>
<div class="field"><label for="skn-g">Your swatch: stitches per 4 in (optional)</label><input type="number" id="skn-g" placeholder="leave blank for a typical gauge" min="14" max="44" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="skn-h">Leg</label><select id="skn-h"><option value="a">Ankle sock</option><option value="c" selected>Crew (standard)</option><option value="t">Tall / boot sock</option></select></div>
<div class="field"><label for="skn-r">Cuff</label><select id="skn-r"><option value="1">1x1 rib (k1, p1)</option><option value="2" selected>2x2 rib (k2, p2)</option></select></div></div>
<div class="row2"><div class="field"><label for="skn-hf">Heel flap</label><select id="skn-hf"><option value="s" selected>Slip-stitch heel (hard-wearing)</option><option value="p">Plain stockinette heel</option></select></div>
<div class="field"><label for="skn-u">Show lengths in</label><select id="skn-u"><option value="in" selected>Inches (with cm)</option><option value="cm">Centimetres (with inches)</option></select></div></div>
</div><div class="result" aria-live="polite" id="skn-out" data-rc="{href("row-counter.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to knit socks, step by step</h2>
<div class="gq-figs">{_cards27(_skn_svg, SKN_STEPS)}</div>
<h2>What you need for your first socks</h2>
<ul><li><strong>Yarn:</strong> for the very first pair, a smooth, light-coloured <strong>DK</strong> yarn is easiest: the stitches are bigger and easier to count, and the sock is done in about half the time. Classic socks use <strong>fingering or "sock" yarn</strong>, usually wool with 20 to 25% nylon so the heels and toes last. Avoid 100% cotton or very fuzzy yarn for socks: cotton has no stretch and fuzz hides your stitches.</li>
<li><strong>Needles:</strong> about 2.25 to 2.5 mm (US 1 to 1.5) for fingering, 2.75 to 3.25 mm (US 2 to 3) for sport and 3.25 to 3.75 mm (US 3 to 5) for DK. Socks are knitted firmly, so these are smaller than the yarn label suggests. Use double-pointed needles (a set of 4 or 5), one long circular for <a href="{href("how-to-knit-in-the-round.html")}">magic loop</a> (80 cm / 32 in or longer), or two short circulars: the pattern works the same on all of them.</li>
<li><strong>Also:</strong> a tapestry needle for grafting, 2 stitch markers, a tape measure and a <a href="{href("row-counter.html")}">row counter</a> for the heel.</li></ul>
<p>You need to know how to <a href="{href("how-to-cast-on-knitting.html")}">cast on</a>, <a href="{href("how-to-knit-and-purl.html")}">knit and purl</a>, <a href="{href("how-to-knit-in-the-round.html")}">join in the round</a>, k2tog and ssk (see <a href="{href("how-to-decrease-knitting.html")}">how to decrease in knitting</a>) and <a href="{href("how-to-pick-up-stitches-knitting.html")}">pick up stitches</a>. If you've knitted a <a href="{href("how-to-knit-a-hat.html")}">hat in the round</a>, you're ready.</p>
<h2>The parts of a sock</h2>
<p>A cuff-down sock is a tube with a corner in it. The <strong>cuff</strong> is ribbed so it grips the leg. The <strong>leg</strong> is plain knitting. At the heel, half the stitches are worked back and forth to make the <strong>heel flap</strong>, the part that covers the back of your heel. <strong>Turning the heel</strong> makes a small cup under it with short rows. Then you pick up stitches down both sides of the flap: that makes the sock wider again, and those extra stitches are decreased away over the <strong>gusset</strong>, the triangles you see on each side of the instep. The <strong>foot</strong> is a tube again, and the <strong>toe</strong> is shaped with decreases on both sides and grafted shut.</p>
<h2 id="size-chart">Sock stitch counts by size</h2>
<p>Socks are knitted about 10% smaller around than the foot so they stretch to fit and don't wrinkle. These counts use that ease, rounded to a multiple of 4 so both 1x1 and 2x2 rib fit and the heel flap is exactly half.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Size</th><th>Foot around</th><th>Cast on, fingering (8 sts/in)</th><th>Heel flap sts</th><th>Cast on, DK (5.5 sts/in)</th><th>Heel flap sts</th></tr></thead><tbody>{skn_rows}</tbody></table></div>
<p>Foot sizes are the Craft Yarn Council foot measurements on our <a href="{href("sock-size-chart.html")}">sock size chart</a>, which also has the leg heights and yarn per pair. Your own gauge matters more than the size label: a quarter stitch per inch changes a women's sock by about 2 stitches, so knit a swatch in the round and type your count into the writer.</p>
<h2>Turning the heel, explained</h2>
<p>The heel turn looks scary in a pattern, but it's just short rows. You knit across a bit more than half the heel stitches, decrease, knit one more and <strong>turn the work</strong> with stitches still unworked. On the way back you purl a few, decrease, purl one and turn again. Each time you get back to the gap you left last time, the decrease closes it and takes one stitch from beyond it, so the middle section grows by one stitch a row while the edges are used up. When nothing is left at the sides, the heel is turned. Two things help: <strong>the gap is easy to see</strong> (the decrease always uses the stitch either side of it), and <strong>your stitch count at the end is fixed</strong>: the writer tells you how many to expect, so count them before you go on.</p>
<h2>Picking up the gusset without holes</h2>
<p>The slipped first stitch of every flap row makes a neat chain of loops along each side: one loop for every two rows. Pick up and knit into each loop, then pick up one more stitch in the corner between the flap and the instep, where holes like to appear. Knit the picked-up stitches through the back loop on the next round to twist them closed. If you still see a little hole, sew it shut with the tail when you weave in ends.</p>
<h2>How to graft the toe (Kitchener stitch)</h2>
<p>Put the top and bottom toe stitches on two parallel needles, the tail coming from the back needle, and thread it on a tapestry needle. Set-up: go through the first front stitch as if to purl, then the first back stitch as if to knit, leaving both on. Then repeat these four moves: <strong>front stitch knitwise and slip it off; next front stitch purlwise and leave it; back stitch purlwise and slip it off; next back stitch knitwise and leave it</strong>. Saying "knit off, purl on; purl off, knit on" as you go keeps you on track. Snug the yarn every few stitches to the size of the knitting around it, then weave in the end inside the toe.</p>
<h2>First-sock tips</h2>
<ul><li><strong>Cast on loosely.</strong> A tight cuff won't go over the heel. Use a long-tail cast on over two needles held together, or a stretchy cast on.</li>
<li><strong>Ladders</strong> (loose columns where needles meet) go away if you pull the first two stitches on each needle snugly, or move the needle gaps a couple of stitches every few rounds.</li>
<li><strong>Try it on</strong> at the gusset and again in the foot. Stop the foot when it reaches the base of your little toe for an adult (the writer gives the measurement).</li>
<li><strong>Write down</strong> your leg and foot round counts, so sock two matches. Knitting both at once on one long circular avoids "second sock syndrome".</li>
<li><strong>Socks for someone else?</strong> Use their shoe size from the chart, or measure a pair of their socks laid flat (double the width for the foot around).</li></ul>
<h2>Gifts and sets</h2>
<p>Hand-knitted socks are a classic gift. Check you'll finish them in time with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>, or pick a quicker make: <a href="{href("how-to-knit-slippers.html")}">flat knitted slippers</a> take an evening, and a <a href="{href("how-to-knit-a-hat.html")}">matching hat</a> uses the same in-the-round skills. Selling hand-knits? <a href="{href("how-to-price-crochet-items.html")}">How to price handmade items</a> works for knitting too.</p>
<p class="note">Pattern, writer and drawings are our own. The method (cuff-down sock with a heel flap, round heel, picked-up gusset and wedge toe, grafted with Kitchener stitch) is the standard beginner construction, checked against LoveCrafts, Nimble Needles, B.Hooked, HGTV and Knitty sock tutorials (5 Dec 2026). Foot sizes are from the Craft Yarn Council; needle sizes are a little under the CYC yarn weight ranges for a firm sock fabric. Gauges, yarn and time are estimates, so try the sock on as you go.</p>
</div></div></section>'''
skn_faq = [
    ("Is knitting socks hard for beginners?", "Not if you can already knit in the round. A sock is a tube with a heel and a toe; the only new skills are the heel turn (short rows), picking up stitches and grafting the toe. Start with DK yarn: it's bigger, quicker and easier to see."),
    ("How many stitches do I cast on for socks?", f"About 10% fewer than the foot measures around times your stitches per inch, rounded to a multiple of 4. A women's medium foot (8 in around) in fingering yarn at 8 stitches per inch needs {_skn_co(_skw['circ'], 8)} stitches; in DK at 5.5 stitches per inch, {_skn_co(_skw['circ'], 5.5)}."),
    ("What needles are best for knitting socks?", "Any of double-pointed needles, one long circular for magic loop, or two circulars. About 2.25 to 2.5 mm (US 1 to 1.5) for fingering yarn and 3.25 to 3.75 mm (US 3 to 5) for DK. Pick whichever feels comfortable; the pattern doesn't change."),
    ("How long is a heel flap?", "Work it on half the stitches for about as many rows as it has stitches, so it's roughly square. A 56-stitch sock has a 28-stitch flap of 28 rows, which makes 14 loops along each side to pick up."),
    ("When do I start the toe of a sock?", "When the foot measures the toe length (about 1.5 to 2 in for adults) less than the whole foot, plus about a quarter inch for a snug fit. For most adults that's when the sock reaches the base of the little toe."),
    ("How much yarn do I need for socks?", "A pair of adult crew socks takes roughly 350 to 450 yards of fingering yarn (one 100 g skein) or 250 to 330 yards of DK, by our estimates. Tall socks and large men's sizes need more."),
    ("How long does it take to knit a pair of socks?", "A first pair in fingering yarn often takes 15 to 30 hours; in DK about half that. The writer estimates the time for your size and yarn."),
]
exec((ROOT / "rec60.py").read_text())  # 28 Dec run 60: heels, toe-up, sock yarn, problems
SHOP_FOR["how-to-knit-socks.html"] = ["2027-crochet-knitting-planner", "yarn-stash-tracker", "crochet-knitting-pricing-calculator", "christmas-gift-planner-budget"]
page("how-to-knit-socks.html", "How to Knit Socks for Beginners: Step by Step, Any Size",
     "How to knit socks for beginners: cuff, heel flap, heel turn, gusset and toe drawn step by step, with a free sock pattern writer for any foot, yarn and gauge.",
     skn, skn_faq, "How to knit socks", app_name="Sock pattern writer")


# ======== HOW TO CROCHET A BAG (tote bag pattern writer) ========
_CTB, _CTB2 = "#e8c9a0", "#a8743c"


def _ctb_svg(step, label):
    rows = lambda x, y, w, h, n, c=_CTB2: "".join(f'<path d="M{x + 3} {y + h - (i + 1) * h / (n + 1):.1f} h{w - 6}" stroke="{c}" stroke-width="2"/>' for i in range(n))
    if step == 1:
        s = (f'<rect x="50" y="70" width="180" height="60" rx="3" fill="{_CTB}" stroke="{_INK}" stroke-width="2"/>' + rows(50, 70, 180, 60, 5)
             + f'<path d="M50 136 h180" stroke="{_BERRY}" stroke-width="4" stroke-dasharray="6 3"/><text x="140" y="156" {_T12} text-anchor="middle">chain = the bag width</text>'
             + f'<text x="140" y="56" {_T12} text-anchor="middle">rows of sc = the base depth</text>')
    elif step == 2:
        s = (f'<rect x="60" y="66" width="160" height="56" rx="3" fill="{_CTB}" stroke="{_INK}" stroke-width="2"/>' + rows(60, 66, 160, 56, 4)
             + f'<rect x="52" y="58" width="176" height="72" rx="6" fill="none" stroke="{_BERRY}" stroke-width="5" stroke-dasharray="3 4"/>'
             + "".join(f'<circle cx="{cx}" cy="{cy}" r="5" fill="{_GOLD}" stroke="{_INK}"/>' for cx, cy in ((52, 58), (228, 58), (52, 130), (228, 130)))
             + f'<text x="140" y="160" {_T12} text-anchor="middle">one round of sc all the way around,</text><text x="140" y="176" {_T12} text-anchor="middle">markers on the 4 corners</text>')
    elif step == 3:
        s = (f'<path d="M60 160 L220 160 L240 140 L240 40 L80 40 L60 60 Z" fill="{_CTB}" stroke="{_INK}" stroke-width="2"/><path d="M60 60 H220 V160 M220 60 L240 40" fill="none" stroke="{_INK}" stroke-width="2"/>'
             + rows(60, 60, 160, 100, 9) + f'<text x="140" y="188" {_T12} text-anchor="middle">sides: rounds straight up, no increases</text>')
    elif step == 4:
        s = (f'<rect x="60" y="40" width="160" height="130" rx="4" fill="{_CTB}" stroke="{_INK}" stroke-width="2"/>' + rows(60, 70, 160, 100, 9)
             + f'<path d="M60 70 H220" stroke="{_INK}" stroke-width="1"/><rect x="110" y="50" width="60" height="12" rx="6" fill="#f6f1e6" stroke="{_BERRY}" stroke-width="3"/>'
             + f'<text x="140" y="190" {_T12} text-anchor="middle">firm sc rim with a handle slot</text>')
    elif step == 5:
        s = (f'<rect x="60" y="70" width="160" height="110" rx="4" fill="{_CTB}" stroke="{_INK}" stroke-width="2"/>' + rows(60, 90, 160, 90, 7)
             + f'<path d="M95 78 Q95 14 140 14 Q185 14 185 78" fill="none" stroke="{_INK}" stroke-width="11" stroke-linecap="round"/><path d="M95 78 Q95 14 140 14 Q185 14 185 78" fill="none" stroke="{_BERRY}" stroke-width="8" stroke-linecap="round"/>'
             + f'<rect x="88" y="74" width="14" height="14" fill="none" stroke="{_GOLD}" stroke-width="2"/><rect x="178" y="74" width="14" height="14" fill="none" stroke="{_GOLD}" stroke-width="2"/>'
             + f'<text x="140" y="196" {_T12} text-anchor="middle">straps sewn inside with a box stitch</text>')
    else:
        s = (f'<path d="M70 60 L210 60 L220 170 L60 170 Z" fill="{_CTB}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M{80 + (i % 7) * 20} {74 + (i // 7) * 18} l6 6 l6 -6" fill="none" stroke="{_CTB2}" stroke-width="2"/>' for i in range(35))
             + f'<path d="M100 60 Q100 20 140 20 Q180 20 180 60" fill="none" stroke="{_CTB2}" stroke-width="7"/>'
             + f'<text x="140" y="192" {_T12} text-anchor="middle">mesh sides stretch into a market bag</text>')
    return _svg12(s, label)


CTB_STEPS = [(1, "1. Chain and base", "Chain the width of the bag and work rows of single crochet until the base is as deep as you want. A flat base helps the bag stand up."),
             (2, "2. Round the base", "Turn the corner and single crochet all the way around the four edges. Mark each corner so the sides stay straight."),
             (3, "3. Work the sides up", "Crochet round after round on the same number of stitches. No increases, so the sides go straight up like a box."),
             (4, "4. Rim and handles", "Finish with a band of firm single crochet. For built-in handles, chain over a gap of skipped stitches, then crochet into the chains."),
             (5, "5. Or add straps", "Crochet strips for shoulder straps or a long crossbody strap and sew them inside the rim with a square of stitches."),
             (6, "6. Market bag option", "Open mesh sides (double crochet and chain spaces) stretch to hold lots and use far less yarn.")]

CTB_SIZES = [("9x9x2", "Mini tote (9 x 9 in, 2 in base)"), ("13x14x3", "Everyday tote (13 x 14 in, 3 in base)"), ("15x15x4", "Large tote / book bag (15 x 15 in, 4 in base)"),
             ("18x15x5", "Beach bag (18 x 15 in, 5 in base)")]
ctb_opts = "".join(f'<option value="{v}"{" selected" if v == "13x14x3" else ""}>{e(n)}</option>' for v, n in CTB_SIZES) + '<option value="m">My own size</option>'


def _ctb_row(v, n):
    W, H, D = (float(x) for x in v.split("x"))
    spi = 4.0
    ws, ds = 2 * round(W * spi / 2), round(D * spi)
    area = W * D + 2 * (W + D) * H
    yd = area * 0.95 * 1.1 + 2 * 22 * 1.1 * 0.95
    return (f'<tr><td><strong>{e(n.split(" (")[0])}</strong></td><td>{W:g} x {H:g} in<br><span class="muted">{round(W * 2.54):g} x {round(H * 2.54):g} cm</span></td><td>{D:g} in</td>'
            f'<td>ch {ws + 1}</td><td>{2 * (ws + ds)}</td><td>{round(yd * 0.85 / 10) * 10:.0f} to {round(yd * 1.15 / 10) * 10:.0f} yd</td><td>{round(yd * 0.6 * 0.85 / 10) * 10:.0f} to {round(yd * 0.6 * 1.15 / 10) * 10:.0f} yd</td></tr>')


ctb_rows = "".join(_ctb_row(v, n) for v, n in CTB_SIZES)

ctb = top("How to crochet a bag: easy tote bag pattern (any size)", "A sturdy crochet tote for beginners: a flat base, straight sides worked in rounds, a firm rim and handles or straps. Pick a size, yarn and stitch and the writer gives the chain, every round, the straps and the yarn.", "How to crochet a bag") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet a tote bag, <strong>chain the width of the bag</strong> and work rows of single crochet until the base is 2 to 5 in deep. Then <strong>single crochet all the way around the base</strong>, marking the corners, and <strong>work the sides in rounds without increasing</strong> until the bag is nearly tall enough. Finish with <strong>a few rounds of firm single crochet</strong>, leaving a gap with chains for built-in handles, or sew on <strong>crocheted straps</strong>. An everyday 13 x 14 in tote in worsted cotton takes about <strong>470 to 640 yards</strong> in single crochet with two straps, or about 280 to 380 yards with mesh sides.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet tote bag pattern writer</h3>
<div class="row2"><div class="field"><label for="ctb-z">Bag size</label><select id="ctb-z">{ctb_opts}</select></div>
<div class="field" id="ctb-own" hidden><label for="ctb-w">Width x height x base depth (in)</label><div class="row2"><input type="number" id="ctb-w" value="12" min="5" max="24" step="0.5" inputmode="decimal" aria-label="Bag width in inches"><input type="number" id="ctb-h" value="12" min="4" max="22" step="0.5" inputmode="decimal" aria-label="Bag height in inches"><input type="number" id="ctb-d" value="3" min="1" max="8" step="0.5" inputmode="decimal" aria-label="Base depth in inches"></div></div></div>
<div class="row2"><div class="field"><label for="ctb-y">Yarn</label><select id="ctb-y"><option value="w" selected>Worsted cotton (4): classic tote</option><option value="k">DK cotton (3): lighter, neater</option><option value="c">Chunky (5): quick</option><option value="t">T-shirt yarn or cotton cord: very sturdy</option></select></div>
<div class="field"><label for="ctb-s">Stitch for the sides</label><select id="ctb-s"><option value="sc" selected>Single crochet: dense, holds its shape</option><option value="hdc">Half double crochet: quicker</option><option value="moss">Moss stitch (sc, ch 1): pretty and firm</option><option value="mesh">Mesh (dc, ch 1): stretchy market bag</option></select></div></div>
<div class="row2"><div class="field"><label for="ctb-x">Handles</label><select id="ctb-x"><option value="cut">Built-in handle slots (no sewing)</option><option value="sh" selected>Two shoulder straps (22 in)</option><option value="hd">Two short hand straps (13 in)</option><option value="xb">One long crossbody strap (48 in)</option></select></div>
<div class="field"><label for="ctb-t">Terms</label><select id="ctb-t"><option value="us" selected>US terms (sc, hdc, dc)</option><option value="uk">UK terms (dc, htr, tr)</option></select></div></div>
<div class="row2"><div class="field"><label for="ctb-g">Your swatch: sc per 4 in (optional)</label><input type="number" id="ctb-g" placeholder="leave blank for a typical firm gauge" min="5" max="28" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="ctb-u">Show lengths in</label><select id="ctb-u"><option value="in" selected>Inches (with cm)</option><option value="cm">Centimetres (with inches)</option></select></div></div>
</div><div class="result" aria-live="polite" id="ctb-out" data-rc="{href("row-counter.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a tote bag, step by step</h2>
<div class="gq-figs">{_cards27(_ctb_svg, CTB_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> cotton or a cotton blend is the usual choice for bags: it's strong, doesn't fuzz and washes well. Acrylic works but stretches more. T-shirt yarn and cotton cord make a very firm bag that stands up on its own. Wool is too stretchy and pills where the bag rubs your side.</li>
<li><strong>Hook:</strong> a size or so smaller than the yarn label says, so the fabric is dense and the bag doesn't sag: about 4.5 mm (US 7) for worsted cotton, 3.5 mm (US E-4) for DK, 6 mm (US J-10) for chunky and 8 to 10 mm for T-shirt yarn.</li>
<li><strong>Also:</strong> 4 stitch markers for the corners, a tapestry needle, and fabric for a lining if you want one.</li></ul>
<p>You need the <a href="{href("basic-crochet-stitches.html")}">chain, single crochet and slip stitch</a>; the mesh and moss options also use double crochet and chain spaces. If you've made a <a href="{href("how-to-crochet-a-dishcloth.html")}">dishcloth</a> or a <a href="{href("crochet-basket-pattern.html")}">basket</a>, a tote is the natural next step.</p>
<h2 id="size-chart">Crochet bag sizes and yarn</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Bag</th><th>Width x height</th><th>Base depth</th><th>Starting chain (worsted cotton)</th><th>Stitches around</th><th>Yarn, single crochet + 2 straps</th><th>Yarn, mesh sides</th></tr></thead><tbody>{ctb_rows}</tbody></table></div>
<p>Counts assume firm single crochet in worsted cotton at 16 stitches per 4 in. Yarn amounts are our estimates, including two 22 in straps; buy an extra ball, since running out on a cotton dye lot is common. Most worsted cotton comes in balls of about 95 to 120 yd (50 to 70 g), so an everyday tote in single crochet takes 5 or 6 balls.</p>
<h2>Which stitch for a crochet bag?</h2>
<p><strong>Single crochet</strong> makes the strongest, least stretchy fabric, so it suits bags that carry books, laptops or shopping. <strong>Half double crochet</strong> is about a third quicker with a little more give. <strong>Moss stitch</strong> (also called linen or granite stitch: single crochet and chain 1, working into the chain spaces) looks woven, lies flat and is still firm. <strong>Mesh</strong> is the classic market or beach bag: very stretchy, quick and light, but small things fall through, so pair it with a single crochet base and rim. Whatever the sides, the writer always uses single crochet for the base and rim: those are the parts that take the weight.</p>
<h2>Making a bag that doesn't stretch</h2>
<ul><li><strong>Crochet tightly.</strong> Use the smaller hook and check your swatch: if you can see daylight through single crochet, go down a hook size.</li>
<li><strong>Make straps shorter.</strong> Cotton straps stretch with weight, so the writer makes them about 10% shorter than the length you want.</li>
<li><strong>Sew straps inside the rim,</strong> overlapping it by about an inch, with a box (a square with an X) of backstitch through both layers, rather than one line of stitches.</li>
<li><strong>Add a lining</strong> for heavy loads: a simple fabric bag the same size, slip-stitched inside the rim, stops the sides growing. A piece of plastic canvas or card under a fabric base keeps the bottom flat.</li>
<li><strong>Turn your rounds</strong> (chain 1, turn, work back) if your single crochet sides start to twist; joined rounds that always face the same way lean slightly.</li></ul>
<h2>Joining rounds neatly</h2>
<p>The writer has you join each round with a slip stitch to the first stitch and chain 1 to start the next (the chain doesn't count as a stitch). Put a marker in the first stitch of each round so you can find it, and move it up as you go. Count your stitches every few rounds: if the number grows or shrinks, the sides will flare or pull in. For neat corners, check the corner markers line up one above the other.</p>
<h2>Ideas, gifts and selling</h2>
<p>A tote is a useful gift, and it's one of the most popular handmade items at craft fairs. Make a mini tote as a gift bag, a library bag for a child, or a mesh market bag for the shops. Add a <a href="{href("how-to-crochet-a-heart.html")}">crochet heart</a> or <a href="{href("crochet-bow-pattern.html")}">bow</a> to the front, or <a href="{href("how-to-change-colors-in-crochet.html")}">change colours</a> for stripes. To sell them, work out a fair price from your yarn and hours with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>, and see how long one takes with the <a href="{href("crochet-time-estimator.html")}">crochet time calculator</a>.</p>
<p class="note">Pattern, writer and drawings are our own. The construction (flat single crochet base, one round around it, straight sides in rounds, a firm rim with handle slots or sewn straps) is a standard beginner method, checked against tote and market bag tutorials from Mary Maxim, Make and Do Crew, Jo to the World, Daisy Cottage Designs and Yarnspirations (5 Dec 2026). Hook sizes follow the Craft Yarn Council yarn weight guidelines, a size smaller for a firm fabric. Gauges, yarn and time are estimates.</p>
</div></div></section>'''
ctb_faq = [
    ("What is the easiest crochet bag for beginners?", "A rectangle-base tote in single crochet: chain the width, work a few rows for the base, single crochet around it, then crochet straight up in rounds with no increases. Finish with a firm rim and handle slots or sewn-on straps."),
    ("What yarn is best for a crochet bag?", "Cotton or a cotton blend in worsted or DK weight: it's strong, washable and doesn't stretch much. T-shirt yarn or cotton cord makes a very firm bag. Avoid wool and very soft acrylic for bags that carry weight."),
    ("How much yarn do I need for a crochet tote bag?", "An everyday 13 x 14 in tote with a 3 in base takes roughly 470 to 640 yards of worsted cotton in single crochet with two straps, or about 280 to 380 yards with mesh sides, by our estimates."),
    ("How many chains do I start a crochet bag with?", "Multiply the bag width by your stitches per inch and add 1 for the turning chain. A 13 in wide bag in worsted cotton at 4 single crochet per inch starts with chain 53."),
    ("How do I stop my crochet bag stretching?", "Use a smaller hook and dense stitches like single crochet, make the straps about 10% shorter than you want, sew them inside the rim with a box stitch, and add a fabric lining for heavy loads."),
    ("How long are crochet bag straps?", "About 20 to 24 in for a shoulder strap, 12 to 14 in for hand straps and 45 to 50 in for a crossbody strap, measured when finished. Cotton stretches, so crochet them about 10% shorter."),
    ("How long does it take to crochet a tote bag?", "An everyday tote in single crochet takes most crocheters about 10 to 17 hours including straps; a mesh market bag about half that. The writer estimates it for your size, yarn and stitch."),
]
SHOP_FOR["how-to-crochet-a-bag.html"] = ["crochet-knitting-pricing-calculator", "small-business-pricing-inventory-spreadsheet", "2027-crochet-knitting-planner", "yarn-stash-tracker"]
page("how-to-crochet-a-bag.html", "How to Crochet a Bag: Easy Tote Bag Pattern for Any Size",
     "How to crochet a tote bag for beginners: base, sides, rim and straps drawn step by step, with a free writer for any size, yarn and stitch, mini to beach bag.",
     ctb, ctb_faq, "How to crochet a bag", app_name="Crochet tote bag pattern writer")
