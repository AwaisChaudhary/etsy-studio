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


def _csn_flat_svg():
    # our own drawing: flat snowman applique, rounds of single crochet (recovery run 13, 11 Dec 2026)
    T = 'font-family="Inter,sans-serif" font-size="13" fill="#1f2a44"'
    bg = '<rect width="420" height="240" rx="10" fill="#f6f1e6"/>'
    def disc(cx, cy, rounds, step):
        g = ""
        for r in range(rounds, 0, -1):
            g += f'<circle cx="{cx}" cy="{cy}" r="{r * step}" fill="{_WHT32}" stroke="{_INK}" stroke-width="{1.8 if r == rounds else 1}"' + ('' if r == rounds else ' stroke-dasharray="3 3"') + '/>'
        return g
    g = disc(120, 160, 4, 15) + disc(120, 76, 3, 15)
    g += f'<circle cx="110" cy="70" r="3.4" fill="{_BLK34}"/><circle cx="130" cy="70" r="3.4" fill="{_BLK34}"/>'
    g += f'<path d="M120 80 l20 4 l-20 4z" fill="{_ORG34}" stroke="{_INK}" stroke-width="1"/>'
    g += "".join(f'<circle cx="120" cy="{y}" r="3.4" fill="{_BLK34}"/>' for y in (142, 160, 178))
    g += f'<path d="M92 112 Q120 124 148 112 L148 122 Q120 134 92 122Z" fill="{_RED31}" stroke="{_INK}" stroke-width="1.2"/><path d="M132 124 l4 26 l9 -2 l-4 -24z" fill="{_RED31}" stroke="{_INK}" stroke-width="1.2"/>'
    lab = (f'<text x="222" y="56" {T}>head: 3 rounds</text><text x="222" y="72" {T}>6, 12, 18 stitches</text><path d="M218 62 L166 70" stroke="{_BERRY}" stroke-width="1.5"/>'
           f'<text x="222" y="150" {T}>body: 4 rounds</text><text x="222" y="166" {T}>6, 12, 18, 24 stitches</text><path d="M218 156 L182 160" stroke="{_BERRY}" stroke-width="1.5"/>'
           f'<text x="222" y="206" {T}>overlap 1 round,</text><text x="222" y="222" {T}>sew round the join</text><path d="M218 210 L150 118" stroke="{_BERRY}" stroke-width="1.5"/>')
    return _svg12(bg + g + lab, "A flat crochet snowman applique: a head of 3 rounds (6, 12 and 18 stitches) overlapping a body of 4 rounds (6, 12, 18 and 24 stitches), with black eyes and buttons, an orange nose and a red scarf", "0 0 420 240")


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
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> an easy crochet snowman is <strong>two or three stuffed balls</strong> in single crochet: start each with <strong>6 sc in a magic ring</strong>, add 6 stitches a round to the size you want, work about as many plain rounds, then decrease 6 a round, stuffing as you go, and sew the balls together. A small 4 in snowman in worsted takes about <strong>40 to 48 yards of white</strong> and <strong>3 to 4 hours</strong> with the hat and scarf (our estimates).</div><p class="note" style="margin-top:8px">Updated 11 December 2026. Also on this page: <a href="#flat">a flat snowman with no stuffing</a>, <a href="#round">rounder balls</a> and <a href="#fix">problems and fixes</a>.</p></div></section>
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
<h2 id="flat">Flat snowman (no stuffing, about 30 minutes)</h2>
<p>Need a snowman fast, for a gift tag, a card, a garland or a patch on a hat? Crochet two flat circles instead of balls. In worsted with a 4 mm (G-6) hook it's about 3.5 in tall and uses about 8 to 10 yards of white, and it takes around 30 minutes with the face (our estimates).</p>
<div class="gq-figs one"><figure class="gq-fig"><div>{_csn_flat_svg()}<figcaption><strong>The flat snowman.</strong> Our own drawing: the dashed rings show where each round ends.</figcaption></div></figure></div>
<ol><li><strong>Head:</strong> magic ring, ch 1, 6 sc, slip stitch to the first sc (6). Round 2: ch 1, 2 sc in each stitch, join (12). Round 3: ch 1, (sc 1, inc) 6 times, join (18). Fasten off with a long tail.</li>
<li><strong>Body:</strong> work rounds 1 to 3 the same, then round 4: ch 1, (sc 2, inc) 6 times, join (24). Fasten off.</li>
<li><strong>Join:</strong> lay the head over the top of the body so it overlaps by about one round and sew round the join with the head's tail, through both layers.</li>
<li><strong>Face and scarf:</strong> two black French knots for eyes, three for buttons, a few straight stitches of orange for the nose, and a chain of 30 in red tied round the neck.</li>
<li><strong>To hang it:</strong> add a loop of yarn at the top of the head, or glue a pin back on the body for a brooch.</li></ol>
<p>If the circles ruffle, your hook is too big; if they cup like a bowl, it's too small. Joining each round with a slip stitch keeps the circles round; a continuous spiral works too, but finish with a slip stitch so the edge doesn't step.</p>
<h2 id="round">How to get rounder balls (not hexagons)</h2>
<p>If you put the increases in the same place every round, they stack into six lines and the ball turns into a hexagon with flat sides. The fix is to move them. On every second increase round, start with half the plain stitches: for round 4 that's sc 1, inc, (sc 2, inc) 5 times, sc 1, which still adds 6 and makes 24. The writer's round counts don't change. Use the <a href="{href("how-to-crochet-decrease.html")}">invisible decrease</a> (front loops only) on the way down so the top is as smooth as the bottom, and stuff a little at a time, pushing it into the sides rather than the middle.</p>
<h2>Why does my snowman wobble or fall over?</h2>
<p>Three things fix it. First, stuff the body very firmly, especially near the top where the head sits. Second, sew the head on twice: once round the neck with small stitches, then again a round lower. Third, give the bottom ball a flat base (the back-loop round in the writer) and put a flat disc of card or plastic, or a small bag of plastic pellets, inside before you stuff. For a tall three-ball snowman, push a pipe cleaner or a short wooden skewer (blunt end down, then trimmed) up through the middle before you close the head.</p>
<h2 id="fix">Crochet snowman problems and fixes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Problem</th><th>Why</th><th>Fix</th></tr></thead><tbody>
<tr><td>Balls look like hexagons</td><td>Increases stacked in lines</td><td>Move the increases on every second round, as <a href="#round">above</a>.</td></tr>
<tr><td>Stuffing shows between stitches</td><td>Hook too big or loose tension</td><td>Go down a hook size, keep a firm grip, and use white stuffing.</td></tr>
<tr><td>Bumps or holes on the top</td><td>Standard decreases</td><td>Use the invisible decrease through the front loops only.</td></tr>
<tr><td>Balls come out egg-shaped</td><td>Too many plain rounds</td><td>Work one or two fewer plain rounds in the middle.</td></tr>
<tr><td>Head flops or wobbles</td><td>One row of sewing, soft stuffing</td><td>Stuff the top of the body hard and sew round the neck twice. Add a skewer for tall snowmen.</td></tr>
<tr><td>Snowman falls over</td><td>Round bottom</td><td>Work the back-loop round for a flat base and add a disc or a bag of pellets.</td></tr>
<tr><td>Nose droops</td><td>Nose stuffed loosely or sewn at one point</td><td>Stuff the tip with a little fibre and sew all the way round the open end.</td></tr>
<tr><td>White yarn looks grey</td><td>Hands, fluff from dark yarn</td><td>Wash your hands, keep the work in a bag, and crochet the white parts before the black hat.</td></tr>
<tr><td>A step where the hat colour changes</td><td>Rounds are a spiral</td><td>Change colour in the last pull-through of the round before, then slip stitch into the next stitch and carry on. See <a href="{href("how-to-change-colors-in-crochet.html")}">how to change colours</a>.</td></tr></tbody></table></div>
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
<p class="note">Pattern, writer and drawings are our own (30 Nov 2026). Stacked amigurumi balls (6 stitches added a round, the same number of plain rounds, then 6 taken away a round) are standard amigurumi technique, checked against free snowman patterns from Gathered, Prym, Lion Brand, Mariska Vos and MJ's Off The Hook Designs (30 Nov 2026). Gauges are typical tight amigurumi tension at the firm end of the Craft Yarn Council crochet ranges. The flat snowman and the drawings are our own (11 Dec 2026); staggered increases and the invisible decrease are standard amigurumi methods described by Supergurumi and Shiny Happy World. Sizes, yarn and time are estimates: your tension and stuffing change them.</p>
</div></div></section>'''
csn_faq = [
    ("How do you crochet an easy snowman?", "Crochet two or three stuffed balls in single crochet: 6 sc in a magic ring, add 6 stitches every round to the size you want, work the same number of plain rounds, then decrease 6 every round, stuffing as you go. Sew them on top of each other and add a cone nose, a scarf and a hat."),
    ("How much yarn do I need for a crochet snowman?", "About 15 to 19 yards of white worsted for a 2.5 in mini ornament, 40 to 48 yards for a small 4 in snowman and 68 to 80 yards for a medium 7 in three-ball snowman, plus scraps for the nose, hat and scarf (our estimates). A 100 g ball of white worsted makes about four small snowmen."),
    ("How do you make a crochet snowman stand up?", "Give the bottom ball a flat base: after the increase rounds, work one round in the back loops only, then carry on. Stuff the body very firmly and add a flat disc or a small bag of plastic pellets in the bottom."),
    ("How do you crochet a snowman's carrot nose?", "In orange, make a magic ring with 4 sc, then work (sc 1, inc) twice for 6 stitches and one or two plain rounds. Leave a tail and sew the open end onto the face. Bigger snowmen get one more increase round."),
    ("How long does it take to crochet a snowman?", "About 2 to 3 hours for a mini ornament and 3 to 4 hours for a small 4 in snowman in worsted, including the hat, scarf and sewing up, by our estimates. A medium three-ball snowman takes 4 to 5.5 hours."),
    ("Are safety eyes OK on a snowman for a baby?", "For babies and toddlers it's safer to embroider the eyes and smile with black yarn, because safety eyes can come loose if they're not fitted properly. Use safety eyes only for older children and decorations."),
    ("How do you crochet a flat snowman?", "Crochet two flat circles in single crochet, joining each round with a slip stitch: a head of 3 rounds (6, 12, 18 stitches) and a body of 4 rounds (6, 12, 18, 24 stitches). Overlap them by one round, sew round the join and add French knot eyes and buttons, an orange nose and a chain scarf. In worsted it's about 3.5 in tall."),
    ("Why does my crochet ball look like a hexagon?", "Because the increases sit in the same place every round and stack into six lines. Move them on every second round, for example sc 1, inc, (sc 2, inc) 5 times, sc 1 instead of (sc 2, inc) 6 times. The stitch count stays the same."),
    ("How do I keep a white crochet snowman clean?", "Wash your hands before you start, keep the work in a bag between sessions and crochet the white parts before the black or red ones so dark fluff doesn't catch. Acrylic or cotton snowmen can be spot cleaned with a damp cloth and a little mild soap."),
    ("Can I sell snowmen made from this pattern?", "Yes, you're welcome to sell snowmen you make from it. Please don't share or sell the pattern itself as your own."),
]
SHOP_FOR["crochet-snowman-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-tags", "christmas-gift-planner-budget", "2027-crochet-knitting-planner"]
page("crochet-snowman-pattern.html", "Free Crochet Snowman Pattern: Easy Amigurumi, Any Size",
     "Free easy crochet snowman pattern: a writer for a mini ornament to a jumbo snowman, plus a 30-minute flat snowman, rounder balls and fixes.",
     csn, csn_faq, "Crochet snowman pattern", app_name="Crochet snowman pattern writer")
