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


def _ko_stk_svg():
    # our own drawing: the two flat pieces of the mini stocking ornament (recovery run 12, 11 Dec 2026)
    T = 'font-family="Inter,sans-serif" font-size="13" fill="#1f2a44"'
    bg = '<rect width="420" height="240" rx="10" fill="#f6f1e6"/>'

    def piece(L, mirror):
        pts = [(L, 30), (L + 48, 30), (L + 48, 196), (L + 40, 212), (L - 16, 212), (L - 24, 196), (L - 24, 146), (L, 146)]
        if mirror:
            pts = [(2 * L + 48 - x, y) for x, y in pts]
        d = "M" + " L".join(f"{x} {y}" for x, y in pts) + " Z"
        s = f'<path d="{d}" fill="{_RED31}" stroke="{_INK}" stroke-width="1.6" stroke-linejoin="round"/>'
        s += f'<rect x="{L}" y="30" width="48" height="26" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.6"/>'
        s += "".join(f'<path d="M{L + 3} {y} L{L + 45} {y}" stroke="#c9c2b4" stroke-width="1.2"/>' for y in (37, 43, 49))
        s += "".join(f'<path d="M{L + 8 + k * 8} {y} l3 4 l3 -4" fill="none" stroke="#ffffff" stroke-width="1" opacity=".55"/>' for k in range(5) for y in (70, 92, 114))
        return s
    a = piece(70, False) + f'<text x="82" y="230" {T} text-anchor="middle">piece A</text>'
    b = piece(156, True) + f'<text x="192" y="230" {T} text-anchor="middle">piece B</text>'
    lab = (f'<text x="262" y="44" {T}>cuff: 8 rows garter</text><path d="M258 40 L232 42" stroke="{_BERRY}" stroke-width="1.5"/>'
           f'<text x="262" y="100" {T}>leg: stockinette</text><path d="M258 96 L232 96" stroke="{_BERRY}" stroke-width="1.5"/>'
           f'<text x="262" y="160" {T}>6 toe stitches</text><text x="262" y="176" {T}>cast on at one edge</text><path d="M258 158 L246 162" stroke="{_BERRY}" stroke-width="1.5"/>'
           f'<text x="262" y="206" {T}>decreases round</text><text x="262" y="222" {T}>heel and toe</text><path d="M258 204 L242 206" stroke="{_BERRY}" stroke-width="1.5"/>')
    return _svg12(bg + a + b + lab, "The two flat pieces of a knitted mini stocking ornament: a white garter cuff, a red stockinette leg, six toe stitches cast on at one edge, and decreases at both edges that round the heel and toe; piece B is the mirror image of piece A", "0 0 420 240")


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
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> the easiest knitted Christmas ornament is a flat <strong>garter-stitch tree</strong> (cast on about 19 stitches in worsted and decrease at both edges to a point); next comes a stuffed <strong>ball</strong>, knitted in the round from <strong>8 stitches</strong>, increased 8 at a time to about <strong>40</strong>, then decreased the same way. A 5 in tree takes 11 to 15 yards and under 45 minutes, and a 3 in ball 25 to 35 yards and about an hour (our estimates).</div><p class="note" style="margin-top:8px">Updated 11 December 2026. Also on this page: <a href="#which">which ornament to knit</a>, <a href="#stocking">a mini stocking ornament</a>, <a href="#stripes">neat stripes</a> and <a href="#fix">problems and fixes</a>.</p></div></section>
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
<h2 id="which">Which knitted ornament should I make?</h2>
<p>All three use scraps of worsted yarn. Times are for one ornament at an average knitting speed, by our estimates.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Ornament</th><th>Time</th><th>Worsted yarn</th><th>Skills</th></tr></thead><tbody>
<tr><td>Garter-stitch tree (writer above)</td><td>15 to 45 min</td><td>5 to 15 yd</td><td>Knit, decrease. No purling, no double-pointed needles.</td></tr>
<tr><td><a href="#stocking">Mini stocking</a></td><td>1 to 1.5 h</td><td>25 to 35 yd</td><td>Knit, purl, cast on at the edge, k2tog and ssk, seaming.</td></tr>
<tr><td>Ball (writer above)</td><td>45 min to 1 h 15 min</td><td>25 to 35 yd</td><td>Knitting in the round, increases, decreases, stuffing.</td></tr></tbody></table></div>
<p>Making a batch to give away? Trees are quickest; mini stockings hold a gift card or a few sweets, which makes them a good teacher or neighbour gift.</p>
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
<h2 id="stocking">Mini stocking ornament (flat, no heel turn)</h2>
<p>This little stocking is about 2.5 in wide at the leg and 5 in tall in worsted yarn with 4 mm (US 6) straight needles, big enough for a gift card. It's knitted flat in two pieces with no heel turn: you add a few stitches at one edge for the foot, then decrease at both edges to round the heel and toe. You need about 25 to 35 yards of red and 5 yards of white (our estimates).</p>
<div class="gq-figs one"><figure class="gq-fig"><div>{_ko_stk_svg()}<figcaption><strong>The two pieces.</strong> Our own drawing: piece B is the mirror image of piece A, so the toes point the same way when you sew them together.</figcaption></div></figure></div>
<ol><li><strong>Cuff:</strong> with white, cast on 12 stitches. Knit 8 rows (garter stitch).</li>
<li><strong>Leg:</strong> change to red. Work stockinette (knit the right-side rows, purl the wrong-side rows), starting with a knit row.</li>
<li><strong>Toe stitches, piece A:</strong> on stockinette row 15 (a knit row), knit across, then cast on 6 more stitches at the end with a backward loop cast on (18).</li>
<li><strong>Toe stitches, piece B:</strong> work the same, but add the 6 stitches at the end of row 16 (a purl row) instead. This mirrors the foot.</li>
<li><strong>Foot:</strong> keep going in stockinette until both pieces have 22 stockinette rows, ending with a purl row.</li>
<li><strong>Heel and toe:</strong> next row, k1, ssk, knit to the last 3 stitches, k2tog, k1 (16). Purl 1 row. Repeat these 2 rows twice more (12). Bind off.</li>
<li><strong>Finish:</strong> weave in the ends, lay the pieces wrong sides together with the toes pointing the same way and sew round the sides and bottom with mattress stitch or whip stitch, leaving the top open. Add a 4 in loop of yarn at the heel side of the cuff.</li></ol>
<p>Add a name or initial on the cuff with duplicate stitch, as on our <a href="{href("how-to-knit-a-christmas-stocking.html")}#name">knitted Christmas stocking</a>. For a full-size stocking in any yarn, the <a href="{href("christmas-stocking-calculator.html")}">Christmas stocking calculator</a> works out the stitches.</p>
<h2 id="stripes">How to knit neat stripes on a ball ornament</h2>
<p>Knitting in the round is a spiral, so the first stitch of a new colour sits one round higher than the last stitch of the old one and the stripe has a step. The jogless stripe trick hides it: knit the first round in the new colour as normal. At the start of the second round, slip the first stitch purlwise (with the yarn at the back), then knit the rest of the round. The slipped stitch pulls the old colour up level. Keep the start of the round at the back of the ornament, where the hanging loop doesn't show, and carry the colour not in use loosely up the inside.</p>
<h2 id="fix">Knitted ornament problems and fixes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Problem</th><th>Why</th><th>Fix</th></tr></thead><tbody>
<tr><td>Ladders between the double-pointed needles</td><td>Loose first stitch on each needle</td><td>Pull the first two stitches on each needle snug, or move a stitch or two from one needle to the next every few rounds so the gap moves. Magic loop has the same fix.</td></tr>
<tr><td>Holes at the increases</td><td>Yarn overs or an untwisted M1</td><td>Use kfb, or M1L and M1R with the bar twisted, so there's no hole. See <a href="{href("how-to-increase-knitting.html")}">how to increase in knitting</a>.</td></tr>
<tr><td>Hole at the bottom of the ball</td><td>The 8 cast-on stitches stay open</td><td>Thread the cast-on tail through the cast-on edge, pull tight and sew a stitch across.</td></tr>
<tr><td>Ball looks like an egg</td><td>Too many plain rounds</td><td>Knit 1 or 2 fewer plain rounds in the middle, or roll the ball between your hands to even out the stuffing.</td></tr>
<tr><td>Stuffing shows through</td><td>Needles too big for the yarn</td><td>Go down a needle size, keep your tension firm and use stuffing close to the yarn colour.</td></tr>
<tr><td>Stripe has a step</td><td>Rounds are a spiral</td><td>Use the jogless stripe trick above.</td></tr>
<tr><td>Tree edges look uneven</td><td>Loose edge stitches</td><td>Slip the first stitch of every row knitwise and knit the last, for a neat chain edge. Work the edge decreases one stitch in from the edge.</td></tr>
<tr><td>Tree or stocking curls</td><td>Stockinette rolls; garter can pull</td><td>Steam or wet block it flat and pinned (acrylic: steam gently, don't press). See <a href="{href("how-to-block-knitting-crochet.html")}">how to block knitting</a>.</td></tr></tbody></table></div>
<h2>Ideas for your ornaments</h2>
<ul><li><strong>Stripes and bands:</strong> a white band on red, or gold stripes on green, change colour at the start of a round and carry the yarn up inside the ball.</li>
<li><strong>Fair Isle:</strong> on a 3 or 4 in ball, a simple 2-colour band of dots (1 contrast stitch, 3 main) round the middle looks like a classic bauble.</li>
<li><strong>Personalised:</strong> embroider a name or year on the middle band with backstitch or duplicate stitch: see <a href="{href("how-to-embroider-letters.html")}">how to embroider letters</a>.</li>
<li><strong>Gift toppers:</strong> tie a mini ball or tree to a present instead of a bow, with one of our <a href="{href("christmas-crafts.html")}">Christmas crafts</a> gift tags.</li>
<li><strong>A matching set:</strong> enter the number of ornaments and the writer adds up the yarn for all of them. Mix them with a <a href="{href("how-to-knit-a-christmas-stocking.html")}">knitted Christmas stocking</a> for a handmade mantel.</li></ul>
<p>Crochet too? Our <a href="{href("crochet-christmas-ornament-pattern.html")}">crochet Christmas ornament pattern</a> makes baubles, stars and candy canes, and the <a href="{href("crochet-christmas-tree-pattern.html")}">crochet Christmas tree</a> goes from ornament to tabletop size.</p>
<h2>Selling knitted ornaments</h2>
<p>Ornaments are a classic small seller at December craft fairs: quick to make, light to post and easy to price as sets of 3 or 6. Work out a fair price for your time and yarn with <a href="{href("how-to-price-crochet-items.html")}">how to price handmade items</a> (the calculator works for knitting too) and see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>. Posting them? Check the <a href="{href("etsy-shipping-calculator.html")}#christmas">Christmas shipping deadlines</a>.</p>
<p class="note">Patterns, writer and drawings are our own. Knitting a ball in the round with 8-stitch increase and decrease rounds and a garter triangle tree with edge decreases are standard knitting techniques, checked against free ornament patterns from Handy Little Me, Yarnspirations (Red Heart, Bernat), Gathered and Studio Knit (30 Nov 2026). The mini stocking is our own two-piece flat design; the jogless stripe and ladder fixes are standard methods described by Purl Soho, Handy Little Me and Studio Knit (11 Dec 2026). Gauges follow the Craft Yarn Council stockinette ranges at the firm end. Round counts, yarn and time are estimates: your tension changes them.</p>
</div></div></section>'''
ko_faq = [
    ("How do you knit a Christmas ornament for beginners?", "Start with a flat garter-stitch tree: cast on about 19 stitches in worsted, knit every row and decrease one stitch at each edge every few rows until 3 stitches are left, then knit them together. Add a little trunk and a loop. Next try a ball knitted in the round."),
    ("How do you knit a Christmas ball ornament?", "Cast on 8 stitches and join in the round. Increase 8 stitches on each increase round until you reach the widest point (about 40 stitches for a 3 in ball in worsted), knit a few plain rounds, then decrease 8 stitches on each decrease round. Stuff it, thread the yarn through the last stitches and pull tight."),
    ("How much yarn do I need for a knitted ornament?", "About 25 to 35 yards of worsted for a 3 in ball and 11 to 15 yards for a 5 in flat tree, by our estimates. Mini ornaments use as little as 5 to 17 yards, so they're ideal for scraps."),
    ("Can you knit a ball ornament flat?", "Yes. Work the same stitch counts back and forth in stockinette, knitting the right-side rows and purling the wrong-side rows, then seam the side edges together with mattress stitch before you close the top."),
    ("What needles do I need for a knitted Christmas ball?", "Double-pointed needles or a long circular needle for magic loop, about one size smaller than the yarn label suggests: 4 mm (US 6) for worsted, 3.25 mm (US 3) for DK."),
    ("How long does it take to knit a Christmas ornament?", "About 15 to 45 minutes for a flat tree and 45 minutes to 1 hour 15 minutes for a 3 in ball in worsted, by our estimates. Fingering yarn takes about twice as long."),
    ("How do you knit a mini stocking ornament?", "Knit it flat in two pieces: cast on 12 stitches in white worsted and knit 8 rows for the cuff, then work stockinette in red. On one piece cast on 6 more stitches at the end of row 15, on the other at the end of row 16, so the feet mirror. After 22 rows, decrease at both edges every other row 3 times to 12 stitches, bind off and sew the pieces together. It's about 5 in tall."),
    ("How do you stop the step in knitted stripes?", "Use the jogless stripe trick: knit the first round in the new colour, then at the start of the second round slip the first stitch purlwise and knit on. Keep the start of the round at the back of the ornament."),
    ("Why do I get ladders when knitting on double-pointed needles?", "The first stitch on each needle is looser. Pull the first two stitches on each needle snug, or shift a stitch or two to the next needle every few rounds so the gap doesn't line up."),
    ("Can I sell ornaments knitted from this pattern?", "Yes, you're welcome to sell ornaments you make from it. Please don't share or sell the pattern itself as your own."),
]
SHOP_FOR["knit-christmas-ornament-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-tags", "christmas-gift-planner-budget", "2027-crochet-knitting-planner"]
page("knit-christmas-ornament-pattern.html", "Free Knitted Christmas Ornament Pattern: Ball and Tree",
     "Free knitted Christmas ornament patterns: a writer for a ball and a garter-stitch tree in any size, plus a mini stocking ornament, neat stripes and fixes.",
     ko, ko_faq, "Knitted Christmas ornament pattern", app_name="Knitted Christmas ornament pattern writer")
