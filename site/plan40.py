# ---------------- 3 Dec 2026 run 40: FREE CROCHET SLIPPERS PATTERN (writer for any shoe size, toe-up, one piece) ----------------
# Executed from build.py after plan39.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27/_ring27 from plan27,
# SK foot sizes from data.json 'socks', the same sizes as /sock-size-chart).
# Quality rules (DEMAND.md 30 Nov): this is the run's only NEW page; the rest improves existing pages (slipper sizing H2 + FAQ on
# /sock-size-chart; links in from mittens, hat, gift planner quick-gift table, pom pom and home).
# Demand: Y3 'crochet slippers pattern free easy beginner' (SERP 1 + 3 Dec: Ravelry Easy Beginner Slippers x4, Slippers for Absolute
# Beginners, Beginner Slippers, Easy Single Crochet Slippers, Make and Do Crew fast rectangle slippers, Yarnspirations Bernat 'On Your Toes'
# + Red Heart crochet slippers, Oombawka granny slippers 'customizable for any size', A Crocheted Simplicity Willow, Petals to Picots);
# 'crochet slipper size chart shoe size' (Oombawka, Whistle and Ivy sole sizes, Garnstudio) and 'how to make crochet slippers non slip'
# (Moogly, Lion Brand, Whistle and Ivy 7 ways, The Crochet Crowd, AllFreeCrochet, Make and Do Crew). Each is one pattern in fixed sizes;
# none writes the rounds and rows for any shoe size and yarn. Winter peak Dec-Jan.
# Construction: standard toe-up slipper: flat-circle toe in rounds to the foot width, even rounds over the toes, then rows over about
# 70% of the stitches (the rest stays open over the instep) to the heel, fold the last row and seam it, edge the opening.
# Foot sizes are the CYC-based ones on our sock chart; UK/EU shoe sizes are the usual conversions (Zappos, RunRepeat, Foot Locker charts),
# approximate. Gauges, yardage and time are our estimates. JS in assets/app.js (csl-*).

_SL40, _SL40B = "#7a5c9e", "#a88bc9"

_CSL_UKEU = {"toddler": ("UK 4 to 8", "EU 20 to 25"), "child": ("UK 9 to 12", "EU 27 to 31"), "youth-s": ("UK 13 to 2", "EU 32 to 34"),
             "youth-l": ("UK 3 to 5", "EU 35 to 38"), "women-s": ("UK 2 to 4.5", "EU 35 to 37"), "women-m": ("UK 5 to 7.5", "EU 38 to 40.5"),
             "women-l": ("UK 8 to 10.5", "EU 41 to 43"), "men-s": ("UK 5.5 to 8", "EU 39 to 42"), "men-m": ("UK 8.5 to 11", "EU 42.5 to 45"),
             "men-l": ("UK 11.5 to 13.5", "EU 46 to 48")}
CSL_SIZES = [x for x in SK if x["id"] in _CSL_UKEU]


def _csl_mid(x): return round((x["lmin"] + x["lmax"]) / 2, 2)


csl_opts = "".join(f'<option value="{x["id"]}" data-c="{x["circ"]:g}" data-l="{_csl_mid(x):g}"{" selected" if x["id"] == "women-m" else ""}>{e(x["name"])} ({e(x["shoe"])}, {e(_CSL_UKEU[x["id"]][0])}, {e(_CSL_UKEU[x["id"]][1])})</option>' for x in CSL_SIZES) + '<option value="m">My own foot measurements</option>'


def _csl_row(x):
    c, L = x["circ"], _csl_mid(x)
    N = max(12, 2 * round(c * 0.95 * 3 / 2))  # chunky sc, 3 sts per inch
    yd = 2 * (N / 3) * L * 0.85 * 0.78
    uk, eu = _CSL_UKEU[x["id"]]
    return (f'<tr><td><strong>{e(x["name"])}</strong><br><span class="muted">{e(x["shoe"])}</span></td><td>{e(uk)}<br><span class="muted">{e(eu)}</span></td>'
            f'<td>{x["lmin"]:g} to {x["lmax"]:g} in<br><span class="muted">{round(x["lmin"] * 2.54, 1):g} to {round(x["lmax"] * 2.54, 1):g} cm</span></td>'
            f'<td>{c:g} in<br><span class="muted">{round(c * 2.54, 1):g} cm</span></td><td>{N}</td><td>{round(yd * 0.85 / 5) * 5:.0f} to {round(yd * 1.2 / 5) * 5:.0f} yd</td></tr>')


csl_rows = "".join(_csl_row(x) for x in CSL_SIZES)


def _csl_top(Y, Y2, body=""):
    """Slipper seen from above, toe at the top, opening in the middle."""
    return (f'<path d="M96 46 q44 -40 88 0 v104 q0 34 -44 36 q-44 -2 -44 -36 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
            f'<path d="M120 84 h40 v62 q0 14 -20 14 q-20 0 -20 -14 z" fill="#fbf8f2" stroke="{_INK}" stroke-width="1.5"/>' + body)


def _csl_svg(step, label):
    Y, Y2 = _SL40, _SL40B
    if step == 1:
        s = (f'<circle cx="140" cy="88" r="16" fill="none" stroke="{_INK}" stroke-width="3"/>{_ring27(140, 88, 16, 6, Y)}'
             f'<text x="140" y="150" {_T12} text-anchor="middle">start at the toe:</text><text x="140" y="168" {_T12} text-anchor="middle">6 stitches in a magic ring</text>')
    elif step == 2:
        s = ("".join(f'<circle cx="140" cy="88" r="{r}" fill="none" stroke="{c}" stroke-width="9"/>' for r, c in ((8, Y), (17, Y2), (26, Y), (35, Y2), (44, Y)))
             + f'<text x="140" y="164" {_T12} text-anchor="middle">add 6 stitches a round until it is</text><text x="140" y="182" {_T12} text-anchor="middle">as wide as the foot around</text>')
    elif step == 3:
        s = (f'<path d="M96 150 v-90 q0 -40 44 -40 q44 0 44 40 v90 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M98 {140 - i * 14} h84" stroke="{Y2}" stroke-width="2"/>' for i in range(5))
             + f'<text x="140" y="178" {_T12} text-anchor="middle">plain rounds: a cup for the toes</text>')
    elif step == 4:
        s = (f'<path d="M96 46 q44 -40 88 0 v134 h-26 v-96 h-36 v96 h-26 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M98 {176 - i * 12} h24 M158 {176 - i * 12} h24" stroke="{Y2}" stroke-width="2"/>' for i in range(8))
             + f'<path d="M122 84 h36" stroke="{_BERRY}" stroke-width="3" stroke-dasharray="4 3"/>'
             + f'<text x="196" y="80" {_T12}>left open</text><text x="196" y="96" {_T12}>for the foot</text>'
             + f'<text x="10" y="130" {_T12}>rows back</text><text x="10" y="146" {_T12}>and forth</text>')
    elif step == 5:
        s = (_csl_top(Y, Y2, f'<path d="M140 160 v24" stroke="{_GOLD}" stroke-width="3" stroke-dasharray="4 3"/>')
             + f'<text x="196" y="178" {_T12}>fold the last</text><text x="196" y="194" {_T12}>row, seam it</text>')
    else:
        s = (_csl_top(Y, Y2, f'<path d="M120 84 h40 v62 q0 14 -20 14 q-20 0 -20 -14 z" fill="none" stroke="{_GOLD}" stroke-width="6"/>')
             + f'<text x="196" y="110" {_T12}>edge round</text><text x="196" y="126" {_T12}>the opening</text>')
    return _svg12(s, label)


def _csl_pair():
    Y, Y2 = _SL40, _SL40B
    side = lambda dx, c1, c2: (f'<path d="M{dx + 10} 160 L{dx + 200} 160 Q{dx + 236} 160 {dx + 234} 134 Q{dx + 230} 106 {dx + 186} 104 L{dx + 128} 106 Q{dx + 96} 114 {dx + 66} 106 L{dx + 30} 100 Q{dx + 10} 100 {dx + 10} 126 Z" fill="{c1}" stroke="{_INK}" stroke-width="2"/>'
                               f'<path d="M{dx + 30} 100 L{dx + 66} 106 Q{dx + 96} 114 {dx + 128} 106" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>'
                               f'<path d="M{dx + 10} 160 L{dx + 200} 160 Q{dx + 236} 160 {dx + 234} 140" fill="none" stroke="{_INK}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 9"/>')
    pom = f'<circle cx="222" cy="140" r="11" fill="{_GOLD}" stroke="{_INK}" stroke-width="1.5"/>'
    return _svg12(f'<g transform="translate(14 -58) scale(.95)">{side(0, Y, Y2)}</g><g transform="translate(26 38) scale(.95)">{side(0, _TEAL, "#5fb3ad")}</g>{pom}',
                  "Two finished crochet slippers seen from the side: a purple one with a lighter ribbed collar and a teal one with a gold pom pom on the toe, both with dotted grip on the sole")


CSL_STEPS = [(1, "1. Start at the toe", "Make a magic ring and work 6 single crochet (or 8 half double) into it. Pull it closed. The slipper grows from the tip of the toes back to the heel."),
             (2, "2. Increase to the foot width", "Add the same number of stitches every round, like a flat circle, until you reach the stitch count the writer gives for the foot around."),
             (3, "3. Cover the toes", "Work plain rounds with no increases. The circle becomes a little cup. Stop when it reaches the start of the instep, where the top of the foot begins to rise."),
             (4, "4. Rows for the sole and sides", "Now turn and work back and forth in rows over about two thirds of the stitches. The stitches you leave unworked become the opening for the foot."),
             (5, "5. Fold and seam the heel", "When it is as long as the foot, fold the last row in half and slip stitch or sew the two halves together. That seam is the back of the heel."),
             (6, "6. Edge the opening", "Work a round of single crochet all round the opening so it doesn't stretch, or a ribbed collar for a snug fit. Weave in the ends and add a grip to the sole.")]

csl = top("Free crochet slippers pattern (any shoe size)", "Easy toe-up crochet slippers made in one piece: a cup for the toes in rounds, then rows back to the heel and one short seam. Pick a shoe size and yarn and the writer gives every round and row, from toddler to men's 14, in US or UK terms with the yarn and time.", "Crochet slippers pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet easy slippers, start at the <strong>toe with 6 single crochet in a magic ring</strong> and <strong>add 6 stitches a round</strong> until the circle is as wide as the foot around (22 stitches for a women's medium in chunky yarn). Work plain rounds until the toe cup is about <strong>40% of the foot length</strong>, then work <strong>rows over about two thirds of the stitches</strong> until it is as long as the foot. Fold the last row in half, seam it for the heel and edge the opening. A women's pair in chunky yarn takes about <strong>80 to 110 yards</strong> and 3 to 5 hours.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet slipper pattern writer</h3>
<div class="row2"><div class="field"><label for="csl-z">Shoe size</label><select id="csl-z">{csl_opts}</select></div>
<div class="field" id="csl-own" hidden><label for="csl-c">Foot around x heel to toe (in)</label><div class="row2"><input type="number" id="csl-c" value="8" min="4" max="12" step="0.25" inputmode="decimal" aria-label="Foot circumference in inches"><input type="number" id="csl-l" value="9.5" min="4" max="13" step="0.25" inputmode="decimal" aria-label="Foot length heel to toe in inches"></div></div></div>
<div class="row2"><div class="field"><label for="csl-y">Yarn</label><select id="csl-y"><option value="4">Worsted / aran (4), one strand: thin slipper</option><option value="4d" selected>Worsted held double: warm and hard-wearing</option><option value="5">Chunky / bulky (5)</option><option value="6">Super bulky (6): quickest</option></select></div>
<div class="field"><label for="csl-s">Stitch</label><select id="csl-s"><option value="sc" selected>Single crochet (dense, lasts longest)</option><option value="hdc">Half double crochet (quicker, softer)</option></select></div></div>
<div class="row2"><div class="field"><label for="csl-k">Top edge</label><select id="csl-k"><option value="sc" selected>Plain edge (one round, easiest)</option><option value="rib">Ribbed collar (snug, stays on)</option></select></div>
<div class="field"><label for="csl-x">Extra</label><select id="csl-x"><option value="none" selected>None</option><option value="pom">Pom pom on the toe</option><option value="tie">Tie cord round the ankle</option></select></div></div>
<div class="row2"><div class="field"><label for="csl-g">Your swatch: stitches per 4 in (optional)</label><input type="number" id="csl-g" placeholder="leave blank for a typical firm gauge" min="5" max="30" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="csl-t">Terms</label><select id="csl-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
</div><div class="result" aria-live="polite" id="csl-out" data-rc="{href("row-counter.html")}" data-pp="{href("how-to-make-a-pom-pom.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_csl_pair()}<figcaption><strong>The finished slippers.</strong> Our own drawing: one with a ribbed collar, one with a pom pom on the toe, both with a dotted grip on the sole.</figcaption></div></figure></div>
<h2>How to crochet slippers, step by step</h2>
<div class="gq-figs">{_cards27(_csl_svg, CSL_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> slippers get walked on, so they need a thick, dense fabric. Worsted held double (two strands together as one) or a chunky yarn is the best choice. Acrylic is cheap and machine washable; wool is warmer and can be felted a little; cotton is cool but stretches. The writer says how much for your size.</li>
<li><strong>Hook:</strong> one or two sizes smaller than the label suggests, so the fabric is firm: about 6 mm (J-10) for chunky or doubled worsted, 5 mm (H-8) for a single strand of worsted, 8 mm (L-11) for super bulky.</li>
<li><strong>Also:</strong> a stitch marker for the toe rounds, a tapestry needle, a tape measure and something for grip on the sole (see below).</li></ul>
<p>New to crochet? Learn the stitches in <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a> and the start in <a href="{href("how-to-crochet-magic-ring.html")}">how to make a magic ring</a>. The toe is worked just like the top of our <a href="{href("crochet-mittens-pattern.html")}">crochet mittens</a>, so if you have made those, you already know half of this.</p>
<h2 id="size-chart">Crochet slipper size chart</h2>
<p>Measure the foot from the back of the heel to the tip of the longest toe, standing up, and around the widest part (the ball of the foot). If you can't measure, go by shoe size. Slippers are made the same length as the foot or a touch shorter, and a little smaller around, so they hug the foot instead of slopping off.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Size (US)</th><th>UK / EU</th><th>Foot length</th><th>Foot around</th><th>Sts around (chunky sc)</th><th>Yarn per pair (chunky)</th></tr></thead><tbody>{csl_rows}</tbody></table></div>
<p>Foot sizes are the same typical figures as on our <a href="{href("sock-size-chart.html")}">sock size chart</a>; UK and EU sizes are the usual shoe conversions and only approximate. Stitch counts assume 3 single crochet per inch and 5% negative ease; yarn amounts are our estimates. Between sizes? Pick the smaller one: crochet stretches with wear.</p>
<h2>Why toe-up?</h2>
<p>Starting at the toe means you can try the slipper on as you go. The toe circle sets the width, so once it fits around the foot you just keep going until it reaches the instep, then the heel. There is only one short seam, at the back, and both slippers are the same, so either fits either foot. Most free beginner slipper patterns are made this way or folded from a flat rectangle; the toe-up version gives a rounder toe and a better fit.</p>
<h2 id="non-slip">How to make crochet slippers non-slip</h2>
<p>Yarn soles are slippery on wooden floors, tiles and stairs, so add grip before anyone wears them. These are the ways most often recommended by yarn companies and slipper designers:</p>
<ul><li><strong>Puffy fabric paint or sock grip liquid:</strong> dot or draw lines on the sole, let it dry flat for a day or two. Cheap and easy; reapply when it wears off.</li>
<li><strong>Suede or leather soles:</strong> ready-made slipper soles with holes punched round the edge. Sew or crochet them on with a strong yarn. Longest-lasting.</li>
<li><strong>Non-slip rug backing or shelf liner:</strong> cut it to the shape of the sole and sew it on. Fine for light use.</li>
<li><strong>Hot glue dots or silicone:</strong> quick, but can peel and make the slipper stiff.</li></ul>
<p>Whichever you choose, put the slipper on a foot-shaped piece of card first so the grip goes on the part that touches the floor. For children and older people, grip on the sole is not optional.</p>
<h2>Fitting tips</h2>
<ul><li><strong>Too loose round the ankle?</strong> Choose the ribbed collar, or work the edge round with a sc2tog at each side of the toe opening.</li>
<li><strong>Too long?</strong> Undo a row or two before you seam the heel. The heel seam is the last thing you do, so it is easy to adjust.</li>
<li><strong>Wide feet or high insteps:</strong> leave a few more stitches unworked over the instep (the writer's "left open" number) and work the toe one round shorter.</li>
<li><strong>Making for someone else?</strong> Trace round their foot on paper and measure the tracing, or borrow one of their socks and measure that.</li></ul>
<h2>Gifts, sets and selling</h2>
<p>Slippers are one of the most-made winter gifts: quick, useful and easy to size. Pair them with a <a href="{href("how-to-crochet-a-hat.html")}">crochet hat</a> and <a href="{href("crochet-mittens-pattern.html")}">mittens</a> in the same yarn for a cosy set, add a <a href="{href("how-to-make-a-pom-pom.html")}">pom pom</a> to each toe for children, knit a pair instead with <a href="{href("how-to-knit-slippers.html")}">how to knit slippers</a> (flat, any size), and check you'll finish in time with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>. Selling them? Slippers sell well in child sizes and as matching family sets; count your yarn and hours with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a> and see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>.</p>
<h2>How long do crochet slippers take?</h2>
<p>About 3 to 5 hours for a pair of adult slippers in chunky or doubled worsted, 2 to 3 hours for children's sizes, and less in super bulky yarn or half double crochet, by our estimates. A <a href="{href("row-counter.html")}">row counter</a> helps you make the second slipper exactly like the first.</p>
<p class="note">Pattern, writer and drawings are our own. The toe-up construction (flat-circle toe, rows over part of the stitches, folded heel seam) is standard crochet technique, checked against free beginner slipper patterns from Make and Do Crew, Yarnspirations (Bernat and Red Heart), Oombawka Design and A Crocheted Simplicity (3 Dec 2026). Non-slip methods as recommended by Lion Brand, Moogly, Whistle and Ivy and The Crochet Crowd. Foot sizes are typical figures; gauges, yarn and time are estimates, so try the slipper on as you go.</p>
</div></div></section>'''
csl_faq = [
    ("Are crochet slippers easy for beginners?", "Yes. If you can make a magic ring, single crochet in rounds and work back and forth in rows, you can make toe-up slippers. There is only one short seam, at the heel."),
    ("How many stitches do I need for crochet slippers?", "Multiply the foot measurement around the ball of the foot by your stitches per inch and take off about 5%. For a women's medium foot (8 in around) in chunky single crochet at 3 stitches per inch that's about 22 stitches; for a men's medium (9 in) about 26."),
    ("How much yarn do I need to crochet slippers?", "A pair of women's slippers takes roughly 80 to 110 yards of chunky yarn or about 160 to 220 yards of worsted held double; men's about a third more and children's about half, by our estimates. The writer works it out for your size."),
    ("What size crochet slippers for a US women's 8?", "A US women's 8 (UK 6, EU 39) is a foot about 9.5 to 9.75 in long and about 8 in around the ball of the foot. Make the slipper the same length or a touch shorter, so it stays on."),
    ("What yarn is best for crochet slippers?", "A thick, hard-wearing yarn: worsted held double, or a chunky acrylic or wool blend. Acrylic washes well; wool is warmest. Avoid fluffy yarns that pill and plain cotton, which stretches."),
    ("How do you make crochet slippers non-slip?", "Add grip to the sole: dots or lines of puffy fabric paint or sock grip liquid, a sewn-on suede or leather sole, or non-slip rug backing cut to shape. Let paint dry flat for a day or two before wearing."),
    ("Can I wash crochet slippers?", "Acrylic slippers can go in the washing machine on a gentle cycle in a laundry bag; dry them flat. Wool slippers should be hand washed in cool water, or they may shrink and felt. Painted grip lasts longer if you hand wash."),
]
exec((ROOT / "rec75.py").read_text())  # 30 Dec run 75: measure drawing, non-slip table, problems table, family set planner, how-we-checked
SHOP_FOR["crochet-slippers-pattern.html"] = ["crochet-knitting-pricing-calculator", "2027-crochet-knitting-planner", "christmas-gift-planner-budget", "yarn-stash-tracker"]
page("crochet-slippers-pattern.html", "Free Crochet Slippers Pattern for Any Shoe Size (Easy)",
     "Free easy crochet slippers pattern with a writer for any shoe size, toddler to men's 14: every round and row, heel, edge, yarn and time, plus non-slip soles.",
     csl, csl_faq, "Crochet slippers pattern", app_name="Crochet slipper pattern writer")
