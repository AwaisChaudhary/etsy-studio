# ---------------- 30 Nov 2026 run 33: KNITTED CHRISTMAS ORNAMENT PATTERN (ball + mini tree writer) ----------------
# Executed from build.py after plan32.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27 from plan27,
# _RED31/_GRN31 from plan31, _WHT32 from plan32).
# Indexing-first rule (DEMAND.md 29 Nov): this is the run's only NEW page; the rest of the run improves existing pages
# (garland H2 + garland counter on /crochet-christmas-tree-pattern, internal links from knitting pages).
# Demand: 'knitted christmas ornament pattern free easy' / 'how to knit a christmas ornament easy' (SERP 30 Nov: Ravelry x8 (Emi Harrington
# Christmas ball, Bernat Classic tree, Easy Christmas tree ornament), Handy Little Me knitted tree ornament, Yarnspirations Red Heart Holiday
# Stars and Balls + Bernat Classic Christmas Tree, Gathered star and tree patterns, Love Life Yarn knit wreath ornament, Moogly 10 free knit
# ornaments, Studio Knit balls; all one fixed size, no writer for any size or yarn).
# Construction: a ball knitted in the round from the bottom (increase 8 per increase round, decrease the same, thread through the last stitches)
# and a garter-stitch triangle tree decreased at both edges are standard knitting techniques. Our writer spaces the increases from sphere
# geometry. Gauges = Craft Yarn Council stockinette ranges (firm end, needle one size down for stuffed toys). Yarn and time are our estimates.
# JS in assets/app.js (ko-*).


def _ball33(cx, cy, r, base, stripe):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{base}" stroke="{_INK}" stroke-width="1.8"/>'
    s += f'<path d="M{cx - r * 0.97:.1f} {cy - r * 0.22:.1f} Q{cx} {cy - r * 0.05:.1f} {cx + r * 0.97:.1f} {cy - r * 0.22:.1f} L{cx + r * 0.97:.1f} {cy + r * 0.22:.1f} Q{cx} {cy + r * 0.4:.1f} {cx - r * 0.97:.1f} {cy + r * 0.22:.1f}Z" fill="{stripe}" opacity=".95"/>'
    s += "".join(f'<path d="M{cx + dx * r:.1f} {cy - r * 0.62:.1f} l3 5 l3 -5" fill="none" stroke="#ffffff" stroke-width="1.2" opacity=".6"/>' for dx in (-0.4, -0.12, 0.16, 0.44))
    s += f'<rect x="{cx - 7}" y="{cy - r - 9}" width="14" height="9" rx="2" fill="{_GOLD}" stroke="{_INK}" stroke-width="1.2"/><path d="M{cx} {cy - r - 9} q-6 -14 0 -18 q6 4 0 18" fill="none" stroke="{_INK}" stroke-width="1.4"/>'
    return s


def _tree33(cx, by, h, col=None):
    col = col or _GRN31
    w = h * 0.78
    ridges = "".join(f'<path d="M{cx - w / 2 * (1 - t) + 3:.1f} {by - h * t:.1f} L{cx + w / 2 * (1 - t) - 3:.1f} {by - h * t:.1f}" stroke="#ffffff" stroke-width="1" opacity=".35"/>' for t in [i / 9 for i in range(1, 9)])
    dots = "".join(f'<circle cx="{cx + dx * w:.1f}" cy="{by - dy * h:.1f}" r="3.2" fill="{c}" stroke="{_INK}" stroke-width=".8"/>' for dx, dy, c in ((-0.2, 0.25, _RED31), (0.16, 0.38, _GOLD), (-0.06, 0.55, _BERRY), (0.08, 0.15, _GOLD)))
    return (f'<rect x="{cx - 6}" y="{by}" width="12" height="{h * 0.16:.1f}" fill="#8a5a33" stroke="{_INK}" stroke-width="1.2"/>'
            f'<path d="M{cx - w / 2:.1f} {by} L{cx} {by - h:.1f} L{cx + w / 2:.1f} {by}Z" fill="{col}" stroke="{_INK}" stroke-width="1.8" stroke-linejoin="round"/>' + ridges + dots +
            f'<path d="M{cx} {by - h:.1f} q-6 -14 0 -18 q6 4 0 18" fill="none" stroke="{_INK}" stroke-width="1.4"/>')


def _ko_svg(step, label):
    if step == 1:
        needles = "".join(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{_WOOD}" stroke-width="5" stroke-linecap="round"/>' for x1, y1, x2, y2 in ((70, 70, 210, 70), (70, 130, 210, 130), (100, 40, 100, 160), (180, 40, 180, 160)))
        loops = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{_RED31}" stroke-width="3"/>' for x, y in ((124, 70), (156, 70), (210 - 30, 100), (100, 100), (124, 130), (156, 130), (180, 86), (100, 114)))
        s = needles + loops + f'<text x="140" y="186" {_T12} text-anchor="middle">cast on 8 and share them over 3 or 4 needles</text>'
    elif step == 2:
        s = (f'<path d="M84 84 Q84 160 140 160 Q196 160 196 84Z" fill="{_RED31}" stroke="{_INK}" stroke-width="1.6"/>'
             f'<ellipse cx="140" cy="84" rx="56" ry="14" fill="#a81f2f" stroke="{_INK}" stroke-width="1.6"/>'
             + "".join(f'<circle cx="{140 + 56 * _m27.cos(a):.1f}" cy="{84 + 14 * _m27.sin(a):.1f}" r="4" fill="{_GOLD}" stroke="{_INK}" stroke-width=".8"/>' for a in [i * 0.785 + 0.39 for i in range(8)])
             + f'<text x="140" y="186" {_T12} text-anchor="middle">8 increases: the bottom grows into a cup</text>')
    elif step == 3:
        s = (f'<path d="M80 150 Q78 80 140 70 Q202 80 200 150Z" fill="{_RED31}" stroke="{_INK}" stroke-width="1.6"/>'
             f'<path d="M80 118 Q140 128 200 118 L200 134 Q140 146 80 134Z" fill="{_WHT32}" stroke="{_INK}" stroke-width="1"/>'
             f'<text x="140" y="186" {_T12} text-anchor="middle">plain rounds round the middle (add a stripe)</text>')
    elif step == 4:
        s = (f'<circle cx="140" cy="100" r="50" fill="{_RED31}" stroke="{_INK}" stroke-width="1.6"/><ellipse cx="140" cy="62" rx="22" ry="8" fill="#f6f1e6" stroke="{_INK}" stroke-width="1.4"/>'
             + "".join(f'<circle cx="{140 + dx}" cy="{66 + dy}" r="5" fill="#fbf8f2" stroke="#c9c2b4"/>' for dx, dy in ((-8, -2), (6, -4), (0, 3)))
             + f'<text x="140" y="186" {_T12} text-anchor="middle">decrease the same way, stuff before it closes</text>')
    elif step == 5:
        s = (f'<circle cx="140" cy="100" r="50" fill="{_RED31}" stroke="{_INK}" stroke-width="1.6"/>'
             + "".join(f'<path d="M{140 + 9 * _m27.cos(a):.1f} {56 + 4 * _m27.sin(a):.1f} L140 46" stroke="{_INK}" stroke-width="1.2"/>' for a in [i * 0.785 for i in range(8)])
             + f'<path d="M140 46 C150 30 176 26 196 34" fill="none" stroke="{_TEAL}" stroke-width="2"/><path d="M196 34 l12 -6 l-3 12z" fill="#8a8a8a"/>'
             + f'<text x="140" y="186" {_T12} text-anchor="middle">thread the tail through the last stitches, pull tight</text>')
    else:
        s = _ball33(96, 112, 46, _RED31, _WHT32) + _tree33(200, 150, 100)
    return _svg12(s, label)


KO_STEPS = [(1, "1. Cast on 8", "For a ball, cast on 8 stitches and divide them over three or four double-pointed needles (or use magic loop). Join to knit in the round, taking care not to twist."),
            (2, "2. Increase", "Knit one round, then increase 8 stitches on each increase round, spread evenly. The writer tells you which rounds increase so the bottom grows into a dome."),
            (3, "3. Knit the middle", "Knit plain rounds around the widest part. This is the place for a stripe or a band in a second colour."),
            (4, "4. Decrease and stuff", "Decrease 8 stitches on each decrease round, mirroring the increases. Stuff the ball firmly when the opening is about 1 in wide."),
            (5, "5. Close the top", "Cut the yarn, thread it through the last 8 stitches with a tapestry needle and pull tight. Close the cast-on hole at the bottom the same way."),
            (6, "6. Hang it", "Add a loop of yarn or ribbon at the top. The tree is even quicker: a garter-stitch triangle knitted flat, decreased at both edges.")]

KO_SIZES = [("Mini ball", "2 in (5 cm)", "13 to 17 yd", "16 to 22 yd", "25 to 40 min"), ("Small ball", "2.5 in (6.5 cm)", "19 to 25 yd", "24 to 35 yd", "35 to 55 min"),
            ("Classic ball", "3 in (7.5 cm)", "25 to 35 yd", "35 to 45 yd", "45 min to 1 h 15 min"), ("Big ball", "4 in (10 cm)", "45 to 65 yd", "60 to 85 yd", "1 h 15 min to 2 h"),
            ("Mini tree", "3 in tall", "5 to 6 yd", "6 to 9 yd", "15 to 20 min"), ("Tree", "5 in tall", "11 to 15 yd", "15 to 20 yd", "30 to 45 min")]
ko_rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{t}</td></tr>" for a, b, c, d, t in KO_SIZES)

ko = top("Free knitted Christmas ornament pattern (any size)", "Two easy knitted Christmas ornaments: a round bauble knitted in the round and a little garter-stitch tree knitted flat. Pick the size and yarn and the writer gives every round or row, with the yarn and time it takes, so you can knit one for the tree or a whole set to give.", "Knitted Christmas ornament pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> the easiest knitted Christmas ornament is a <strong>ball</strong>: cast on <strong>8 stitches</strong> in the round, <strong>increase 8 stitches</strong> on each increase round until it's about <strong>40 stitches</strong> (a 3 in ball in worsted), knit a few plain rounds, decrease the same way, stuff it and thread the yarn through the last stitches. Even quicker is a flat <strong>garter-stitch tree</strong>: cast on about 19 stitches (a 5 in tree in worsted) and decrease one stitch at each edge every few rows to a point. A 3 in ball takes about <strong>25 to 35 yards of worsted</strong> and about an hour, by our estimates.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Knitted ornament pattern writer</h3>
<div class="row2"><div class="field"><label for="ko-o">Ornament</label><select id="ko-o"><option value="ball" selected>Ball (bauble)</option><option value="tree">Christmas tree (flat, garter stitch)</option></select></div>
<div class="field"><label for="ko-z">Size</label><select id="ko-z"><option value="2">Mini (2 in ball / 3 in tree)</option><option value="2.5">Small (2.5 in ball / 4 in tree)</option><option value="3" selected>Classic (3 in ball / 5 in tree)</option><option value="4">Big (4 in ball / 6 in tree)</option></select></div></div>
<div class="row2"><div class="field"><label for="ko-y">Yarn</label><select id="ko-y"><option value="1">Fingering / sock (1)</option><option value="3">DK (3)</option><option value="4" selected>Worsted (4)</option></select></div>
<div class="field"><label for="ko-m">Method (ball)</label><select id="ko-m"><option value="r" selected>In the round (DPNs or magic loop)</option><option value="f">Flat on two needles, then seam</option></select></div></div>
<div class="row2"><div class="field"><label for="ko-c">Colour</label><select id="ko-c"><option value="1">One colour</option><option value="s" selected>Contrast stripe round the middle</option><option value="st">Stripes all over (2 colours)</option></select></div>
<div class="field"><label for="ko-n">How many ornaments</label><input type="number" id="ko-n" value="1" min="1" max="60" step="1" inputmode="numeric"></div></div>
</div><div class="result" aria-live="polite" id="ko-out" data-pom="{href("how-to-make-a-pom-pom.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_svg12(_ball33(96, 112, 46, _RED31, _WHT32) + _tree33(200, 150, 100), "A finished knitted Christmas ball with a white stripe and a green garter-stitch tree ornament with a brown trunk")}<figcaption><strong>The two ornaments.</strong> Our own drawing: a striped knitted ball and a little garter-stitch tree.</figcaption></div></figure></div>
<h2>How to knit a Christmas ball ornament, step by step</h2>
<div class="gq-figs">{_cards27(_ko_svg, KO_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> scraps are perfect. Worsted wool or acrylic is easiest to see; DK and fingering give smaller, finer ornaments. Sparkly or metallic yarn held with your main yarn looks festive.</li>
<li><strong>Needles:</strong> a set of double-pointed needles (or a long circular for magic loop) for the ball, one size smaller than the yarn label says so the stuffing doesn't show: about 4 mm (US 6) for worsted, 3.25 mm (US 3) for DK and 2.5 mm (US 1.5) for fingering. The tree only needs two straight needles. The writer says which size.</li>
<li><strong>Also:</strong> a handful of toy stuffing, a tapestry needle and ribbon or yarn for the hanging loop.</li></ul>
<p>Never knitted on double-pointed needles? <a href="{href("how-to-knit-in-the-round.html")}">How to knit in the round</a> shows the set-up, and <a href="{href("how-to-increase-knitting.html")}">how to increase in knitting</a> explains kfb and M1. You can also choose the flat method in the writer: same shape, seamed up the side.</p>
<h2>Ornament sizes and yarn</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Ornament</th><th>Size</th><th>Worsted</th><th>DK</th><th>Time</th></tr></thead><tbody>{ko_rows}</tbody></table></div>
<p>Yarn and time are our estimates for one ornament at an average knitting speed, including finishing. Ball sizes are measured across the middle after stuffing; firm stuffing adds a little.</p>
<h2>How the ball gets its shape</h2>
<p>A flat circle grows by the same amount every round. A ball grows quickly at the bottom, slows down near the middle, knits straight for a few rounds, then shrinks the same way. So the writer puts the increase rounds close together at the start and further apart as you get near the widest point. If yours looks a bit like an egg, you've got a few too many plain rounds in the middle: knit one or two fewer next time.</p>
<h2>Knitted Christmas tree ornament</h2>
<p>The tree is the best first ornament: it's knitted flat in garter stitch (knit every row), so there's no purling, no curling and no double-pointed needles. You cast on the base, decrease one stitch at each edge every few rows to a point, then add a tiny brown trunk and a hanging loop. Knit two and sew them together with a little stuffing for a puffy tree, or leave it flat and sew on beads or French knots as baubles. Make one in white or silver for a snowy tree.</p>
<h2>Ideas for your ornaments</h2>
<ul><li><strong>Stripes and bands:</strong> a white band on red, or gold stripes on green, change colour at the start of a round and carry the yarn up inside the ball.</li>
<li><strong>Fair Isle:</strong> on a 3 or 4 in ball, a simple 2-colour band of dots (1 contrast stitch, 3 main) round the middle looks like a classic bauble.</li>
<li><strong>Personalised:</strong> embroider a name or year on the middle band with backstitch or duplicate stitch: see <a href="{href("how-to-embroider-letters.html")}">how to embroider letters</a>.</li>
<li><strong>Gift toppers:</strong> tie a mini ball or tree to a present instead of a bow, with one of our <a href="{href("christmas-crafts.html")}">Christmas crafts</a> gift tags.</li>
<li><strong>A matching set:</strong> enter the number of ornaments and the writer adds up the yarn for all of them. Mix them with a <a href="{href("how-to-knit-a-christmas-stocking.html")}">knitted Christmas stocking</a> for a handmade mantel.</li></ul>
<p>Crochet too? Our <a href="{href("crochet-christmas-ornament-pattern.html")}">crochet Christmas ornament pattern</a> makes baubles, stars and candy canes, and the <a href="{href("crochet-christmas-tree-pattern.html")}">crochet Christmas tree</a> goes from ornament to tabletop size.</p>
<h2>Selling knitted ornaments</h2>
<p>Ornaments are a classic small seller at December craft fairs: quick to make, light to post and easy to price as sets of 3 or 6. Work out a fair price for your time and yarn with <a href="{href("how-to-price-crochet-items.html")}">how to price handmade items</a> (the calculator works for knitting too) and see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>. Posting them? Check the <a href="{href("etsy-shipping-calculator.html")}#christmas">Christmas shipping deadlines</a>.</p>
<p class="note">Patterns, writer and drawings are our own. Knitting a ball in the round with 8-stitch increase and decrease rounds and a garter triangle tree with edge decreases are standard knitting techniques, checked against free ornament patterns from Handy Little Me, Yarnspirations (Red Heart, Bernat), Gathered and Studio Knit (30 Nov 2026). Gauges follow the Craft Yarn Council stockinette ranges at the firm end. Round counts, yarn and time are estimates: your tension changes them.</p>
</div></div></section>'''
ko_faq = [
    ("How do you knit a Christmas ornament for beginners?", "Start with a flat garter-stitch tree: cast on about 19 stitches in worsted, knit every row and decrease one stitch at each edge every few rows until 3 stitches are left, then knit them together. Add a little trunk and a loop. Next try a ball knitted in the round."),
    ("How do you knit a Christmas ball ornament?", "Cast on 8 stitches and join in the round. Increase 8 stitches on each increase round until you reach the widest point (about 40 stitches for a 3 in ball in worsted), knit a few plain rounds, then decrease 8 stitches on each decrease round. Stuff it, thread the yarn through the last stitches and pull tight."),
    ("How much yarn do I need for a knitted ornament?", "About 25 to 35 yards of worsted for a 3 in ball and 11 to 15 yards for a 5 in flat tree, by our estimates. Mini ornaments use as little as 5 to 17 yards, so they're ideal for scraps."),
    ("Can you knit a ball ornament flat?", "Yes. Work the same stitch counts back and forth in stockinette, knitting the right-side rows and purling the wrong-side rows, then seam the side edges together with mattress stitch before you close the top."),
    ("What needles do I need for a knitted Christmas ball?", "Double-pointed needles or a long circular needle for magic loop, about one size smaller than the yarn label suggests: 4 mm (US 6) for worsted, 3.25 mm (US 3) for DK."),
    ("How long does it take to knit a Christmas ornament?", "About 15 to 45 minutes for a flat tree and 45 minutes to 1 hour 15 minutes for a 3 in ball in worsted, by our estimates. Fingering yarn takes about twice as long."),
    ("Can I sell ornaments knitted from this pattern?", "Yes, you're welcome to sell ornaments you make from it. Please don't share or sell the pattern itself as your own."),
]
SHOP_FOR["knit-christmas-ornament-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-tags", "christmas-gift-planner-budget", "2027-crochet-knitting-planner"]
page("knit-christmas-ornament-pattern.html", "Free Knitted Christmas Ornament Pattern: Ball and Tree (Any Size)",
     "Free knitted Christmas ornament patterns: a ball knitted in the round and a garter-stitch tree, with a writer for any size and yarn, every round, yarn and time.",
     ko, ko_faq, "Knitted Christmas ornament pattern", app_name="Knitted Christmas ornament pattern writer")
