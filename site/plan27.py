# ---------------- 29 Nov 2026 run 27: CROCHET COASTER PATTERN + HOW TO CROCHET A SCRUNCHIE + CROCHET BOOKMARK PATTERN ----------------
# Executed from build.py after plan26.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13).
# Demand evidence in DEMAND.md (RADAR 29 Nov run 27). Patterns, drawings and wording our own. JS in assets/app.js (cst-*, scr-*, bkm-*).
import math as _m27


def _cards27(fn, steps):
    return "".join(f'<figure class="gq-fig"><div>{fn(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in steps)


def _ring27(cx, cy, r, n, col, w=6):
    return "".join(f'<path d="M{cx + (r - 7) * _m27.cos(a):.1f} {cy + (r - 7) * _m27.sin(a):.1f} L{cx + (r + 7) * _m27.cos(a):.1f} {cy + (r + 7) * _m27.sin(a):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
                   for a in [2 * _m27.pi * i / n for i in range(n)])


# ======== CROCHET COASTER PATTERN (round or square, any size) ========
# Demand: AG1 'crochet coaster pattern free easy beginner' (SERP 29 Nov: Yarnspirations learn-to-crochet coasters, EasyCrochet, Sigoni Macaroni,
# A Box of Twine, Ravelry x10 (10 min coaster, 4 ways, hdc coasters), Ribblr x5; fixed sizes, no size writer).
# Gauge = Craft Yarn Council crochet ranges for cotton (firm end). Rounds, yarn and time are our estimates.

def _cst_svg(step, label):
    if step == 1:
        s = (f'<circle cx="140" cy="96" r="16" fill="none" stroke="{_INK}" stroke-width="3"/>{_ring27(140, 96, 16, 6, _BERRY)}'
             f'<text x="140" y="176" {_T12} text-anchor="middle">magic ring, 6 sc into it, pull closed</text>')
    elif step == 2:
        s = (f'<circle cx="140" cy="96" r="14" fill="{_BERRY}" opacity=".35"/>{_ring27(140, 96, 26, 12, _TEAL)}'
             f'<text x="140" y="176" {_T12} text-anchor="middle">round 2: 2 sc in every stitch (12)</text>')
    elif step == 3:
        s = (f'<circle cx="140" cy="96" r="30" fill="{_BERRY}" opacity=".3"/>{_ring27(140, 96, 40, 18, _GOLD)}'
             f'<text x="140" y="176" {_T12} text-anchor="middle">each round adds 6 more: (1 sc, 2 sc in next)</text>')
    elif step == 4:
        s = (f'<circle cx="140" cy="96" r="64" fill="{_TEAL}"/><circle cx="140" cy="96" r="46" fill="{_BERRY}"/><circle cx="140" cy="96" r="26" fill="{_GOLD}"/>'
             f'<text x="140" y="186" {_T12} text-anchor="middle">change colour at the end of a round for stripes</text>')
    elif step == 5:
        rows = "".join(f'<rect x="70" y="{36 + r * 14}" width="140" height="12" rx="3" fill="{_TEAL if r % 2 else _BERRY}"/>' for r in range(9))
        s = rows + f'<text x="140" y="186" {_T12} text-anchor="middle">square coaster: rows of sc, ch 1 and turn</text>'
    else:
        s = (f'<rect x="76" y="30" width="128" height="128" rx="6" fill="{_BERRY}"/><rect x="76" y="30" width="128" height="128" rx="6" fill="none" stroke="{_GOLD}" stroke-width="6" stroke-dasharray="6 3"/>'
             f'<text x="140" y="186" {_T12} text-anchor="middle">sc border, 3 sc in each corner; block flat</text>')
    return _svg12(s, label)


CST_STEPS = [(1, "1. Start in a magic ring", "Make a magic ring and work 6 single crochet into it (8 half double or 12 double for taller stitches). Pull the tail so the centre closes."),
             (2, "2. Double the stitches", "Round 2: work 2 stitches in every stitch. Join with a slip stitch, or crochet in a spiral with a stitch marker in the first stitch."),
             (3, "3. Add the same number each round", "Each round adds the number you started with. Round 3: one stitch, then 2 in the next, all the way round. Round 4: two stitches, then 2 in the next, and so on."),
             (4, "4. Stop at the size you want", "Stop when it measures the size the writer gives, usually 4 in (10 cm). Change colour at the end of any round for a striped or target coaster."),
             (5, "5. Or make a square", "For a square coaster, chain the width, then work rows of single crochet or half double, turning at the end of each row, until it's as tall as it is wide."),
             (6, "6. Edge, weave in, block", "Single crochet round the edge with 3 stitches in each corner, weave in the ends and press or block it flat. Make a set of 4 or 6.")]

cst = top("Free crochet coaster pattern (round or square)", "A crochet coaster is the best first project after a dishcloth: small, quick and useful, and a set of four is a lovely gift or craft fair seller. Pick round or square, the size and your yarn, and the writer gives every round or row, the hook, and how much yarn and time a whole set takes, in US or UK terms.", "Crochet coaster pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> for a <strong>4 in (10 cm) round coaster</strong> in worsted cotton with a 4.5 to 5 mm hook, make a magic ring with <strong>6 single crochet</strong>, then <strong>add 6 stitches every round</strong> (12, 18, 24 ...) for about <strong>8 rounds (48 stitches)</strong>, and slip stitch round the edge. It takes about 11 to 16 yards and 25 to 35 minutes, so a set of 4 is roughly one 50 g ball of cotton, by our estimates.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet coaster pattern writer</h3>
<div class="row2"><div class="field"><label for="cst-k">Shape</label><select id="cst-k"><option value="round" selected>Round (in a magic ring)</option><option value="square">Square (in rows)</option></select></div>
<div class="field"><label for="cst-d">Size across (in)</label><input type="number" id="cst-d" value="4" min="3" max="7" step="0.25" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="cst-s">Stitch</label><select id="cst-s"><option value="sc" selected>Single crochet (thick, firm)</option><option value="hdc">Half double crochet</option><option value="dc">Double crochet (quickest)</option></select></div>
<div class="field"><label for="cst-y">Yarn</label><select id="cst-y"><option value="3">DK cotton (3)</option><option value="4" selected>Worsted / aran cotton (4)</option><option value="5">Chunky cotton (5)</option></select></div></div>
<div class="row2"><div class="field"><label for="cst-t">Terms</label><select id="cst-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div>
<div class="field"><label for="cst-n">How many coasters</label><input type="number" id="cst-n" value="4" min="1" max="200" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="cst-c">Colours</label><select id="cst-c"><option value="1" selected>One colour</option><option value="2">Two colours (stripes)</option><option value="3">Three colours</option></select></div><div class="field"></div></div>
</div><div class="result" aria-live="polite" id="cst-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a coaster, step by step</h2>
<div class="gq-figs">{_cards27(_cst_svg, CST_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> 100% cotton in worsted or DK. Cotton soaks up drips, handles hot mugs and washes well; acrylic can melt under a very hot pot and doesn't absorb.</li>
<li><strong>Hook:</strong> a size smaller than the yarn label says, so the coaster is thick and lies flat: about 4.5 to 5 mm (7 to H-8) for worsted cotton, 3.5 to 4 mm for DK.</li>
<li><strong>Also:</strong> a stitch marker, a tapestry needle and scissors.</li></ul>
<p>New to crochet? Learn the stitches in <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a> and the start in <a href="{href("how-to-crochet-magic-ring.html")}">how to make a magic ring</a>. For any other circle (a rug, a basket base, a placemat) use the <a href="{href("crochet-circle-calculator.html")}">crochet circle calculator</a>.</p>
<h2>Crochet coaster sizes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Coaster</th><th>Size across</th><th>Worsted cotton (sc)</th></tr></thead><tbody>
<tr><td>Small (cups, glasses)</td><td>3.5 in (9 cm)</td><td>about 7 rounds, 8 to 12 yd</td></tr>
<tr><td>Standard (mugs)</td><td>4 in (10 cm)</td><td>about 8 rounds, 11 to 16 yd</td></tr>
<tr><td>Large (big mugs, candles)</td><td>4.5 to 5 in (11 to 13 cm)</td><td>about 9 to 10 rounds, 14 to 25 yd</td></tr>
<tr><td>Teapot or pot stand</td><td>6 to 7 in (15 to 18 cm)</td><td>make two and join them for heat</td></tr></tbody></table></div>
<p>Rounds and yardage are our estimates for a firm gauge. A standard mug base is about 3 to 3.5 in across, so a 4 in coaster leaves a neat border.</p>
<h2>Why is my coaster not flat?</h2>
<ul><li><strong>It cups into a bowl:</strong> too few increases, or your hook is too small. Check each round grows by exactly the starting number (6 for sc), or go up half a hook size.</li>
<li><strong>It ruffles:</strong> too many increases, or the hook is too big. Count the stitches at the end of each round.</li>
<li><strong>It looks like a hexagon:</strong> the increases stack up in the same place. Stagger them: on every other round, work half the plain stitches, the increase, then the rest.</li>
<li><strong>A seam line shows:</strong> join with a slip stitch into the top of the first stitch (not the chain), or work in a continuous spiral.</li></ul>
<p>A gentle press under a damp cloth, or <a href="{href("how-to-block-knitting-crochet.html")}">blocking</a>, flattens most coasters.</p>
<h2>Gift and selling ideas</h2>
<p>Tie a set of 4 with twine and a <a href="{href("crochet-mug-cozy-pattern.html")}">matching mug cozy</a>, or pair it with a <a href="{href("how-to-crochet-a-dishcloth.html")}">crochet dishcloth</a> for a kitchen gift. Coasters sell well at craft fairs in sets: work out a fair price for your time with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>, and plan Christmas makes with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>.</p>
<p class="note">Pattern, writer and drawings are our own. The flat circle (start with 6 sc, add 6 a round) is standard crochet; method checked against Yarnspirations' learn-to-crochet coasters, EasyCrochet and Sigoni Macaroni beginner coaster patterns (29 Nov 2026). Gauge from the Craft Yarn Council crochet ranges. Stitch counts are exact; rounds, size, yarn and time are estimates, so measure as you go.</p>
</div></div></section>'''
cst_faq = [
    ("How do you crochet a coaster for beginners?", "Make a magic ring with 6 single crochet. Work 2 single crochet in every stitch for round 2 (12), then add 6 stitches every round after (18, 24, 30 ...) until it's about 4 in across, around 8 rounds. Slip stitch round the edge and weave in the ends."),
    ("What size should a crochet coaster be?", "About 4 in (10 cm) across for a mug, 3.5 in for cups and glasses, and 4.5 to 5 in for big mugs. A pot stand is 6 to 7 in."),
    ("How much yarn do I need for a crochet coaster?", "About 11 to 16 yards of worsted cotton for a 4 in single crochet coaster, by our estimates. A 50 g ball of cotton (about 80 to 95 yards) makes a set of 4 or 5."),
    ("What is the best yarn for crochet coasters?", "100% cotton in worsted or DK weight. It absorbs drips, takes heat and washes well. Avoid acrylic under hot pots, as it can melt."),
    ("Why is my crochet coaster curling?", "If it cups, you need more increases or a bigger hook; if it ruffles, fewer increases or a smaller hook. Each round should grow by the same number of stitches you started with."),
    ("How long does it take to crochet a coaster?", "About 25 to 35 minutes for a 4 in coaster once you know the stitches, so a set of 4 is an evening, by our estimates."),
]
SHOP_FOR["crochet-coaster-pattern.html"] = ["crochet-knitting-pricing-calculator", "small-business-pricing-inventory-spreadsheet", "christmas-gift-planner-budget", "yarn-stash-tracker"]
page("crochet-coaster-pattern.html", "Free Crochet Coaster Pattern: Round or Square, Any Size",
     "Free crochet coaster pattern for beginners: six drawn steps and a writer for round or square coasters in any size, with rounds, yarn and time for a set.",
     cst, cst_faq, "Crochet coaster pattern", app_name="Crochet coaster pattern writer")


# ======== HOW TO CROCHET A SCRUNCHIE ========
# Demand: AG2 'how to crochet a scrunchie for beginners' (SERP 29 Nov: Sarah Maker, Pattern Princess x2, One Little Project, The Works UK,
# eHow velvet scrunchies, Instructables velvet, The Creative Folk, Craft Passion, Skip To My Lou, Ravelry x6; fixed one-size patterns, no writer).
# Stitches over the elastic and yarn are our estimates (patterns say: work until the band is covered).

def _scr_svg(step, label):
    if step == 1:
        s = (f'<ellipse cx="140" cy="96" rx="52" ry="40" fill="none" stroke="{_INK}" stroke-width="7"/>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">a plain hair elastic, about 2 in across</text>')
    elif step == 2:
        s = (f'<ellipse cx="140" cy="96" rx="52" ry="40" fill="none" stroke="{_INK}" stroke-width="7"/><path d="M188 80 l26 -34" stroke="{_GOLD}" stroke-width="5" stroke-linecap="round"/>'
             f'<path d="M192 96 q16 6 30 30" fill="none" stroke="{_BERRY}" stroke-width="3"/><circle cx="192" cy="96" r="6" fill="{_BERRY}"/>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">slip knot on the hook, yarn under the elastic</text>')
    elif step == 3:
        pts = [(140 + 52 * _m27.cos(a), 96 + 40 * _m27.sin(a), a) for a in [2 * _m27.pi * i / 36 for i in range(36) if i < 22]]
        s = (f'<ellipse cx="140" cy="96" rx="52" ry="40" fill="none" stroke="{_INK}" stroke-width="7"/>'
             + "".join(f'<path d="M{x - 7 * _m27.cos(a):.1f} {y - 7 * _m27.sin(a):.1f} L{x + 7 * _m27.cos(a):.1f} {y + 7 * _m27.sin(a):.1f}" stroke="{_BERRY}" stroke-width="5" stroke-linecap="round"/>' for x, y, a in pts)
             + f'<text x="140" y="176" {_T12} text-anchor="middle">single crochet over the band, packed tight</text>')
    elif step == 4:
        s = (f'<ellipse cx="140" cy="96" rx="52" ry="40" fill="none" stroke="{_BERRY}" stroke-width="14"/>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">covered: join with a slip stitch</text>')
    elif step == 5:
        fr = "".join(f'<circle cx="{140 + 62 * _m27.cos(a):.1f}" cy="{96 + 50 * _m27.sin(a):.1f}" r="9" fill="{_TEAL}"/>' for a in [2 * _m27.pi * i / 22 for i in range(22)])
        s = (f'{fr}<ellipse cx="140" cy="96" rx="52" ry="40" fill="none" stroke="{_BERRY}" stroke-width="14"/>'
             f'<text x="140" y="180" {_T12} text-anchor="middle">ruffle: 3 dc in every stitch</text>')
    else:
        fr = "".join(f'<circle cx="{140 + 60 * _m27.cos(a):.1f}" cy="{96 + 48 * _m27.sin(a):.1f}" r="{14 + 3 * (i % 2)}" fill="{_TEAL if i % 2 else _BERRY}"/>' for i, a in enumerate([2 * _m27.pi * i / 20 for i in range(20)]))
        s = fr + f'<ellipse cx="140" cy="96" rx="34" ry="24" fill="#fbf8f1"/><text x="140" y="180" {_T12} text-anchor="middle">fasten off, weave the ends into the ruffle</text>'
    return _svg12(s, label)


SCR_STEPS = [(1, "1. Pick a hair elastic", "Use a plain, snag-free hair elastic about 2 in (5 cm) across. Thicker elastics hold better under a chunky ruffle."),
             (2, "2. Join the yarn over the band", "Put a slip knot on the hook. Hold the elastic, insert the hook through the middle, yarn over and pull up a loop, then yarn over and pull through both loops."),
             (3, "3. Single crochet round the band", "Keep working single crochet over the elastic, pushing the stitches together as you go so none of the band shows."),
             (4, "4. Cover it and join", "When the band is fully covered with the stitches packed tight, slip stitch into the first stitch. The writer gives a typical count for your yarn."),
             (5, "5. Work the ruffle", "Chain 3 and work 2 or 3 double crochet into every stitch round. The more stitches you add, the fuller the scrunchie."),
             (6, "6. Fasten off", "Slip stitch to join, fasten off and weave the ends into the ruffle, not round the elastic, so it still stretches.")]

scr = top("How to crochet a scrunchie (easy, for beginners)", "A crochet scrunchie takes 20 to 40 minutes and a bit of leftover yarn, so it's a favourite stocking stuffer and craft fair seller. Choose your yarn and how full you want it, and the writer gives the stitches over the elastic, every round of the ruffle, and how much yarn a batch takes, in US or UK terms.", "How to crochet a scrunchie") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet a scrunchie, <strong>work single crochet over a hair elastic</strong> until the band is completely covered (about <strong>70 to 80 stitches</strong> in worsted on a 2 in elastic), slip stitch to join, then <strong>chain 3 and work 3 double crochet in every stitch</strong> round for the ruffle. Join, fasten off and weave in the ends. It takes about 30 to 45 yards and 20 to 40 minutes, by our estimates. Velvet or chenille yarn gives the soft, oversized look.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet scrunchie pattern writer</h3>
<div class="row2"><div class="field"><label for="scr-y">Yarn</label><select id="scr-y"><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="6">Velvet or chenille (bulky)</option></select></div>
<div class="field"><label for="scr-f">Fullness</label><select id="scr-f"><option value="slim">Slim (one hdc round)</option><option value="classic" selected>Classic ruffle (3 dc in each)</option><option value="big">Oversized (two dc rounds)</option></select></div></div>
<div class="row2"><div class="field"><label for="scr-e">Elastic across (in)</label><input type="number" id="scr-e" value="2" min="1.25" max="3" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="scr-t">Terms</label><select id="scr-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
<div class="row2"><div class="field"><label for="scr-n">How many scrunchies</label><input type="number" id="scr-n" value="1" min="1" max="300" step="1" inputmode="numeric"></div><div class="field"></div></div>
</div><div class="result" aria-live="polite" id="scr-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a scrunchie, step by step</h2>
<div class="gq-figs">{_cards27(_scr_svg, SCR_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>A hair elastic:</strong> a plain one about 2 in (5 cm) across, without a metal join. Packs of plain elastics are cheap and the same size, which keeps a batch matching.</li>
<li><strong>Yarn:</strong> any leftovers. Cotton and acrylic give a crisp ruffle; velvet or chenille (bulky) makes the soft, oversized scrunchie. Avoid very fuzzy yarn, which tangles in hair.</li>
<li><strong>Hook:</strong> the size on the yarn label: about 4 mm (G-6) for DK, 5 mm (H-8) for worsted, 6 mm (J-10) for velvet.</li></ul>
<p>Need the stitches? See <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a> and <a href="{href("how-to-slip-stitch-crochet.html")}">how to slip stitch</a>. Finish neatly with <a href="{href("how-to-weave-in-ends.html")}">how to weave in ends</a>.</p>
<h2>Scrunchie styles</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Style</th><th>Ruffle</th><th>Best yarn</th></tr></thead><tbody>
<tr><td>Slim</td><td>2 hdc in every stitch</td><td>DK or worsted cotton</td></tr>
<tr><td>Classic</td><td>3 dc in every stitch</td><td>worsted acrylic or cotton</td></tr>
<tr><td>Oversized</td><td>2 dc in every stitch, then 1 dc in each</td><td>velvet or chenille</td></tr>
<tr><td>Two-tone</td><td>change colour for the ruffle</td><td>any, in two contrasting colours</td></tr></tbody></table></div>
<h2>Scrunchie problems</h2>
<ul><li><strong>The elastic shows:</strong> push the stitches closer together and add more; it's normal to need more than you'd think.</li>
<li><strong>It won't stretch:</strong> the ends were woven round the band, or the stitches were too tight. Weave ends into the ruffle and keep the round over the band relaxed.</li>
<li><strong>Floppy ruffle:</strong> use a smaller hook or a firmer yarn, or switch to the oversized style for velvet.</li>
<li><strong>Velvet yarn worms out:</strong> knot the ends together before weaving in, and weave them a little further.</li></ul>
<h2>Gift and selling ideas</h2>
<p>Scrunchies make cheap, quick stocking stuffers and sell well in threes at craft fairs and school fairs. Batch them with the writer, then price the set with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>. Pair one with a <a href="{href("crochet-headband-pattern.html")}">crochet headband</a> for a hair gift set, and see more quick sellers in <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>.</p>
<p class="note">Pattern, writer and drawings are our own. The method (single crochet over an elastic, then a ruffle round) is standard; checked against Sarah Maker, Pattern Princess, One Little Project and The Works scrunchie tutorials (29 Nov 2026). Stitch counts over the elastic, yarn and time are estimates: always work until the band is covered.</p>
</div></div></section>'''
scr_faq = [
    ("How do you crochet a scrunchie for beginners?", "Single crochet over a hair elastic until it's completely covered, slip stitch to join, then chain 3 and work 3 double crochet into every stitch round for the ruffle. Join, fasten off and weave the ends into the ruffle."),
    ("How many stitches do you need around a hair tie for a scrunchie?", "Enough to cover the band with the stitches packed tight: roughly 70 to 80 single crochet in worsted on a 2 in elastic, 85 to 100 in DK and 55 to 65 in velvet, by our estimates."),
    ("How much yarn does a crochet scrunchie take?", "About 30 to 45 yards of worsted for a classic ruffle scrunchie, and 40 to 60 yards of velvet for an oversized one, by our estimates."),
    ("What yarn is best for crochet scrunchies?", "Smooth cotton or acrylic for a crisp ruffle, or velvet and chenille for a soft, oversized scrunchie. Avoid fuzzy yarn that tangles in hair."),
    ("How long does it take to crochet a scrunchie?", "About 20 to 40 minutes once you know single and double crochet, so you can make a batch of gifts in an evening."),
    ("Can you crochet a scrunchie without an elastic?", "Yes: chain a ring of stitches round a length of thin elastic cord and tie it, or crochet a long tube and thread elastic through it. A plain hair tie is the easiest for beginners."),
]
SHOP_FOR["how-to-crochet-a-scrunchie.html"] = ["crochet-knitting-pricing-calculator", "small-business-pricing-inventory-spreadsheet", "christmas-gift-tags", "yarn-stash-tracker"]
page("how-to-crochet-a-scrunchie.html", "How to Crochet a Scrunchie: Easy Free Pattern Writer",
     "How to crochet a scrunchie for beginners: six drawn steps and a writer that gives the stitches over the elastic, the ruffle rounds and yarn for a batch.",
     scr, scr_faq, "How to crochet a scrunchie", app_name="Crochet scrunchie pattern writer")


# ======== CROCHET BOOKMARK PATTERN (any size) ========
# Demand: AG3 'how to crochet a bookmark easy' (SERP 29 Nov: Jo to the World, Joy of Motion x2, FaveCrafts, Book Riot 25 patterns, Hometalk flower
# bookmark, Skillshare scalloped bookmark, Creative Cynchronicity, Ribblr, Ravelry x6; fixed sizes, no writer).
# Gauge = Craft Yarn Council crochet ranges (thread and fingering from the lace and super fine ranges). Yarn and time our estimates.

def _bkm_svg(step, label):
    if step == 1:
        ch = "".join(f'<ellipse cx="{40 + i * 14}" cy="100" rx="7" ry="4.5" fill="none" stroke="{_BERRY}" stroke-width="3"/>' for i in range(15))
        s = ch + f'<text x="140" y="150" {_T12} text-anchor="middle">chain the length of the bookmark</text>'
    elif step == 2:
        ch = "".join(f'<ellipse cx="{40 + i * 14}" cy="120" rx="7" ry="4.5" fill="none" stroke="{_BERRY}" stroke-width="3"/>' for i in range(15))
        s = ch + "".join(f'<path d="M{40 + i * 14} 116 v-18" stroke="{_TEAL}" stroke-width="6" stroke-linecap="round"/>' for i in range(10)) + f'<text x="140" y="160" {_T12} text-anchor="middle">row 1: a stitch in each chain</text>'
    elif step == 3:
        s = "".join(f'<rect x="36" y="{56 + r * 18}" width="208" height="15" rx="3" fill="{_TEAL if r % 2 else _BERRY}"/>' for r in range(5)) + f'<text x="140" y="170" {_T12} text-anchor="middle">a few long rows make the width</text>'
    elif step == 4:
        s = (f'<rect x="36" y="64" width="208" height="70" rx="4" fill="{_BERRY}"/><rect x="36" y="64" width="208" height="70" rx="4" fill="none" stroke="{_GOLD}" stroke-width="5" stroke-dasharray="5 3"/>'
             f'<text x="140" y="164" {_T12} text-anchor="middle">optional: sc round the edge</text>')
    elif step == 5:
        s = (f'<rect x="70" y="60" width="60" height="70" rx="4" fill="{_GOLD}"/>' + "".join(f'<path d="M72 {66 + i * 6} H128" stroke="{_BERRY}" stroke-width="3"/>' for i in range(10))
             + f'<path d="M100 60 V30" stroke="{_INK}" stroke-width="3"/><text x="190" y="100" {_T12} text-anchor="middle">wrap yarn</text><text x="190" y="116" {_T12} text-anchor="middle">round a card</text>')
    else:
        s = (f'<rect x="120" y="22" width="40" height="120" rx="4" fill="{_BERRY}"/><path d="M140 142 v14" stroke="{_GOLD}" stroke-width="4"/>'
             + "".join(f'<path d="M140 156 L{128 + i * 4} 188" stroke="{_GOLD}" stroke-width="3"/>' for i in range(7))
             + f'<text x="220" y="96" {_T12} text-anchor="middle">tie the tassel</text><text x="220" y="112" {_T12} text-anchor="middle">to one end</text>')
    return _svg12(s, label)


BKM_STEPS = [(1, "1. Chain the length", "Chain the length of the bookmark, about 7 in (18 cm) for a paperback. Working along the length means only a few rows, so it's quick and the edges stay straight."),
             (2, "2. Work the first row", "Work your stitch into each chain from the 2nd (sc), 3rd (hdc) or 4th (dc) chain from the hook. Count the stitches at the end of the row."),
             (3, "3. Repeat to the width", "Chain 1, 2 or 3, turn and work a stitch in each stitch. Repeat for the number of rows the writer gives, usually 4 to 8, until it's 1.5 to 2 in wide."),
             (4, "4. Add an edging", "Optional: single crochet round all four sides with 3 stitches in each corner. It hides the row ends and makes the bookmark crisp."),
             (5, "5. Make a tassel", "Wrap yarn about 15 times round a 3 in card, tie the top, cut the bottom, wrap a strand round the neck and trim the ends level."),
             (6, "6. Attach and block", "Tie the tassel to the middle of one short end. Press the bookmark under a damp cloth so it lies flat in a book.")]

bkm = top("Free crochet bookmark pattern (any size)", "A crochet bookmark is a quick gift for readers, teachers and book clubs, and a great way to use the last bits of a ball. Choose the size, yarn or thread and stitch, and the writer gives the chain, rows, edging and tassel, plus the yarn and time for a whole batch, in US or UK terms.", "Crochet bookmark pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> for a <strong>7 x 1.75 in</strong> (18 x 4.5 cm) bookmark in DK cotton with a 3.5 mm hook, <strong>chain 29</strong>, work <strong>single crochet in each chain from the 2nd chain</strong> (28 stitches), then <strong>chain 1, turn and single crochet across</strong> for about <strong>6 rows</strong>. Single crochet round the edge (that brings it to full size) and add a tassel. It takes about 16 to 22 yards and 25 to 40 minutes, by our estimates. Crochet thread gives a thin, lacy bookmark that fits flat in a book.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet bookmark pattern writer</h3>
<div class="row2"><div class="field"><label for="bkm-l">Length (in)</label><input type="number" id="bkm-l" value="7" min="4" max="10" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="bkm-w">Width (in)</label><input type="number" id="bkm-w" value="1.75" min="0.75" max="3" step="0.25" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="bkm-y">Yarn</label><select id="bkm-y"><option value="0">Crochet thread size 10</option><option value="1">Fingering / sock (1)</option><option value="3" selected>DK / light (3)</option><option value="4">Worsted / aran (4)</option></select></div>
<div class="field"><label for="bkm-s">Stitch</label><select id="bkm-s"><option value="sc" selected>Single crochet (firm)</option><option value="hdc">Half double crochet</option><option value="dc">Double crochet</option><option value="moss">Moss / linen stitch</option></select></div></div>
<div class="row2"><div class="field"><label for="bkm-e">Finish</label><select id="bkm-e"><option value="both" selected>Edging and tassel</option><option value="tassel">Tassel only</option><option value="edge">Edging only</option><option value="none">Plain</option></select></div>
<div class="field"><label for="bkm-t">Terms</label><select id="bkm-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
<div class="row2"><div class="field"><label for="bkm-n">How many bookmarks</label><input type="number" id="bkm-n" value="1" min="1" max="300" step="1" inputmode="numeric"></div>
<div class="field"><label for="bkm-g">Your swatch: stitches per 4 in (optional)</label><input type="number" id="bkm-g" placeholder="leave blank for a typical gauge" min="6" max="50" step="0.5" inputmode="decimal"></div></div>
</div><div class="result" aria-live="polite" id="bkm-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a bookmark, step by step</h2>
<div class="gq-figs">{_cards27(_bkm_svg, BKM_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn or thread:</strong> cotton is best: it's smooth, lies flat and doesn't shed in books. DK cotton is easy to see; size 10 crochet thread makes a fine, lacy bookmark; worsted gives a chunky one for kids.</li>
<li><strong>Hook:</strong> about 1.5 to 1.75 mm (steel 7 to 6) for size 10 thread, 2.75 mm (C-2) for fingering, 3.5 mm (E-4) for DK, 4.5 to 5 mm for worsted.</li>
<li><strong>Also:</strong> a tapestry needle, scissors and a 3 in strip of card for the tassel.</li></ul>
<p>Need the stitches? See <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a>, count a long chain with the <a href="{href("foundation-chain-calculator.html")}">foundation chain calculator</a>, and switch any pattern between US and UK with <a href="{href("crochet-terms.html")}">crochet terms</a>.</p>
<h2>Bookmark sizes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Book</th><th>Bookmark size</th></tr></thead><tbody>
<tr><td>Small paperback</td><td>6 x 1.5 in (15 x 4 cm)</td></tr>
<tr><td>Standard paperback or novel</td><td>7 x 1.75 to 2 in (18 x 4.5 to 5 cm)</td></tr>
<tr><td>Hardback or large book</td><td>8 x 2 in (20 x 5 cm)</td></tr>
<tr><td>Kids' picture books</td><td>6 to 7 x 2.5 in, chunky with a big tassel</td></tr></tbody></table></div>
<p>Typical sizes, not a standard. Keep the bookmark a little shorter than the book so the tassel hangs out of the top.</p>
<h2>Bookmark problems</h2>
<ul><li><strong>It curls:</strong> the chain was tighter than the rows. Chain with a hook one size bigger, then switch back, or block it flat.</li>
<li><strong>It's wavy along the long edge:</strong> stitches were added at the row ends. Count each row: the number should match the chain minus the turning stitches.</li>
<li><strong>Too thick for the book:</strong> use a thinner yarn or thread, or single crochet with a slightly larger hook for a lighter fabric.</li></ul>
<h2>Gift and selling ideas</h2>
<p>Bookmarks are lovely teacher gifts, book club favours and stocking stuffers: add a small <a href="{href("how-to-crochet-a-heart.html")}">crochet heart</a> to the top for Valentine's Day, or slip one inside a <a href="{href("junk-journal-beginners.html")}">junk journal</a> as a gift. Selling a batch? Work out a fair price with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>.</p>
<p class="note">Pattern, writer and drawings are our own. A strip worked along its length is a standard construction; checked against Jo to the World, Joy of Motion Crochet, FaveCrafts and Book Riot bookmark round-ups (29 Nov 2026). Gauges from the Craft Yarn Council crochet ranges (thread from the lace range). Stitch counts are exact for the gauge; rows, size, yarn and time are estimates.</p>
</div></div></section>'''
bkm_faq = [
    ("How do you crochet a simple bookmark?", "Chain the length you want (about 29 chains for a 7 in bookmark with an edging in DK), work a single crochet in each chain from the 2nd chain from the hook, then chain 1, turn and single crochet across for about 6 rows. Add a single crochet edging and a tassel."),
    ("What size should a crochet bookmark be?", "About 7 in long and 1.75 to 2 in wide for a standard paperback, 6 x 1.5 in for small books and 8 x 2 in for hardbacks."),
    ("How much yarn does a crochet bookmark take?", "About 16 to 22 yards of DK cotton for a 7 x 1.75 in single crochet bookmark with an edging and tassel, or about 30 to 45 yards of size 10 thread, by our estimates."),
    ("What yarn is best for crochet bookmarks?", "Cotton, either DK or size 10 crochet thread. It's smooth, lies flat and won't leave fluff in the pages."),
    ("How long does it take to crochet a bookmark?", "About 25 to 40 minutes in DK with an edging and tassel, longer in fine thread, by our estimates."),
    ("How do you make a tassel for a crochet bookmark?", "Wrap yarn about 15 times round a 3 in piece of card, tie it at the top, cut the loops at the bottom, wrap a strand round the neck a few times and trim the ends level. Tie it to the end of the bookmark."),
]
SHOP_FOR["crochet-bookmark-pattern.html"] = ["crochet-knitting-pricing-calculator", "2027-crochet-knitting-planner", "christmas-gift-tags", "journaling-cards-3x4"]
page("crochet-bookmark-pattern.html", "Free Crochet Bookmark Pattern: Any Size, With Tassel",
     "Free crochet bookmark pattern: six drawn steps and a writer for any size in thread, fingering, DK or worsted, with chain, rows, edging, tassel and yarn.",
     bkm, bkm_faq, "Crochet bookmark pattern", app_name="Crochet bookmark pattern writer")
