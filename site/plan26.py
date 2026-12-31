# ---------------- 29 Nov 2026 run 26: HOW TO CROCHET A HEART + HOW TO KNIT A HEADBAND + CROCHET MUG COZY PATTERN ----------------
# Executed from build.py after plan25.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _m).
# Demand evidence in DEMAND.md (RADAR 29 Nov run 26). Patterns, drawings and wording our own. JS in assets/app.js (cht-*, khb-*, mgc-*).


# ======== HOW TO CROCHET A HEART (mini magic ring heart + flat heart in rows, any size) ========
# Demand: AF1/AE5 'how to crochet a heart for beginners' (SERP 29 Nov: EasyCrochet x2, Green Matters, Treasurie, Red Ted Art, Mary Maxim,
# Superlabelstore, Pocket Yarnlings 5 hearts, Linde Hobby, Skillshare heart keychain, Ribblr 3-minute heart, Ravelry x3; fixed sizes, no size writer).
# Gauge = CYC single crochet ranges (firm end, for a neat heart). Sizes, yarn and time are our estimates.

def _heart_path(cx, cy, w):
    h = w * 0.9; t = cy - h / 2; b = cy + h / 2
    return (f'M{cx:.1f} {b:.1f} C{cx - w * 0.15:.1f} {b - h * 0.2:.1f} {cx - w / 2:.1f} {cy + h * 0.05:.1f} {cx - w / 2:.1f} {t + h * 0.28:.1f} '
            f'C{cx - w / 2:.1f} {t - h * 0.02:.1f} {cx - w * 0.06:.1f} {t - h * 0.04:.1f} {cx:.1f} {t + h * 0.22:.1f} '
            f'C{cx + w * 0.06:.1f} {t - h * 0.04:.1f} {cx + w / 2:.1f} {t - h * 0.02:.1f} {cx + w / 2:.1f} {t + h * 0.28:.1f} '
            f'C{cx + w / 2:.1f} {cy + h * 0.05:.1f} {cx + w * 0.15:.1f} {b - h * 0.2:.1f} {cx:.1f} {b:.1f}Z')


def _cht_svg(step, label):
    P = "#f2c8d8"
    if step == 1:
        s = (f'<circle cx="140" cy="88" r="34" fill="none" stroke="{_INK}" stroke-width="3"/><path d="M106 88 q-30 30 -50 70" fill="none" stroke="{_INK}" stroke-width="3"/>'
             f'<path d="M150 56 l40 -30" stroke="{_GOLD}" stroke-width="5" stroke-linecap="round"/><path d="M174 88 q30 20 56 70" fill="none" stroke="{_BERRY}" stroke-width="3"/>'
             f'<text x="140" y="186" {_T12} text-anchor="middle">make a magic ring, chain 3</text>')
    elif step == 2:
        fan = "".join(f'<path d="M140 120 L{140 + 70 * _m.cos(_m.radians(a)):.1f} {120 - 70 * _m.sin(_m.radians(a)):.1f}" stroke="{_BERRY if a > 90 else _TEAL}" stroke-width="7" stroke-linecap="round"/>' for a in range(100, 190, 14))
        s = (f'{fan}<circle cx="140" cy="120" r="8" fill="none" stroke="{_INK}" stroke-width="3"/>'
             f'<text x="140" y="174" {_T12} text-anchor="middle">3 trebles, then 3 doubles into the ring:</text><text x="140" y="190" {_T12} text-anchor="middle">the first bump of the heart</text>')
    elif step == 3:
        s = (f'<path d="M140 120 L140 176" stroke="{_GOLD}" stroke-width="8" stroke-linecap="round"/><circle cx="140" cy="120" r="8" fill="none" stroke="{_INK}" stroke-width="3"/>'
             + "".join(f'<path d="M140 120 L{140 + 64 * _m.cos(_m.radians(a)):.1f} {120 - 64 * _m.sin(_m.radians(a)):.1f}" stroke="{_BERRY}" stroke-width="6" stroke-linecap="round" opacity=".45"/>' for a in range(100, 190, 14))
             + f'<text x="140" y="40" {_T12} text-anchor="middle">ch 1, one treble (the point), ch 1</text>')
    elif step == 4:
        s = (f'<path d="{_heart_path(140, 96, 130)}" fill="{P}" stroke="{_BERRY}" stroke-width="4"/><circle cx="140" cy="62" r="7" fill="none" stroke="{_INK}" stroke-width="3"/>'
             f'<path d="M140 62 v-28" stroke="{_INK}" stroke-width="2.5"/><text x="140" y="190" {_T12} text-anchor="middle">mirror the first side, slip stitch, pull the tail</text>')
    elif step == 5:
        rows = "".join(f'<rect x="{140 - (3 + 2 * r) * 5}" y="{160 - r * 12}" width="{(3 + 2 * r) * 10}" height="10" rx="3" fill="{_TEAL if r % 2 else _BERRY}"/>' for r in range(8))
        s = (f'{rows}<text x="140" y="190" {_T12} text-anchor="middle">bigger heart: rows of sc from the point up</text>')
    else:
        s = (f'<path d="{_heart_path(140, 98, 150)}" fill="{_BERRY}"/><path d="{_heart_path(140, 98, 150)}" fill="none" stroke="{_GOLD}" stroke-width="3" stroke-dasharray="5 4" transform="translate(0 0)"/>'
             f'<text x="140" y="192" {_T12} text-anchor="middle">split for the two bumps, then sc round the edge</text>')
    return _svg12(s, label)


CHT_STEPS = [(1, "1. Start with a magic ring", "Make a magic ring and chain 3. The chain 3 stands up as the start of the first bump. A small hook for the yarn (about 4 mm for worsted) keeps the heart neat."),
             (2, "2. Make the first bump", "Into the ring, work 3 treble crochet and then 3 double crochet. The tall trebles make the rounded bump; the doubles slope down towards the point."),
             (3, "3. Make the point", "Chain 1, work one treble crochet into the ring, then chain 1 again. This single tall stitch becomes the bottom point of the heart."),
             (4, "4. Mirror and close", "Work 3 double crochet and 3 treble crochet into the ring, chain 3 and slip stitch into the ring. Pull the starting tail firmly: the ring closes and the top dips into a heart."),
             (5, "5. Going bigger", "For a bigger heart, work rows from the point up instead: start with 3 single crochet and add a stitch at each end on two rows out of every three, until it's as wide as you want."),
             (6, "6. Split the top and edge it", "Work each half separately, decreasing at both ends to round the bumps, then single crochet round the whole heart with 3 stitches at the point. The writer gives every row.")]
cht_cards = "".join(f'<figure class="gq-fig"><div>{_cht_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in CHT_STEPS)

cht = top("How to crochet a heart for beginners", "A crochet heart takes minutes and uses scraps: perfect for Valentine's cards, garlands, keyrings and appliques. The tiny heart is made in one magic ring; for any bigger size, the writer below gives every row of a flat heart, how big it will be, and how much yarn and time a batch or a garland needs, in US or UK terms.", "How to crochet a heart") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet a small heart, <strong>make a magic ring</strong>, chain 3, then into the ring work <strong>3 treble, 3 double, ch 1, 1 treble, ch 1, 3 double, 3 treble, ch 3</strong> and slip stitch into the ring. <strong>Pull the tail tight</strong> and the ring closes into a heart about 1.75 in (4.5 cm) wide in worsted yarn, by our estimates. It takes about 3 yards and 5 minutes. For a bigger heart, work rows of single crochet from the point up, then split the top into two bumps: the writer gives every row.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet heart pattern writer</h3>
<div class="row2"><div class="field"><label for="cht-k">Heart</label><select id="cht-k"><option value="mini">Mini heart in a magic ring (one round)</option><option value="rows" selected>Flat heart in rows (any size)</option></select></div>
<div class="field" id="cht-wf"><label for="cht-w">Width (in)</label><input type="number" id="cht-w" value="4" min="2" max="12" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="cht-y">Yarn</label><select id="cht-y"><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky / bulky (5)</option><option value="6">Super bulky (6)</option></select></div>
<div class="field"><label for="cht-t">Terms</label><select id="cht-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
<div class="row2"><div class="field"><label for="cht-n">How many hearts</label><input type="number" id="cht-n" value="1" min="1" max="500" step="1" inputmode="numeric"></div>
<div class="field"><label for="cht-gl">Garland length (ft, optional)</label><input type="number" id="cht-gl" placeholder="e.g. 6" min="1" max="60" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="cht-g">Your swatch: sc per 4 in (optional)</label><input type="number" id="cht-g" placeholder="leave blank for a typical gauge" min="5" max="30" step="0.5" inputmode="decimal"></div><div class="field"></div></div>
</div><div class="result" aria-live="polite" id="cht-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a heart, step by step</h2>
<div class="gq-figs">{cht_cards}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> any scraps. Worsted acrylic or cotton is easiest to see; cotton gives crisp hearts for cards and garlands, and red, pink and white suit Valentine's Day.</li>
<li><strong>Hook:</strong> a size smaller than the yarn label suggests keeps the stitches tight and the shape clear: about 4 mm (G-6) for worsted, 3.5 mm (E-4) for DK and 5.5 mm (I-9) for chunky.</li>
<li><strong>Also:</strong> a tapestry needle and scissors. Twine or a long chain for a garland.</li></ul>
<p>Not sure of the stitches? See <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a> (treble is the tallest one there) and <a href="{href("how-to-crochet-magic-ring.html")}">how to make a magic ring</a>. The flat heart uses <a href="{href("how-to-crochet-increase.html")}">increases</a> and <a href="{href("how-to-crochet-decrease.html")}">sc2tog decreases</a>.</p>
<h2>Crochet heart sizes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Use</th><th>Width</th><th>Which heart</th></tr></thead><tbody>
<tr><td>Card topper, garland, keyring</td><td>1.25 to 2.5 in</td><td>Mini heart (size set by the yarn)</td></tr>
<tr><td>Applique for a hat, bag or blanket</td><td>2.5 to 4 in</td><td>Flat heart in DK or worsted</td></tr>
<tr><td>Coaster</td><td>4 to 5 in</td><td>Flat heart in cotton worsted</td></tr>
<tr><td>Cushion front or wall hanging</td><td>8 to 12 in</td><td>Flat heart in chunky or super bulky</td></tr></tbody></table></div>
<p>Mini heart sizes are our estimates with the hook one size down. A puffy amigurumi heart is two flat hearts sewn together with a little stuffing between them: make two with the writer, then single crochet round both layers at once.</p>
<h2>Why doesn't my crochet heart look like a heart?</h2>
<ul><li><strong>The top won't dip:</strong> the magic ring isn't pulled tight, or the stitches didn't go over the tail. Pull the short end firmly.</li>
<li><strong>The point is round:</strong> make sure the bottom is one treble between two chain 1s, and pull the edging tight at the point (3 sc in that one stitch).</li>
<li><strong>Lopsided:</strong> count both sides of the mini heart (3 treble, 3 double each side), and in the flat heart, check each row grows by exactly 2.</li>
<li><strong>Curling:</strong> your hook is too small for the flat heart, or you crochet tightly. Go up a hook size, or <a href="{href("how-to-block-knitting-crochet.html")}">block it</a> flat.</li></ul>
<h2>Valentine's crochet heart ideas</h2>
<p>String mini hearts on a chain or twine for a garland (the writer works out how many), sew one to a card or a gift bag, add a keyring loop, or stitch a row of them onto a <a href="{href("how-to-crochet-a-blanket.html")}">blanket</a> border. Selling hearts at a craft fair? Price a batch with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>, and see <a href="{href("crochet-knitting-gift-planner.html")}">the handmade gift planner</a> for more quick makes.</p>
<p class="note">Steps, writer and drawings are our own. The mini heart is a traditional magic ring heart; method checked against EasyCrochet, Treasurie, Red Ted Art and Mary Maxim beginner heart tutorials (29 Nov 2026). Gauge from the Craft Yarn Council single crochet ranges. Stitch counts are exact for your gauge; finished size, yarn and time are estimates.</p>
</div></div></section>'''
cht_faq = [
    ("How do you crochet a heart for beginners?", "Make a magic ring and chain 3. Into the ring work 3 treble, 3 double, chain 1, 1 treble, chain 1, 3 double, 3 treble, chain 3, then slip stitch into the ring and pull the tail tight. The ring closes into a small heart."),
    ("How big is a magic ring crochet heart?", "About 1.75 in (4.5 cm) wide in worsted yarn with a 4 mm hook, about 1.25 in in DK and about 2.5 in in chunky, by our estimates."),
    ("How do you crochet a bigger heart?", "Work it flat in rows from the point: start with 3 single crochet, increase one stitch at each end on two rows out of three until it's as wide as you want, then split the top into two halves, decrease at both ends to round each bump, and single crochet round the edge."),
    ("How much yarn does a crochet heart take?", "About 3 yards of worsted for a mini heart and roughly 10 to 15 yards for a 4 in flat heart, by our estimates. The writer works it out for any size and number."),
    ("How long does it take to crochet a heart?", "About 5 minutes for a mini heart once you know the stitches, and 15 to 25 minutes for a 4 in flat heart with its edging."),
    ("How do you make a crochet heart garland?", "Make mini hearts and string them on a chain, twine or ribbon, spacing them about 2 in apart. A 6 ft garland takes about 18 small worsted hearts."),
]
exec((ROOT / "rec84.py").read_text())  # 31 Dec run 84: stitch map + US/UK terms, 3 mini sizes, which heart, puffy/amigurumi, Valentine projects, problems table, how-we-checked
SHOP_FOR["how-to-crochet-a-heart.html"] = ["kids-valentine-cards-classroom", "crochet-knitting-pricing-calculator", "2027-crochet-knitting-planner", "yarn-stash-tracker"]
page("how-to-crochet-a-heart.html", "How to Crochet a Heart for Beginners (Any Size, Free)",
     "How to crochet a heart: a mini magic ring heart in six drawn steps, plus a writer for a flat heart in any size with yarn, time and garland counts.",
     cht, cht_faq, "How to crochet a heart", app_name="Crochet heart pattern writer")


# ======== HOW TO KNIT A HEADBAND / EAR WARMER ========
# Demand: AF2 'how to knit a headband ear warmer for beginners' (SERP 29 Nov: Dummies, Crochet Crowd learn-to-knit ear warmer, Marly Bird
# twisted headband, Love Life Yarn simple headband x2, AllFreeKnitting double thick, Montana Homesteader kids, Briana K honeycomb, Ravelry x7; no size writer).
# Head sizes = Craft Yarn Council head chart (as on our hat size chart). Gauge = CYC knit ranges (mid). Yarn and time our estimates.

def _khb_svg(step, label):
    if step == 1:
        s = ("".join(f'<path d="M{50 + i * 18} 120 q9 -22 18 0" fill="none" stroke="{_BERRY}" stroke-width="5"/>' for i in range(10))
             + f'<path d="M40 128 h210" stroke="{_WOOD}" stroke-width="7" stroke-linecap="round"/><text x="140" y="176" {_T12} text-anchor="middle">cast on the width of the band</text>')
    elif step == 2:
        s = ("".join(f'<path d="M60 {44 + j * 12} q10 6 20 0 q10 -6 20 0 q10 6 20 0 q10 -6 20 0 q10 6 20 0 q10 -6 20 0 q10 6 20 0 q10 -6 20 0" fill="none" stroke="{_TEAL if j % 2 else _BERRY}" stroke-width="4"/>' for j in range(9))
             + f'<text x="140" y="176" {_T12} text-anchor="middle">knit every row (garter stitch) until it</text><text x="140" y="192" {_T12} text-anchor="middle">stretches snugly round the head</text>')
    elif step == 3:
        s = ("".join(f'<rect x="{46 + i * 24}" y="40" width="10" height="110" rx="4" fill="{_BERRY}"/><rect x="{58 + i * 24}" y="40" width="10" height="110" rx="4" fill="{_BERRY}"/>' for i in range(8))
             + f'<text x="140" y="176" {_T12} text-anchor="middle">or 2x2 rib in the round: knit 2, purl 2</text>')
    elif step == 4:
        s = (f'<path d="M40 70 h90 q22 0 22 22 v0 q0 22 -22 22 h-90" fill="none" stroke="{_TEAL}" stroke-width="16"/>'
             f'<path d="M240 70 h-90 q-22 0 -22 22 v0 q0 22 22 22 h90" fill="none" stroke="{_BERRY}" stroke-width="16" opacity=".9"/>'
             f'<text x="140" y="170" {_T12} text-anchor="middle">twist: fold each end in half and hook</text><text x="140" y="186" {_T12} text-anchor="middle">the folds inside each other</text>')
    elif step == 5:
        s = (f'<rect x="90" y="50" width="100" height="80" rx="6" fill="{_TEAL}" opacity=".85"/>'
             + "".join(f'<path d="M{100 + i * 10} 46 l6 88" stroke="{_GOLD}" stroke-width="2.5"/>' for i in range(9))
             + f'<text x="140" y="170" {_T12} text-anchor="middle">sew through all four layers</text>')
    else:
        s = (f'<ellipse cx="140" cy="96" rx="92" ry="56" fill="none" stroke="{_BERRY}" stroke-width="22"/><path d="M128 40 q12 14 24 0 M128 52 q12 14 24 0" stroke="{_GOLD}" stroke-width="4" fill="none"/>'
             f'<text x="140" y="186" {_T12} text-anchor="middle">turn so the twist sits at the front</text>')
    return _svg12(s, label)


KHB_STEPS = [(1, "1. Cast on", "Cast on the number of stitches the writer gives you: that sets the width of the band (about 3.5 to 4 in for an adult). A long-tail cast on gives a neat, stretchy edge."),
             (2, "2. Knit the strip", "For the easiest headband, knit every row (garter stitch). It's stretchy, lies flat and looks the same on both sides. Keep going until the strip, gently stretched, fits snugly round the head."),
             (3, "3. Or knit it ribbed in the round", "For a classic ribbed ear warmer, cast on the head size instead, join in the round and work knit 2, purl 2 until it's as wide as you want. There's no seam at all."),
             (4, "4. Twist the ends (optional)", "For the popular twisted look, bind off and lay the strip in a ring. Fold each end in half lengthwise and hook one fold inside the other so the ends interlock."),
             (5, "5. Sew it together", "With the yarn tail, sew through all four layers along the join with small stitches, back and forth twice, so it's firm. For a plain band, just sew the two ends together flat."),
             (6, "6. Finish", "Weave in the ends and turn the band so the twist or the seam sits where you want it. An adult headband takes about an evening or two in worsted yarn.")]
khb_cards = "".join(f'<figure class="gq-fig"><div>{_khb_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in KHB_STEPS)

KHB_OPTS = ('<option value="17">Baby 6-12 months (head 17 in)</option><option value="18.5">Toddler 1-3 years (head 18.5 in)</option><option value="20">Child 3-10 years (head 20 in)</option>'
            '<option value="21">Teen (head 21 in)</option><option value="22" selected>Adult average (head 22 in)</option><option value="23.5">Adult large (head 23.5 in)</option><option value="own">My own head measurement</option>')

khb = top("How to knit a headband (ear warmer) for beginners", "A knitted headband is a perfect first project and a quick gift: one strip, no shaping, finished with a plain seam or the popular twist. Every step is drawn below, and the writer gives the cast on, rows or rounds and yarn for any head size and yarn, in garter stitch, seed stitch or 2x2 rib.", "How to knit a headband") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to knit an easy headband, <strong>cast on about 16 stitches</strong> in worsted yarn on 5 mm (US 8) needles (about 3.5 in wide), <strong>knit every row</strong> until the strip is about <strong>20 in long</strong> for an average 22 in adult head (it should stretch snugly round), then bind off and <strong>sew the ends together</strong>, or fold and interlock them first for a twist. It takes roughly 65 to 95 yards and 2 to 4 hours in garter stitch, by our estimates.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Knit headband pattern writer</h3>
<div class="row2"><div class="field"><label for="khb-z">Size</label><select id="khb-z">{KHB_OPTS}</select></div>
<div class="field" id="khb-ownf" hidden><label for="khb-hc">Head circumference (in)</label><input type="number" id="khb-hc" value="22" min="13" max="26" step="0.25" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="khb-s">Style</label><select id="khb-s"><option value="garter" selected>Garter strip, plain seam (easiest)</option><option value="twist">Garter strip with a twist</option><option value="seed">Seed stitch strip with a twist</option><option value="rib">2x2 rib in the round (no seam)</option></select></div>
<div class="field"><label for="khb-y">Yarn</label><select id="khb-y"><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky / bulky (5)</option><option value="6">Super bulky (6)</option></select></div></div>
<div class="row2"><div class="field"><label for="khb-w">Band width (in)</label><input type="number" id="khb-w" placeholder="leave blank for the usual width" min="1.5" max="7" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="khb-g">Your swatch: stitches per 4 in (optional)</label><input type="number" id="khb-g" placeholder="leave blank for a typical gauge" min="6" max="32" step="0.5" inputmode="decimal"></div></div>
</div><div class="result" aria-live="polite" id="khb-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to knit a headband, step by step</h2>
<div class="gq-figs">{khb_cards}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> a soft worsted or chunky wool, wool blend or acrylic. A headband needs stretch, so avoid 100% cotton. A 100 g skein of worsted (about 200 yd) makes two or three.</li>
<li><strong>Needles:</strong> straight needles for the strips: about 5 mm (US 8) for worsted, 6.5 mm (US 10.5) for chunky. For the ribbed version, a 16 in circular needle a size smaller (see <a href="{href("how-to-knit-in-the-round.html")}">how to knit in the round</a>).</li>
<li><strong>Also:</strong> a tapestry needle and scissors.</li></ul>
<p>Brand new to knitting? Start with <a href="{href("how-to-cast-on-knitting.html")}">how to cast on</a>, <a href="{href("how-to-knit-and-purl.html")}">how to knit and purl</a> and <a href="{href("how-to-bind-off-knitting.html")}">how to bind off</a>, then <a href="{href("how-to-weave-in-ends.html")}">weave in the ends</a>.</p>
<h2>Headband size chart</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Size</th><th>Head</th><th>Strip length (garter)</th><th>Width</th></tr></thead><tbody>
<tr><td>Baby 6-12 months</td><td>17 in</td><td>about 15.25 in</td><td>2 to 2.5 in</td></tr>
<tr><td>Toddler</td><td>18.5 in</td><td>about 16.75 in</td><td>2.5 in</td></tr>
<tr><td>Child</td><td>20 in</td><td>about 18 in</td><td>3 in</td></tr>
<tr><td>Teen</td><td>21 in</td><td>about 19 in</td><td>3.5 in</td></tr>
<tr><td>Adult average</td><td>22 in</td><td>about 19.75 in</td><td>3.5 to 4 in</td></tr>
<tr><td>Adult large</td><td>23.5 in</td><td>about 21.25 in</td><td>4 in</td></tr></tbody></table></div>
<p>Head sizes are the Craft Yarn Council averages (see our <a href="{href("hat-size-chart.html")}">hat size chart</a>). The strip is about 10% shorter than the head so it hugs without slipping; ribbed bands are cast on about 15% smaller because rib pulls in. Widths are typical choices, not rules: go wider to cover the ears fully.</p>
<h2>Which headband style should I knit?</h2>
<ul><li><strong>Garter strip:</strong> only the knit stitch, so it's the best very first project. Stretchy and reversible.</li>
<li><strong>Twisted headband:</strong> the same strip with the ends interlocked before sewing. It looks fancy but adds only five minutes, and hides the seam.</li>
<li><strong>Seed stitch:</strong> knit 1, purl 1, with the stitches swapped each row. A pebbly, firm fabric that shows the twist beautifully. Practise it on our <a href="{href("knit-stitch-patterns.html")}">knit stitch patterns</a> page.</li>
<li><strong>2x2 rib in the round:</strong> the classic ear warmer. Very stretchy, no seam, and it fits a range of heads.</li></ul>
<h2>Why is my knitted headband too loose or too tight?</h2>
<p>Usually gauge. If you knit loosely, the strip grows longer than you expect for the stitches you cast on: always try it round the head before you bind off, stretched gently, and stop when it's snug. Too tight round the ears? Add an inch. For a band that's too wide, bind off and start again with fewer stitches: the width can't be changed later. Want a hat instead? See <a href="{href("how-to-knit-a-hat.html")}">how to knit a hat</a>, or crochet the <a href="{href("crochet-headband-pattern.html")}">crochet ear warmer</a> version. Give it with a matching <a href="{href("how-to-knit-a-cowl.html")}">knitted cowl</a> as a set.</p>
<p class="note">Steps, writer and drawings are our own. Head sizes from the Craft Yarn Council head and hat chart; gauge from the Craft Yarn Council knitting ranges. Construction checked against Dummies, Marly Bird's twisted headband, Love Life Yarn and The Crochet Crowd learn-to-knit ear warmer (29 Nov 2026). Stitch counts are exact for your gauge; rows, yarn and time are estimates.</p>
</div></div></section>'''
khb_faq = [
    ("How do you knit a headband for beginners?", "Cast on about 16 stitches in worsted yarn on 5 mm needles, knit every row until the strip stretches snugly round the head (about 20 in for an adult), bind off and sew the two short ends together. Fold and interlock the ends before sewing for a twist."),
    ("How many stitches do I cast on for a knitted headband?", "Multiply the width you want by your stitches per inch. For a 3.5 in band in worsted at about 18 stitches per 4 in, cast on 16. For a ribbed ear warmer in the round, cast on about 84 stitches for an adult head in worsted."),
    ("How long should a knitted headband be?", "About 10% shorter than the head, because it stretches: about 19.75 in for an average 22 in adult head and 18 in for a child."),
    ("How much yarn do I need to knit a headband?", "Roughly 65 to 95 yards of worsted for an adult garter headband, or 45 to 65 yards for a ribbed ear warmer, by our estimates. A 100 g skein of worsted (about 200 yd) makes two or three."),
    ("How do you knit a twisted headband?", "Knit a straight strip, bind off, then fold each short end in half lengthwise and hook one fold inside the other so they interlock. Sew through all four layers and turn the band so the twist sits at the front."),
    ("What is the best stitch for a knitted ear warmer?", "Garter stitch is easiest and stretchy, seed stitch shows a twist well, and 2x2 rib in the round is the classic stretchy ear warmer with no seam."),
]
exec((ROOT / "rec73.py").read_text())  # 30 Dec run 73: best stitch table + curl drawing, join table, leftover-yarn check, problems table, how-we-checked
SHOP_FOR["how-to-knit-a-headband.html"] = ["2027-crochet-knitting-planner", "crochet-knitting-pricing-calculator", "christmas-gift-tags", "yarn-stash-tracker"]
page("how-to-knit-a-headband.html", "How to Knit a Headband for Beginners (Any Size, Free)",
     "How to knit a headband or ear warmer: six drawn steps, a size chart and a pattern writer for garter, twist, seed or 2x2 rib in any size and yarn.",
     khb, khb_faq, "How to knit a headband", app_name="Knit headband pattern writer")


# ======== CROCHET MUG COZY PATTERN (fits any mug) ========
# Demand: AF3 'crochet mug cozy pattern free' (SERP 29 Nov: Annie's beginner mug cozy, A Crocheted Simplicity, Handy Little Me cup cozy printable,
# The Works UK, Yarnspirations Bernat Cuppa + Red Heart granny mug hugs, Ravelry x10 listings; fixed one-mug sizes, no fit writer).
# Fit: wrap = circumference - handle gap, height as chosen. Gauge = CYC crochet ranges (firm end). Yarn and time our estimates.

def _mgc_svg(step, label):
    M, C = "#e9eef2", "#f2c8d8"
    mug = (f'<rect x="80" y="40" width="110" height="130" rx="10" fill="{M}" stroke="{_INK}" stroke-width="3"/>'
           f'<path d="M190 70 q44 0 44 34 q0 34 -44 34" fill="none" stroke="{_INK}" stroke-width="9"/>')
    if step == 1:
        s = (mug + f'<path d="M76 100 h118" stroke="{_GOLD}" stroke-width="3" stroke-dasharray="6 4"/><path d="M76 92 l-8 8 l8 8" fill="none" stroke="{_GOLD}" stroke-width="3"/>'
             f'<text x="140" y="192" {_T12} text-anchor="middle">measure round the mug, then the handle gap</text>')
    elif step == 2:
        s = ("".join(f'<circle cx="{40 + i * 13}" cy="120" r="5.5" fill="none" stroke="{_INK}" stroke-width="2"/>' for i in range(16))
             + f'<text x="140" y="80" {_T12} text-anchor="middle">chain the length (round the mug,</text><text x="140" y="96" {_T12} text-anchor="middle">minus the handle gap)</text>')
    elif step == 3:
        s = ("".join(f'<rect x="{36 + i * 13}" y="{56 + j * 18}" width="10" height="14" rx="3" fill="{_BERRY if j % 2 == 0 else _TEAL}"/>' for i in range(16) for j in range(5))
             + f'<text x="140" y="172" {_T12} text-anchor="middle">work rows until it\'s as tall as the cozy</text>')
    elif step == 4:
        s = (f'<rect x="40" y="56" width="150" height="90" fill="{_TEAL}" opacity=".85"/><path d="M190 66 h52 q8 0 8 8 v4 q0 8 -8 8 h-52" fill="{_BERRY}"/><path d="M190 116 h52 q8 0 8 8 v4 q0 8 -8 8 h-52" fill="{_BERRY}"/>'
             f'<circle cx="234" cy="76" r="5" fill="#fff"/><circle cx="234" cy="126" r="5" fill="#fff"/><text x="140" y="176" {_T12} text-anchor="middle">two straps with button loops at one end</text>')
    elif step == 5:
        s = (f'<rect x="40" y="56" width="150" height="90" fill="{_TEAL}" opacity=".85"/><circle cx="58" cy="76" r="9" fill="{_GOLD}" stroke="{_INK}" stroke-width="2"/><circle cx="58" cy="126" r="9" fill="{_GOLD}" stroke="{_INK}" stroke-width="2"/>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">sew two buttons on the other end</text>')
    else:
        s = (mug + f'<rect x="80" y="74" width="110" height="64" fill="{C}" stroke="{_BERRY}" stroke-width="4"/><path d="M190 84 h30 M190 128 h30" stroke="{_BERRY}" stroke-width="8"/>'
             f'<circle cx="96" cy="88" r="6" fill="{_GOLD}"/><circle cx="96" cy="124" r="6" fill="{_GOLD}"/><text x="140" y="192" {_T12} text-anchor="middle">straps pass behind the handle and button on</text>')
    return _svg12(s, label)


MGC_STEPS = [(1, "1. Measure the mug", "Wrap a tape measure round the mug where the cozy will sit, and measure the gap between the two sides of the handle. The writer takes both and works out the length."),
             (2, "2. Chain the length", "Chain the number the writer gives you: that's the distance round the mug minus the handle gap. Use a loose, even chain."),
             (3, "3. Work the rows", "Work rows of single crochet, half double or moss stitch along the chain until the piece is as tall as you want the cozy, usually 2.5 to 3.5 in. Try it on the mug as you go."),
             (4, "4. Add two straps", "At one short end, make a strap at the top and another at the bottom: chain across the handle gap, work back along the chain, and finish with a small chain loop for a button."),
             (5, "5. Sew on buttons", "Sew two buttons (about 5/8 to 3/4 in) to the other short end, lined up with the strap loops."),
             (6, "6. Fit it on", "Wrap the cozy round the mug with the straps passing behind the handle, and button it up. It slips off for washing the mug.")]
mgc_cards = "".join(f'<figure class="gq-fig"><div>{_mgc_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in MGC_STEPS)

mgc = top("Crochet mug cozy pattern (fits any mug)", "A crochet mug cozy is a one-evening gift that uses less than one small ball of yarn: slip a gift card or a tea bag behind the strap and it's ready to give. Measure your mug, and the writer gives the chain, rows, straps and yarn for a buttoned cozy or a slip-on cup sleeve, in US or UK terms.", "Crochet mug cozy") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> for a standard 11 oz mug (about <strong>10.5 in round</strong> with a <strong>1.5 in handle gap</strong>), chain about <strong>32 in worsted yarn</strong> with a 5 mm hook (9 in at about 14 single crochet per 4 in), work <strong>rows of single crochet until it's 3 in tall</strong>, then add <strong>two chain straps with button loops</strong> at one end and two buttons on the other. It takes roughly 25 to 40 yards and about an hour, by our estimates.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Mug cozy pattern writer</h3>
<div class="row2"><div class="field"><label for="mgc-c">Round the mug (in)</label><input type="number" id="mgc-c" value="10.5" min="6" max="20" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="mgc-h">Cozy height (in)</label><input type="number" id="mgc-h" value="3" min="1.5" max="7" step="0.25" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="mgc-k">Style</label><select id="mgc-k"><option value="btn" selected>Buttoned wrap (mug with a handle)</option><option value="slv">Slip-on sleeve (cup or tumbler, no handle)</option></select></div>
<div class="field" id="mgc-gf"><label for="mgc-gap">Handle gap (in)</label><input type="number" id="mgc-gap" value="1.5" min="0.5" max="4" step="0.25" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="mgc-s">Stitch</label><select id="mgc-s"><option value="sc" selected>Single crochet (firmest)</option><option value="hdc">Half double crochet (quickest)</option><option value="moss">Moss / linen stitch</option></select></div>
<div class="field"><label for="mgc-y">Yarn</label><select id="mgc-y"><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky / bulky (5)</option></select></div></div>
<div class="row2"><div class="field"><label for="mgc-t">Terms</label><select id="mgc-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div>
<div class="field"><label for="mgc-g">Your swatch: stitches per 4 in (optional)</label><input type="number" id="mgc-g" placeholder="leave blank for a typical gauge" min="5" max="30" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="mgc-n">How many cozies</label><input type="number" id="mgc-n" value="1" min="1" max="200" step="1" inputmode="numeric"></div><div class="field"></div></div>
</div><div class="result" aria-live="polite" id="mgc-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a mug cozy, step by step</h2>
<div class="gq-figs">{mgc_cards}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> about 25 to 40 yards of worsted for a standard mug. Cotton is the classic choice: it handles heat and washes well. Acrylic is fine too and comes in more colours.</li>
<li><strong>Hook:</strong> a size smaller than usual makes a firm cozy that stands up: about 5 mm (H-8) for worsted, 4 mm (G-6) for DK.</li>
<li><strong>Two buttons</strong> about 5/8 to 3/4 in (16 to 19 mm), a tapestry needle and scissors.</li></ul>
<p>New to crochet? Learn the stitches in <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a> and count your chain with the <a href="{href("foundation-chain-calculator.html")}">foundation chain calculator</a>. Sewing buttons? See <a href="{href("how-to-sew-a-button.html")}">how to sew on a button</a>.</p>
<h2>Mug sizes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Mug</th><th>Round the mug (about)</th><th>Cozy height</th></tr></thead><tbody>
<tr><td>Espresso cup</td><td>7 in</td><td>1.5 to 2 in</td></tr>
<tr><td>Standard 11 oz mug</td><td>10 to 10.5 in</td><td>2.5 to 3 in</td></tr>
<tr><td>Large 15 oz mug</td><td>11 to 11.5 in</td><td>3 to 3.5 in</td></tr>
<tr><td>Takeaway coffee cup</td><td>9 to 10 in</td><td>2.5 to 3 in</td></tr>
<tr><td>Mason jar or tumbler</td><td>9.5 to 11 in</td><td>3 to 4 in</td></tr></tbody></table></div>
<p>Typical sizes from common mugs we measured: always measure yours, because mugs vary. A tapered cup or tumbler is wider at the top: measure halfway up, or work the sleeve in rounds and add one stitch at each end of a round every few rounds.</p>
<h2>Why doesn't my mug cozy fit?</h2>
<ul><li><strong>Too loose:</strong> the wrap is your exact measurement and the straps pull it snug round the handle. If it's still loose, move the buttons in or shorten the straps.</li>
<li><strong>Too tight to close:</strong> make the strap chains longer, or use a smaller button.</li>
<li><strong>Floppy:</strong> use cotton and a smaller hook, or single crochet instead of half double.</li>
<li><strong>Edges wavy:</strong> the chain was tight: chain with a hook one size bigger, then switch back.</li></ul>
<h2>Gift and selling ideas</h2>
<p>Mug cozies are one of the top quick handmade gifts: tuck a gift card, a tea bag or a hot chocolate sachet behind the strap. Making a few for Christmas? Plan them with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>, or price a batch for a craft fair with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>. Pair one with a <a href="{href("how-to-crochet-a-dishcloth.html")}">crochet dishcloth</a> for a cosy kitchen set, add a <a href="{href("how-to-crochet-a-heart.html")}">small crochet heart</a> on the front, or make a set of <a href="{href("crochet-coaster-pattern.html")}">matching coasters</a>.</p>
<p class="note">Pattern, writer and drawings are our own. Construction (a strip with button straps) checked against Annie's beginner mug cozy, A Crocheted Simplicity and Handy Little Me cup cozy patterns (29 Nov 2026); gauge from the Craft Yarn Council crochet ranges. Mug sizes are typical; stitch counts are exact for your gauge; yarn and time are estimates.</p>
</div></div></section>'''
mgc_faq = [
    ("How do you crochet a mug cozy?", "Measure round the mug and the gap at the handle. Chain the difference, work rows of single crochet until it's about 3 in tall, then add two chain straps with button loops at one end and sew two buttons on the other. The straps pass behind the handle."),
    ("How many chains for a crochet mug cozy?", "For a standard 10.5 in mug with a 1.5 in handle gap in worsted at about 14 single crochet per 4 in, about 32 chains (9 in). The writer works it out for any mug and yarn."),
    ("How much yarn do I need for a mug cozy?", "About 25 to 40 yards of worsted yarn for a standard mug, by our estimates. One 50 g ball of cotton makes two or three."),
    ("What yarn is best for a mug cozy?", "Worsted weight cotton: it's firm, handles heat and washes well. Acrylic works too."),
    ("How long does it take to crochet a mug cozy?", "About 45 minutes to 1.5 hours for most crocheters, including the straps and buttons, by our estimates."),
    ("How do you make a cup cozy for a cup without a handle?", "Work a slip-on sleeve: chain the distance round the cup, join into a ring, and crochet rounds until it's tall enough. Make it slightly smaller than the cup so it grips."),
]
SHOP_FOR["crochet-mug-cozy-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-planner-budget", "christmas-gift-tags", "small-business-pricing-inventory-spreadsheet"]
page("crochet-mug-cozy-pattern.html", "Free Crochet Mug Cozy Pattern (Fits Any Mug)",
     "Free crochet mug cozy pattern: six drawn steps and a writer that fits any mug or cup, with chains, rows, button straps and yarn, in US or UK terms.",
     mgc, mgc_faq, "Crochet mug cozy", app_name="Mug cozy pattern writer")
