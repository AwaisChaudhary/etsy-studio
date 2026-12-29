# ---------------- 3 Dec 2026 run 41: HOW TO KNIT SLIPPERS (flat, one piece, garter; writer for any shoe size) ----------------
# Executed from build.py after plan40.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13,
# _cards27 from plan27, CSL_SIZES / _CSL_UKEU / csl_opts / _csl_mid from plan40 = the foot sizes on /sock-size-chart).
# Quality rules (DEMAND.md 30 Nov): the run's only NEW page (2nd new page on 3 Dec); the rest is linking in from strong pages.
# Demand: Z3 'knitted slippers pattern free easy beginners flat' (SERP 3 Dec x2: Ravelry Emi Harrington flat-knit slippers, Beginner Unisex
# Slippers, Easy Knit Slippers, Super Simple Knit Slippers, Snug Slip-on Slippers, How to Knit Slippers for Beginners; Instructables Cloud
# Slippers; LoveCrafts 3 petites mailles easy + simple knit slippers; Make and Do Crew knit slippers straight needles; Love Life Yarn,
# In the Loop, Sarah Maker roundups; FaveCrafts bulky flat beginner slippers + 'Slipper Calculations' PDF; AllFreeKnitting Grandma's Simple
# Knit Slippers + Patons Basic Chunky; Purl Soho Knit + Fold Slippers; Gathered; USU Extension cuffed and double-yarn knit slippers PDFs).
# All are fixed-size patterns; the only 'calculations' result is a PDF worksheet. None writes the cast on, rows and seams for any shoe size.
# Construction: the classic flat 'grandma' slipper: a garter rectangle knitted heel to toe, k2tog rows at the toe, gathered, the side edges
# seamed over the toes and instep, the cast-on edge folded and seamed for the heel. Garter gauges, yarn and time are our estimates.
# JS in assets/app.js (ksl-*).

_KS41, _KS41B = "#3f7f8c", "#79b4bd"


def _ksl_row(x):
    c, L = x["circ"], _csl_mid(x)
    out = []
    for spi in (14 / 4, 13 / 4):  # chunky garter, worsted held double
        S = max(12, 2 * round(c * 0.95 * spi / 2))
        out.append(S)
    S = out[0]
    rows = round((L - max(0.9, L * 0.13)) * (14 / 4) * 1.9)
    yd = 2 * S * rows * (4 / 14) * 3.4 / 36 * 1.08
    uk, eu = _CSL_UKEU[x["id"]]
    return (f'<tr><td><strong>{e(x["name"])}</strong><br><span class="muted">{e(x["shoe"])}</span></td><td>{e(uk)}<br><span class="muted">{e(eu)}</span></td>'
            f'<td>{x["lmin"]:g} to {x["lmax"]:g} in<br><span class="muted">{round(x["lmin"] * 2.54, 1):g} to {round(x["lmax"] * 2.54, 1):g} cm</span></td>'
            f'<td>{c:g} in<br><span class="muted">{round(c * 2.54, 1):g} cm</span></td><td>{out[0]}</td><td>{out[1]}</td><td>{round(yd * 0.85 / 5) * 5:.0f} to {round(yd * 1.2 / 5) * 5:.0f} yd</td></tr>')


ksl_rows = "".join(_ksl_row(x) for x in CSL_SIZES)


def _ksl_rect(x, y, w, h, n, Y=None, Y2=None):
    Y, Y2 = Y or _KS41, Y2 or _KS41B
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
            + "".join(f'<path d="M{x + 3} {y + h - (i + 1) * h / (n + 1):.1f} h{w - 6}" stroke="{Y2}" stroke-width="2"/>' for i in range(n)))


def _ksl_svg(step, label):
    Y, Y2 = _KS41, _KS41B
    if step == 1:
        s = (_ksl_rect(80, 30, 120, 130, 10)
             + f'<path d="M80 168 h120" stroke="{_BERRY}" stroke-width="4"/><text x="140" y="188" {_T12} text-anchor="middle">cast-on edge = the heel</text>'
             + f'<path d="M214 150 v-110" stroke="{_GOLD}" stroke-width="3" marker-end="url(#ka)"/><text x="222" y="100" {_T12}>knit</text><text x="222" y="116" {_T12}>every</text><text x="222" y="132" {_T12}>row</text>'
             + f'<defs><marker id="ka" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{_GOLD}"/></marker></defs>')
    elif step == 2:
        s = (f'<path d="M80 160 v-100 l20 -22 h80 l20 22 v100 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M83 {150 - i * 11} h114" stroke="{Y2}" stroke-width="2"/>' for i in range(8))
             + f'<path d="M100 38 h80" stroke="{_BERRY}" stroke-width="3" stroke-dasharray="5 3"/>'
             + f'<text x="140" y="24" {_T12} text-anchor="middle">k2tog across, knit 1 row, k2tog again</text>'
             + f'<text x="140" y="186" {_T12} text-anchor="middle">the toe end gets narrower</text>')
    elif step == 3:
        s = (f'<path d="M80 160 v-100 q30 -40 60 -40 q30 0 60 40 v100 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M83 {150 - i * 11} h114" stroke="{Y2}" stroke-width="2"/>' for i in range(8))
             + f'<circle cx="140" cy="22" r="5" fill="{_GOLD}" stroke="{_INK}"/><path d="M140 22 q30 -10 60 4" fill="none" stroke="{_GOLD}" stroke-width="2.5"/>'
             + f'<text x="206" y="34" {_T12}>tail through</text><text x="206" y="50" {_T12}>the stitches,</text><text x="206" y="66" {_T12}>pull tight</text>')
    elif step == 4:
        s = (f'<path d="M100 170 v-120 q0 -30 40 -30 q40 0 40 30 v120 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M103 {160 - i * 12} h74" stroke="{Y2}" stroke-width="2"/>' for i in range(9))
             + f'<path d="M140 24 v62" stroke="{_GOLD}" stroke-width="4" stroke-dasharray="5 4"/>'
             + f'<path d="M140 92 v76" stroke="{_BERRY}" stroke-width="2" stroke-dasharray="2 4"/>'
             + f'<text x="190" y="56" {_T12}>sew the edges</text><text x="190" y="72" {_T12}>together over</text><text x="190" y="88" {_T12}>the toes</text>'
             + f'<text x="190" y="140" {_T12}>leave open</text><text x="190" y="156" {_T12}>for the foot</text>')
    elif step == 5:
        s = (f'<path d="M96 46 q44 -40 88 0 v104 q0 34 -44 36 q-44 -2 -44 -36 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             f'<path d="M124 96 h32 v52 q0 14 -16 14 q-16 0 -16 -14 z" fill="#fbf8f2" stroke="{_INK}" stroke-width="1.5"/>'
             f'<path d="M140 28 v66" stroke="{Y2}" stroke-width="3"/>'
             f'<path d="M140 166 v20" stroke="{_GOLD}" stroke-width="4" stroke-dasharray="4 3"/>'
             f'<text x="196" y="176" {_T12}>fold the cast-on</text><text x="196" y="192" {_T12}>edge, seam heel</text>')
    else:
        side = (f'<path d="M30 150 L210 150 Q246 150 244 124 Q240 96 196 94 L138 96 Q106 104 76 96 L40 90 Q20 90 20 116 Z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
                + "".join(f'<path d="M{40 + i * 18} 146 v-{40 if i < 6 else 46}" stroke="{Y2}" stroke-width="2"/>' for i in range(10))
                + f'<path d="M40 90 L76 96 Q106 104 138 96" fill="none" stroke="{_BERRY}" stroke-width="5" stroke-linecap="round"/>'
                + f'<path d="M30 150 L210 150 Q246 150 244 130" fill="none" stroke="{_INK}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 9"/>'
                + f'<circle cx="230" cy="112" r="12" fill="{_GOLD}" stroke="{_INK}" stroke-width="1.5"/>')
        s = side + f'<text x="140" y="186" {_T12} text-anchor="middle">tie cord or pom pom, grip on the sole</text>'
    return _svg12(s, label)


KSL_STEPS = [(1, "1. Cast on and knit", "Cast on the number the writer gives and knit every row (garter stitch). The cast-on edge will be the back of the heel, and the width wraps around the foot."),
             (2, "2. Shape the toe", "When the piece is a little shorter than the foot, knit two together all the way across, knit one plain row, then knit two together across again. The stitches halve each time."),
             (3, "3. Gather the toe", "Cut the yarn with a long tail. Thread it through the stitches left on the needle, slide them off and pull tight. The toe closes like a drawstring bag."),
             (4, "4. Sew the top", "Fold the piece in half the long way so the two side edges meet. With the same tail, sew them together from the toe back over the toes. Stop where the writer says: the rest is the opening."),
             (5, "5. Seam the heel", "Fold the cast-on edge in half and sew the two halves together. That short seam is the back of the heel. Turn the slipper right side out."),
             (6, "6. Finish", "Weave in the ends, add a pom pom on the toe or thread a tie cord around the opening, and put grip on the sole. Make the second slipper the same.")]

ksl = top("How to knit slippers (easy, flat, any shoe size)", "Easy knitted slippers made flat on two straight needles: one garter-stitch rectangle, a gathered toe and two short seams. Pick a shoe size and yarn and the writer gives the cast on, rows, toe and seams, from toddler to men's 14, with the yarn and time.", "How to knit slippers") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to knit easy slippers, <strong>cast on enough stitches to go around the ball of the foot</strong> (26 stitches for a women's medium in chunky yarn) and <strong>knit every row</strong> until the piece is about 1.25 in shorter than the foot. <strong>Knit 2 together across</strong>, knit a row, knit 2 together across again, then <strong>pull the yarn through the last stitches</strong> to close the toe. Fold it in half the long way, <strong>sew the top from the toe back</strong> over about 40% of the length, and <strong>fold and sew the cast-on edge</strong> for the heel. A women's pair in chunky yarn takes about <strong>70 to 100 yards</strong> and 2.5 to 4.5 hours.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Knitted slipper pattern writer</h3>
<div class="row2"><div class="field"><label for="ksl-z">Shoe size</label><select id="ksl-z">{csl_opts}</select></div>
<div class="field" id="ksl-own" hidden><label for="ksl-c">Foot around x heel to toe (in)</label><div class="row2"><input type="number" id="ksl-c" value="8" min="4" max="12" step="0.25" inputmode="decimal" aria-label="Foot circumference in inches"><input type="number" id="ksl-l" value="9.5" min="4" max="13" step="0.25" inputmode="decimal" aria-label="Foot length heel to toe in inches"></div></div></div>
<div class="row2"><div class="field"><label for="ksl-y">Yarn</label><select id="ksl-y"><option value="4">Worsted / aran (4), one strand: thin slipper</option><option value="4d">Worsted held double: warm and hard-wearing</option><option value="5" selected>Chunky / bulky (5)</option><option value="6">Super bulky (6): quickest</option></select></div>
<div class="field"><label for="ksl-x">Extra</label><select id="ksl-x"><option value="none" selected>None</option><option value="pom">Pom pom on the toe</option><option value="tie">Twisted tie cord round the opening</option><option value="edge">Crochet edge round the opening (stops it stretching)</option></select></div></div>
<div class="row2"><div class="field"><label for="ksl-g">Your garter swatch: stitches per 4 in (optional)</label><input type="number" id="ksl-g" placeholder="leave blank for a typical firm gauge" min="6" max="30" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="ksl-u">Show lengths in</label><select id="ksl-u"><option value="in" selected>Inches (with cm)</option><option value="cm">Centimetres (with inches)</option></select></div></div>
</div><div class="result" aria-live="polite" id="ksl-out" data-rc="{href("row-counter.html")}" data-pp="{href("how-to-make-a-pom-pom.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to knit slippers, step by step</h2>
<div class="gq-figs">{_cards27(_ksl_svg, KSL_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> slippers are walked on, so use a thick yarn and a firm fabric. Chunky yarn, or worsted held double (two strands together as one), is the usual choice for flat beginner slippers. Acrylic and acrylic blends wash easily; wool is warmer but can felt in a hot wash. The writer says how much you need for your size.</li>
<li><strong>Needles:</strong> one pair of straight needles, a size or so smaller than the yarn label says so the garter fabric is dense: about 6 mm (US 10) for chunky, 6.5 mm (US 10.5) for worsted held double, 4.5 mm (US 7) for one strand of worsted, 9 mm (US 13) for super bulky. No circular or double-pointed needles needed.</li>
<li><strong>Also:</strong> a tapestry needle for the seams, a tape measure, scissors, and something for grip on the sole.</li></ul>
<p>If you can <a href="{href("how-to-cast-on-knitting.html")}">cast on</a> and do the <a href="{href("how-to-knit-and-purl.html")}">knit stitch</a>, you can make these: there is no purling, no picking up and no shaping apart from the toe. They are a good first project after a <a href="{href("how-to-knit-a-dishcloth.html")}">dishcloth</a> or <a href="{href("how-to-knit-a-scarf.html")}">scarf</a>.</p>
<h2 id="size-chart">Knitted slipper size chart</h2>
<p>Measure the foot standing up, from the back of the heel to the tip of the longest toe, and around the widest part (the ball of the foot). The slipper is knitted about 5% smaller around than the foot so the garter stitch hugs it, and the same length as the foot, since the gathered toe pulls in a little.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Size (US)</th><th>UK / EU</th><th>Foot length</th><th>Foot around</th><th>Cast on (chunky)</th><th>Cast on (worsted doubled)</th><th>Yarn per pair (chunky)</th></tr></thead><tbody>{ksl_rows}</tbody></table></div>
<p>Cast-on numbers assume garter stitch at 14 stitches per 4 in in chunky and 13 per 4 in for worsted held double. Foot sizes are the typical figures on our <a href="{href("sock-size-chart.html")}">sock size chart</a>; UK and EU shoe sizes are the usual conversions and only approximate. Yarn amounts are our estimates. Between sizes? Knit the smaller width; garter stitch stretches sideways.</p>
<h2>Why this shape works</h2>
<p>Garter stitch is thick, squishy and doesn't curl, and it stretches more across than up and down. So the width of the knitting wraps snugly around the foot, while the length stays put. Knitting from the heel to the toe means the heel seam is the cast-on edge (neat and firm) and the toe is closed by gathering, which makes a rounded toe without any counting. It is the same idea as many classic "grandma" and fold-up slipper patterns, and both slippers are identical, so either fits either foot.</p>
<h2>Seaming the top neatly</h2>
<p>Garter stitch is easy to sew: the edges have little bumps (one for every two rows). Lay the two edges side by side, right side up, and with the tapestry needle go under one bump on the left edge, then the matching bump on the right edge, and pull gently. Keep going from the toe back to the point the writer gives. The seam lies flat and almost disappears. If the slipper feels tight over the instep when you try it on, undo a few stitches of the seam: the opening is easy to adjust before you weave in the end.</p>
<h2 id="non-slip">Make the soles non-slip</h2>
<p>Knitted soles are slippery on wooden floors, tiles and stairs. Before anyone wears them, add grip: dots or lines of puffy fabric paint or sock-grip liquid (let it dry flat for a day or two), a pair of ready-made suede soles sewn on with strong thread, or non-slip rug backing cut to the shape of the sole. For children and older people, grip is a must. The crochet version of this page has <a href="{href("crochet-slippers-pattern.html")}#non-slip">more non-slip ideas</a>.</p>
<h2>Fitting tips</h2>
<ul><li><strong>Too loose around the ankle?</strong> Choose the tie cord or the crochet edge, or seam the top a little further back.</li>
<li><strong>Too long?</strong> Knit fewer rows before the toe. Count your garter ridges on the first slipper and write them down so the second matches; a <a href="{href("row-counter.html")}">row counter</a> helps.</li>
<li><strong>Wide feet or high insteps:</strong> cast on 2 more stitches and stop the top seam a little sooner.</li>
<li><strong>Making them as a surprise?</strong> Measure a pair of the person's socks or trace round a shoe of theirs and measure the tracing.</li></ul>
<h2>Gifts, sets and selling</h2>
<p>Slippers are a quick, useful winter gift. Knit a matching <a href="{href("how-to-knit-a-hat.html")}">hat</a> and <a href="{href("how-to-knit-mittens.html")}">mittens</a> in the same yarn for a set, or add a <a href="{href("how-to-make-a-pom-pom.html")}">pom pom</a> to each toe for children. Prefer a hook? Our <a href="{href("crochet-slippers-pattern.html")}">free crochet slippers pattern</a> does the same for crochet, toe-up. Check you'll finish in time with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>, and if you sell them, work out a fair price with <a href="{href("how-to-price-crochet-items.html")}">how to price handmade items</a> (it works for knitting too).</p>
<p class="note">Pattern, writer and drawings are our own. The flat construction (garter rectangle knitted heel to toe, gathered toe, top and heel seams) is a standard beginner method, checked against free flat-knit slipper patterns from Make and Do Crew, AllFreeKnitting (Grandma's Simple Knit Slippers, Patons Basic Chunky Slippers), FaveCrafts, Purl Soho and Utah State University Extension (3 Dec 2026). Needle sizes follow the Craft Yarn Council yarn weight guidelines, a size or so smaller for a firm fabric. Foot sizes are typical figures; gauges, yarn and time are estimates, so try the slipper on before you sew the top.</p>
</div></div></section>'''
ksl_faq = [
    ("Are knitted slippers easy for beginners?", "Yes. These are knitted flat in garter stitch, so you only need to cast on, knit every row, knit two together and sew two short seams. There is no purling and no knitting in the round."),
    ("How many stitches do I cast on for knitted slippers?", "Multiply the measurement around the ball of the foot by your garter stitches per inch and take off about 5%. For a women's medium foot (8 in around) in chunky yarn at 3.5 stitches per inch that's about 26 stitches; for a men's medium (9 in) about 30."),
    ("How much yarn do I need to knit slippers?", "A pair of women's slippers takes roughly 70 to 100 yards of chunky yarn, or about 140 to 190 yards of worsted if you hold two strands together; men's sizes take about a third more and children's about half, by our estimates."),
    ("Can you knit slippers on straight needles?", "Yes. This pattern is made flat on one pair of straight needles, then folded and seamed. You don't need circular or double-pointed needles."),
    ("How long do knitted slippers take?", "About 2.5 to 4.5 hours for a pair of adult slippers in chunky yarn, seams included, a little more in worsted held double and less in super bulky, by our estimates. Children's sizes take about half as long."),
    ("Should knitted slippers be smaller than the foot?", "Slightly. Make them about 5% smaller around than the ball of the foot so they hug it, and about the same length as the foot. Garter stitch stretches sideways with wear."),
    ("How do I stop knitted slippers slipping?", "Add grip to the soles: dots of puffy fabric paint or sock-grip liquid, sewn-on suede soles, or non-slip rug backing cut to shape. Let paint dry flat before wearing."),
]
exec((ROOT / "rec68.py").read_text())  # 29 Dec run 68: gauge converter, non-slip table + drawing, problems, how-we-checked
SHOP_FOR["how-to-knit-slippers.html"] = ["crochet-knitting-pricing-calculator", "2027-crochet-knitting-planner", "christmas-gift-planner-budget", "yarn-stash-tracker"]
page("how-to-knit-slippers.html", "How to Knit Slippers: Easy Flat Pattern for Any Shoe Size",
     "Easy knitted slippers on straight needles: a writer for any shoe size, toddler to men's 14, gives cast on, rows, toe and seams, plus yarn, time and soles.",
     ksl, ksl_faq, "How to knit slippers", app_name="Knitted slipper pattern writer")
