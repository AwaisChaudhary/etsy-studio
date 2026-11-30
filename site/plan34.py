# ---------------- 30 Nov 2026 run 34: CROCHET SNOWMAN PATTERN (ornament to jumbo writer) ----------------
# Executed from build.py after plan33.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27/_ring27/_m27
# from plan27, _RED31/_GRN31 from plan31, _WHT32 from plan32).
# Indexing-first rule (DEMAND.md 29 Nov): this is the run's only NEW page; the rest of the run improves existing pages
# (angel ornament H2 on /crochet-christmas-ornament-pattern, internal links from amigurumi/Christmas pages).
# Demand: 'crochet snowman pattern free easy' / 'amigurumi snowman' / 'crochet snowman ornament' (SERP 30 Nov: Mariska Vos, EasyCrochet
# roundup 'free crochet snowman patterns', Gathered free amigurumi snowman, Prym amigurumi snowman, MJ's Off The Hook rustic + jumbo snowman,
# Desert Blossom Crafts snowman ornament, Crochet 365 Knit Too, Repeat Crafter Me, Sweet Softies x2, Briana K Designs, Lion Brand snowman
# ornament, Cuddly Stitches, Ribblr x4, Ravelry x12; every one a single fixed size, no writer for size, yarn or a 2/3-ball body).
# Construction: stacked amigurumi spheres (6 stitches added per round, the same number of plain rounds, decrease 6 per round) are standard
# amigurumi technique; the flat back-loop base, cone nose, chain scarf and top hat/beanie are our own simple versions.
# Gauges = tight sc per inch used by our other amigurumi writers (CYC crochet ranges, firm end). Yarn and time are our estimates.
# JS in assets/app.js (csn-*).

_ORG34, _BLK34 = "#e8742a", "#2a2a33"


def _snowman34(cx, by, s=1.0, hat="top", scarf=None):
    scarf = scarf or _RED31
    rb, rh = 40 * s, 27 * s
    yb, yh = by - rb, by - 2 * rb - rh + 8 * s
    g = (f'<ellipse cx="{cx}" cy="{by + 2}" rx="{rb * 0.9:.1f}" ry="{5 * s:.1f}" fill="#000" opacity=".08"/>'
         f'<circle cx="{cx}" cy="{yb:.1f}" r="{rb:.1f}" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.8"/>'
         f'<circle cx="{cx}" cy="{yh:.1f}" r="{rh:.1f}" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.8"/>')
    g += "".join(f'<circle cx="{cx}" cy="{yb - rb * f:.1f}" r="{3.2 * s:.1f}" fill="{_BLK34}"/>' for f in (0.45, 0.1, -0.25))
    g += (f'<circle cx="{cx - 9 * s:.1f}" cy="{yh - 5 * s:.1f}" r="{2.8 * s:.1f}" fill="{_BLK34}"/><circle cx="{cx + 9 * s:.1f}" cy="{yh - 5 * s:.1f}" r="{2.8 * s:.1f}" fill="{_BLK34}"/>'
          f'<path d="M{cx:.1f} {yh + 1 * s:.1f} l{18 * s:.1f} {4 * s:.1f} l{-18 * s:.1f} {4 * s:.1f}z" fill="{_ORG34}" stroke="{_INK}" stroke-width="1"/>')
    ny = yh + rh - 5 * s
    g += (f'<path d="M{cx - rh * 0.9:.1f} {ny:.1f} Q{cx} {ny + 9 * s:.1f} {cx + rh * 0.9:.1f} {ny:.1f} L{cx + rh * 0.9:.1f} {ny + 8 * s:.1f} Q{cx} {ny + 17 * s:.1f} {cx - rh * 0.9:.1f} {ny + 8 * s:.1f}Z" fill="{scarf}" stroke="{_INK}" stroke-width="1.2"/>'
          f'<path d="M{cx + 8 * s:.1f} {ny + 10 * s:.1f} l{4 * s:.1f} {24 * s:.1f} l{9 * s:.1f} {-2 * s:.1f} l{-4 * s:.1f} {-22 * s:.1f}z" fill="{scarf}" stroke="{_INK}" stroke-width="1.2"/>')
    ty = yh - rh + 4 * s
    if hat == "top":
        g += (f'<rect x="{cx - 26 * s:.1f}" y="{ty - 5 * s:.1f}" width="{52 * s:.1f}" height="{7 * s:.1f}" rx="{3 * s:.1f}" fill="{_BLK34}"/>'
              f'<rect x="{cx - 16 * s:.1f}" y="{ty - 30 * s:.1f}" width="{32 * s:.1f}" height="{26 * s:.1f}" rx="{2 * s:.1f}" fill="{_BLK34}"/>'
              f'<rect x="{cx - 16 * s:.1f}" y="{ty - 12 * s:.1f}" width="{32 * s:.1f}" height="{5 * s:.1f}" fill="{scarf}"/>')
    else:
        g += (f'<path d="M{cx - rh * 0.95:.1f} {ty + 6 * s:.1f} Q{cx - rh * 0.9:.1f} {ty - 24 * s:.1f} {cx:.1f} {ty - 26 * s:.1f} Q{cx + rh * 0.9:.1f} {ty - 24 * s:.1f} {cx + rh * 0.95:.1f} {ty + 6 * s:.1f}Z" fill="{_TEAL}" stroke="{_INK}" stroke-width="1.4"/>'
              f'<rect x="{cx - rh:.1f}" y="{ty:.1f}" width="{2 * rh:.1f}" height="{8 * s:.1f}" rx="{3 * s:.1f}" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.2"/>'
              f'<circle cx="{cx:.1f}" cy="{ty - 30 * s:.1f}" r="{8 * s:.1f}" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.2"/>')
    arm = f'M{cx - rb * 0.92:.1f} {yb - rb * 0.35:.1f} l{-26 * s:.1f} {-16 * s:.1f} m{9 * s:.1f} {5 * s:.1f} l{-4 * s:.1f} {-9 * s:.1f} M{cx + rb * 0.92:.1f} {yb - rb * 0.35:.1f} l{26 * s:.1f} {-16 * s:.1f} m{-9 * s:.1f} {5 * s:.1f} l{4 * s:.1f} {-9 * s:.1f}'
    g += f'<path d="{arm}" stroke="#8a5a33" stroke-width="{2.6 * s:.1f}" stroke-linecap="round" fill="none"/>'
    return g


def _csn_svg(step, label):
    if step == 1:
        s = (f'<circle cx="140" cy="92" r="40" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.6"/>{_ring27(140, 92, 14, 6, _TEAL)}{_ring27(140, 92, 26, 12, _BERRY)}{_ring27(140, 92, 38, 18, _GOLD)}'
             f'<text x="140" y="176" {_T12} text-anchor="middle">magic ring, then add 6 stitches every round</text>')
    elif step == 2:
        s = (f'<ellipse cx="140" cy="128" rx="58" ry="14" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.6"/>'
             f'<path d="M82 128 Q82 64 140 60 Q198 64 198 128" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.6"/>'
             f'<path d="M84 122 Q140 136 196 122" fill="none" stroke="{_TEAL}" stroke-width="3" stroke-dasharray="5 4"/>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">a back-loop round turns the base up (it stands)</text>')
    elif step == 3:
        s = (f'<circle cx="140" cy="96" r="52" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.6"/><ellipse cx="140" cy="52" rx="20" ry="7" fill="#f1ece0" stroke="{_INK}" stroke-width="1.2"/>'
             + "".join(f'<circle cx="{140 + dx}" cy="{55 + dy}" r="5" fill="#ffffff" stroke="#c9c2b4"/>' for dx, dy in ((-8, -1), (6, -3), (0, 3)))
             + f'<text x="140" y="176" {_T12} text-anchor="middle">plain rounds, then decrease and stuff firmly</text>')
    elif step == 4:
        s = (f'<circle cx="140" cy="128" r="40" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.6"/><circle cx="140" cy="64" r="27" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.6"/>'
             f'<path d="M116 88 Q140 96 164 88" fill="none" stroke="{_TEAL}" stroke-width="2.2"/>'
             + "".join(f'<path d="M{122 + i * 9} 87 l0 7" stroke="{_TEAL}" stroke-width="1.6"/>' for i in range(5))
             + f'<text x="140" y="190" {_T12} text-anchor="middle">sew the head on, twice round the neck</text>')
    elif step == 5:
        s = (f'<circle cx="140" cy="96" r="50" fill="{_WHT32}" stroke="{_INK}" stroke-width="1.6"/>'
             f'<circle cx="122" cy="82" r="5" fill="{_BLK34}"/><circle cx="158" cy="82" r="5" fill="{_BLK34}"/>'
             f'<path d="M140 98 l40 9 l-40 9z" fill="{_ORG34}" stroke="{_INK}" stroke-width="1.2"/>'
             + "".join(f'<circle cx="{118 + i * 11}" cy="{126 + (2 - abs(i - 2)) * 2}" r="2.6" fill="{_BLK34}"/>' for i in range(5))
             + f'<text x="140" y="176" {_T12} text-anchor="middle">cone nose, eyes and a coal smile</text>')
    else:
        s = _snowman34(140, 182, 0.78, "top")
    return _svg12(s, label)


CSN_STEPS = [(1, "1. Start the body", "Make a magic ring with 6 sc, then add 6 stitches on every round. The number of increase rounds sets the size: the writer tells you how many."),
             (2, "2. Turn up the base", "For a snowman that stands, work one round in the back loops only. The unused front loops make a ridge and the flat circle you made becomes the base."),
             (3, "3. Plain rounds, then close", "Work plain rounds to build the sides, then decrease 6 stitches every round. Stuff firmly when the hole is about 1 in wide and close it."),
             (4, "4. Add the head", "The head is a smaller ball worked the same way (or the top two balls of a three-ball snowman). Sew it on with white yarn, going round the neck twice so it doesn't wobble."),
             (5, "5. Face", "A tiny orange cone makes the carrot nose. Use safety eyes or French knots in black for the eyes and five little stitches for a coal smile."),
             (6, "6. Scarf and hat", "A one-row chain scarf and a top hat or beanie finish him off. Add twig arms in brown and buttons down the front.")]

CSN_SIZES = [("Mini ornament", "2-ball, 18 + 24 stitches", "about 2.5 in (6.5 cm)", "15 to 19 yd", "1 h 45 min to 2 h 45 min"),
             ("Small", "2-ball, 30 + 42 stitches", "about 4.25 in (11 cm)", "40 to 48 yd", "3 to 4 h"),
             ("Medium", "3-ball, 30 + 36 + 48 stitches", "about 7 in (18 cm)", "68 to 80 yd", "4 to 5.5 h"),
             ("Large", "3-ball, 36 + 48 + 60 stitches", "about 8.5 in (22 cm)", "110 to 125 yd", "5 to 6.5 h"),
             ("Jumbo (chunky)", "3-ball, 54 + 72 + 90 stitches", "about 18 in (46 cm)", "350 to 400 yd chunky", "7 to 9.5 h")]
csn_rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{t}</td></tr>" for a, b, c, d, t in CSN_SIZES)

csn = top("Free crochet snowman pattern (any size)", "An easy amigurumi snowman made from stuffed balls in single crochet, with a carrot nose, a scarf and a top hat or beanie. Pick the size, yarn and style below and the writer gives every round for each part, with tick boxes, yarn by colour and time.", "Crochet snowman pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> an easy crochet snowman is <strong>two or three stuffed balls</strong> in single crochet sewn on top of each other. For each ball, work <strong>6 sc in a magic ring</strong>, <strong>add 6 stitches every round</strong> to the size you want, work the <strong>same number of plain rounds</strong>, then <strong>decrease 6 every round</strong>, stuffing as you go. A back-loop round on the bottom ball gives a flat base so he stands. Add a little orange cone nose, a chain scarf and a hat. A small 4 in snowman in worsted uses about <strong>40 to 48 yards of white</strong> and takes <strong>3 to 4 hours</strong> with the hat and scarf; a mini tree ornament about 15 to 19 yards and 2 to 3 hours, by our estimates.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Snowman pattern writer</h3>
<div class="row2"><div class="field"><label for="csn-z">Size</label><select id="csn-z"><option value="mini">Mini ornament (2 balls)</option><option value="s" selected>Small (2 balls)</option><option value="m">Medium (3 balls)</option><option value="l">Large (3 balls)</option><option value="j">Jumbo (3 balls, best in chunky)</option></select></div>
<div class="field"><label for="csn-y">Yarn</label><select id="csn-y"><option value="dk">DK / light (3), 3 mm hook</option><option value="w" selected>Worsted / aran (4), 3.5 mm hook</option><option value="ch">Chunky (5), 5 mm hook</option></select></div></div>
<div class="row2"><div class="field"><label for="csn-b">Base</label><select id="csn-b"><option value="flat" selected>Flat base (stands up)</option><option value="round">Round, with a hanging loop (ornament)</option></select></div>
<div class="field"><label for="csn-h">Hat</label><select id="csn-h"><option value="top" selected>Top hat</option><option value="beanie">Beanie with pom pom</option><option value="none">No hat (earmuffs or bare)</option></select></div></div>
<div class="row2"><div class="field"><label for="csn-a">Extras</label><select id="csn-a"><option value="all" selected>Scarf, twig arms and buttons</option><option value="scarf">Scarf only</option><option value="none">Just the face</option></select></div>
<div class="field"><label for="csn-n">How many snowmen</label><input type="number" id="csn-n" value="1" min="1" max="40" step="1" inputmode="numeric"></div></div>
<div class="field"><span class="label" id="csn-t-l">Terms</span><div class="seg" role="group" aria-labelledby="csn-t-l" id="csn-t"><button type="button" data-v="us" aria-pressed="true">US</button><button type="button" data-v="uk" aria-pressed="false">UK</button></div></div>
</div><div class="result" aria-live="polite" id="csn-out" data-eyes="{href("safety-eyes-size-chart.html")}" data-pom="{href("how-to-make-a-pom-pom.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_svg12(_snowman34(84, 180, 0.66, "top") + _snowman34(206, 180, 0.62, "beanie", _TEAL), "Two finished crochet snowmen: one with a black top hat and red scarf, one with a teal beanie, pom pom and teal scarf")}<figcaption><strong>The finished snowmen.</strong> Our own drawing: a top hat snowman and a beanie snowman, both with twig arms.</figcaption></div></figure></div>
<h2>How to crochet a snowman, step by step</h2>
<div class="gq-figs">{_cards27(_csn_svg, CSN_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> white worsted acrylic or cotton for the body (cotton keeps its shape and looks crisp), plus scraps of orange for the nose, black for the hat and a bright colour for the scarf. Chunky or plush yarn makes a big cuddly snowman quickly.</li>
<li><strong>Hook:</strong> one or two sizes smaller than the yarn label says, so the stuffing doesn't show: about 3.5 mm (E-4) for worsted, 3 mm for DK and 5 mm (H-8) for chunky.</li>
<li><strong>Also:</strong> toy stuffing, a stitch marker, a tapestry needle and either safety eyes or black yarn for French knots. For a snowman that stands, a flat plastic disc or a little bag of pellets in the bottom ball keeps him steady.</li></ul>
<p>New to amigurumi? Learn <a href="{href("how-to-crochet-magic-ring.html")}">the magic ring</a>, <a href="{href("how-to-crochet-increase.html")}">how to increase</a> and <a href="{href("how-to-crochet-decrease.html")}">the invisible decrease</a> first, or read our <a href="{href("amigurumi.html")}">amigurumi for beginners</a> guide. Making it for a baby or toddler? Embroider the eyes instead of using safety eyes; see the <a href="{href("safety-eyes-size-chart.html")}">safety eyes size chart</a> for which size suits each head.</p>
<h2>Snowman sizes and yarn</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Size</th><th>Balls</th><th>Height (worsted)</th><th>White yarn</th><th>Time</th></tr></thead><tbody>{csn_rows}</tbody></table></div>
<p>Heights are for worsted with a 3.5 mm hook, except the jumbo, which is for chunky with a 5 mm hook; balls squash a little where they're sewn together. Yarn and time are our estimates for one snowman, white only, including sewing up. The writer adds the hat, scarf and nose colours for you.</p>
<h2>Why does my snowman wobble or fall over?</h2>
<p>Three things fix it. First, stuff the body very firmly, especially near the top where the head sits. Second, sew the head on twice: once round the neck with small stitches, then again a round lower. Third, give the bottom ball a flat base (the back-loop round in the writer) and put a flat disc of card or plastic, or a small bag of plastic pellets, inside before you stuff. For a tall three-ball snowman, push a pipe cleaner or a short wooden skewer (blunt end down, then trimmed) up through the middle before you close the head.</p>
<h2>Snowman ornament or standing snowman?</h2>
<p>For the tree, choose the mini size with a round base and a hanging loop: it's light enough for a branch and takes an evening. For a mantel or a table, choose medium or large with a flat base. The jumbo snowman in chunky yarn makes a big porch or shelf decoration and is a good craft fair showpiece.</p>
<h2>Ideas for your snowman</h2>
<ul><li><strong>Earmuffs:</strong> skip the hat and sew two small pom poms or 6-stitch flat circles on each side of the head, joined by a chain over the top.</li>
<li><strong>Snow family:</strong> make one of each size in matching scarves. The writer adds up the yarn for several snowmen at once.</li>
<li><strong>Holly hat:</strong> sew a tiny holly leaf and three red French knot berries on the top hat band.</li>
<li><strong>Snowman bauble:</strong> for a one-ball version, see the snowman idea on our <a href="{href("crochet-christmas-ornament-pattern.html")}">crochet Christmas ornament pattern</a>.</li>
<li><strong>Gift topper:</strong> tie a mini snowman to a present with one of our free <a href="{href("christmas-crafts.html")}">Christmas craft</a> gift tags.</li></ul>
<p>More Christmas amigurumi: a <a href="{href("crochet-gnome-pattern.html")}">crochet gnome</a>, a <a href="{href("crochet-santa-hat-pattern.html")}">Santa hat</a> (the mini ornament size fits a snowman), a <a href="{href("crochet-christmas-tree-pattern.html")}">crochet Christmas tree</a> and a <a href="{href("crochet-sheep-pattern.html")}">little sheep</a>. Knitter too? Try the <a href="{href("knit-christmas-ornament-pattern.html")}">knitted Christmas ornament</a>.</p>
<h2>Selling crochet snowmen</h2>
<p>Snowmen sell well from late November to January, because they suit winter as well as Christmas. Small ones are good impulse buys at a craft fair; big ones work as the eye-catcher on your table. Work out a fair price from your hours and yarn with the <a href="{href("how-to-price-amigurumi.html")}">amigurumi price calculator</a>, see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>, and check the <a href="{href("etsy-shipping-calculator.html")}#christmas">Christmas shipping deadlines</a> if you post them.</p>
<p class="note">Pattern, writer and drawings are our own (30 Nov 2026). Stacked amigurumi balls (6 stitches added a round, the same number of plain rounds, then 6 taken away a round) are standard amigurumi technique, checked against free snowman patterns from Gathered, Prym, Lion Brand, Mariska Vos and MJ's Off The Hook Designs (30 Nov 2026). Gauges are typical tight amigurumi tension at the firm end of the Craft Yarn Council crochet ranges. Sizes, yarn and time are estimates: your tension and stuffing change them.</p>
</div></div></section>'''
csn_faq = [
    ("How do you crochet an easy snowman?", "Crochet two or three stuffed balls in single crochet: 6 sc in a magic ring, add 6 stitches every round to the size you want, work the same number of plain rounds, then decrease 6 every round, stuffing as you go. Sew them on top of each other and add a cone nose, a scarf and a hat."),
    ("How much yarn do I need for a crochet snowman?", "About 15 to 19 yards of white worsted for a 2.5 in mini ornament, 40 to 48 yards for a small 4 in snowman and 68 to 80 yards for a medium 7 in three-ball snowman, plus scraps for the nose, hat and scarf (our estimates). A 100 g ball of white worsted makes about four small snowmen."),
    ("How do you make a crochet snowman stand up?", "Give the bottom ball a flat base: after the increase rounds, work one round in the back loops only, then carry on. Stuff the body very firmly and add a flat disc or a small bag of plastic pellets in the bottom."),
    ("How do you crochet a snowman's carrot nose?", "In orange, make a magic ring with 4 sc, then work (sc 1, inc) twice for 6 stitches and one or two plain rounds. Leave a tail and sew the open end onto the face. Bigger snowmen get one more increase round."),
    ("How long does it take to crochet a snowman?", "About 2 to 3 hours for a mini ornament and 3 to 4 hours for a small 4 in snowman in worsted, including the hat, scarf and sewing up, by our estimates. A medium three-ball snowman takes 4 to 5.5 hours."),
    ("Are safety eyes OK on a snowman for a baby?", "For babies and toddlers it's safer to embroider the eyes and smile with black yarn, because safety eyes can come loose if they're not fitted properly. Use safety eyes only for older children and decorations."),
    ("Can I sell snowmen made from this pattern?", "Yes, you're welcome to sell snowmen you make from it. Please don't share or sell the pattern itself as your own."),
]
SHOP_FOR["crochet-snowman-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-tags", "christmas-gift-planner-budget", "2027-crochet-knitting-planner"]
page("crochet-snowman-pattern.html", "Free Crochet Snowman Pattern: Easy Amigurumi, Any Size",
     "Free easy crochet snowman pattern: a writer for a mini ornament to a jumbo snowman, 2 or 3 balls, top hat or beanie, with every round, yarn and time.",
     csn, csn_faq, "Crochet snowman pattern", app_name="Crochet snowman pattern writer")
