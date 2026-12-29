# ---------------- 1 Dec 2026 run 39: FREE CROCHET MITTENS PATTERN (writer for any size, full mittens or fingerless mitts) ----------------
# Executed from build.py after plan38.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27/_ring27 from plan27,
# MKS sizes match /how-to-knit-mittens (plan21)).
# Quality rules (DEMAND.md 30 Nov): this is the run's only NEW page; the rest of the run improves existing pages
# (fingerless mitts H2 + FAQ on /how-to-knit-mittens; links in from the hat, gift planner and knit mitten pages).
# Demand: 'how to crochet mittens easy free pattern' (SERP 1 Dec: EasyCrochet easy crochet mittens x2, Jo to the World easy mittens,
# Briana K Designs one-piece mittens x3, A Crocheted Simplicity, Love Life Yarn x2, Yarnspirations Red Heart crochet mittens,
# Ravelry x6); seasonal December peak. Each is one pattern in 1 to 4 fixed sizes; none writes the rounds for any hand or yarn,
# and none switches to fingerless mitts. We had a knit mitten writer only.
# Construction: worked top down in the round from a magic ring at the fingertips, flat-circle increases to the hand width, worked
# even, a chain-and-skip thumb opening, rounds to the wrist, a post-stitch rib or sc cuff, then the thumb in rounds around the opening.
# All standard crochet technique; gauges, yardage and time are our estimates. JS in assets/app.js (ccm-*).

_MIT39, _MIT39B = "#2f8f8a", "#5fb3ad"


def _ccm_svg(step, label):
    Y, Y2 = _MIT39, _MIT39B
    if step == 1:
        s = (f'<circle cx="140" cy="88" r="16" fill="none" stroke="{_INK}" stroke-width="3"/>{_ring27(140, 88, 16, 6, Y)}'
             f'<text x="140" y="150" {_T12} text-anchor="middle">start at the fingertips:</text><text x="140" y="168" {_T12} text-anchor="middle">6 stitches in a magic ring</text>')
    elif step == 2:
        s = ("".join(f'<circle cx="140" cy="92" r="{r}" fill="none" stroke="{c}" stroke-width="9"/>' for r, c in ((8, Y), (17, Y2), (26, Y), (35, Y2)))
             + "".join(f'<circle cx="{140 + 35 * _m27.cos(a):.1f}" cy="{92 + 35 * _m27.sin(a):.1f}" r="4" fill="{_GOLD}"/>' for a in [i * 1.047 for i in range(6)])
             + f'<text x="140" y="160" {_T12} text-anchor="middle">add 6 stitches a round until</text><text x="140" y="178" {_T12} text-anchor="middle">it fits around your hand</text>')
    elif step == 3:
        s = (f'<path d="M96 160 v-80 q0 -46 44 -46 q44 0 44 46 v80 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M98 {150 - i * 14} h84" stroke="{Y2}" stroke-width="2"/>' for i in range(5))
             + f'<path d="M198 34 v126" stroke="{_GOLD}" stroke-width="2"/><path d="M194 34 h8 M194 160 h8" stroke="{_GOLD}" stroke-width="2"/>'
             + f'<text x="140" y="186" {_T12} text-anchor="middle">work even rounds: a tube for the hand</text>')
    elif step == 4:
        s = (f'<path d="M96 168 v-88 q0 -46 44 -46 q44 0 44 46 v88 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + f'<rect x="96" y="112" width="22" height="16" rx="3" fill="#fbf8f2" stroke="{_INK}" stroke-width="1.5"/>'
             + "".join(f'<circle cx="{100 + i * 5}" cy="112" r="2.4" fill="none" stroke="{_BERRY}" stroke-width="1.5"/>' for i in range(4))
             + f'<text x="40" y="104" {_T12}>chain, skip:</text><text x="40" y="120" {_T12}>thumb hole</text>'
             + f'<text x="140" y="190" {_T12} text-anchor="middle">one round makes the opening</text>')
    elif step == 5:
        s = (f'<path d="M96 140 v-60 q0 -46 44 -46 q44 0 44 46 v60 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + f'<rect x="96" y="104" width="22" height="16" rx="3" fill="#fbf8f2" stroke="{_INK}" stroke-width="1.5"/>'
             + f'<rect x="96" y="140" width="88" height="34" fill="{Y2}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M{102 + i * 8} 142 v30" stroke="{Y}" stroke-width="3"/>' for i in range(11))
             + f'<text x="140" y="192" {_T12} text-anchor="middle">rounds to the wrist, then a ribbed cuff</text>')
    else:
        s = (f'<path d="M110 172 v-92 q0 -46 44 -46 q44 0 44 46 v92 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + f'<path d="M110 136 v42 h88 v-42" fill="{Y2}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M{116 + i * 8} 138 v38" stroke="{Y}" stroke-width="3"/>' for i in range(11))
             + f'<path d="M110 122 q-30 -2 -34 -34 q0 -14 12 -14 q14 0 22 26 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + f'<text x="140" y="196" {_T12} text-anchor="middle">crochet the thumb around the hole</text>')
    return _svg12(s, label)


def _ccm_pair():
    """Finished full mitten + fingerless mitt, side by side."""
    Y, Y2 = _MIT39, _MIT39B
    a = (f'<path d="M40 176 v-90 q0 -50 46 -50 q46 0 46 50 v90 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
         + f'<path d="M40 140 v40 h92 v-40" fill="{Y2}" stroke="{_INK}" stroke-width="2"/>' + "".join(f'<path d="M{46 + i * 8} 142 v36" stroke="{Y}" stroke-width="3"/>' for i in range(11))
         + f'<path d="M40 126 q-28 -2 -30 -34 q0 -14 11 -14 q14 0 19 26 z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>')
    b = (f'<path d="M160 176 v-112 h92 v112 z" fill="{_BERRY}" stroke="{_INK}" stroke-width="2"/>'
         + f'<path d="M160 64 h92 v12 h-92 z" fill="#d8678f" stroke="{_INK}" stroke-width="1.5"/>'
         + f'<path d="M160 140 v40 h92 v-40" fill="#d8678f" stroke="{_INK}" stroke-width="2"/>' + "".join(f'<path d="M{166 + i * 8} 142 v36" stroke="{_BERRY}" stroke-width="3"/>' for i in range(11))
         + f'<path d="M160 122 q-24 -2 -26 -26 h22 z" fill="{_BERRY}" stroke="{_INK}" stroke-width="2"/>')
    return _svg12(a + b, "Two finished crochet makes: a full mitten with a ribbed cuff and thumb, and a fingerless mitt open at the knuckles")


CCM_STEPS = [(1, "1. Start at the fingertips", "Make a magic ring and work 6 single crochet (or 8 half double) into it. Pull it closed. The mitten grows from the tip down to the wrist."),
             (2, "2. Increase to the hand width", "Add the same number of stitches every round, like a flat circle, until you reach the stitch count the writer gives. The top of a mitten is just a small circle."),
             (3, "3. Work the hand", "Now work even rounds with no increases. The circle turns into a tube. Try it on: stop when it reaches the base of your thumb."),
             (4, "4. Make the thumb hole", "On one round, chain a few stitches and skip the same number of stitches, then carry on round. Next round, work into the chains as normal stitches."),
             (5, "5. Down to the wrist and the cuff", "Work even rounds to the wrist, then the cuff: a ribbed band of front and back post stitches, or plain rounds of single crochet."),
             (6, "6. Crochet the thumb", "Join yarn at the hole, work round its edge plus a stitch at each corner, and work even rounds to the thumb length. Close the top with decreases. Weave in the ends.")]

CCM_SIZES = [("0", "Toddler (2 to 4 years)", "5.5", "4.75"), ("1", "Child (4 to 6)", "6", "5.25"), ("2", "Child (6 to 8)", "6.5", "5.75"),
             ("3", "Child 8 to 10 / women's S", "7", "6.5"), ("4", "Women's M", "7.5", "7"), ("5", "Women's L / men's S", "8", "7.25"),
             ("6", "Men's M", "8.5", "7.75"), ("7", "Men's L", "9", "8")]
ccm_opts = "".join(f'<option value="{k}"{" selected" if k == "4" else ""}>{e(n)} ({c} in hand)</option>' for k, n, c, _ in CCM_SIZES) + '<option value="m">My own measurements</option>'


def _ccm_row(n, c, L):
    c, L = float(c), float(L)
    yd_sc = 2 * (c * (L + (1.5 if L < 6 else 2)) + 0.37 * c * L * 0.3) * 1.0
    return (f"<tr><td>{e(n)}</td><td>{c:g} in ({round(c * 2.54, 1)} cm)</td><td>{L:g} in ({round(L * 2.54, 1)} cm)</td>"
            f"<td>{round(L * 0.4 * 4) / 4:g} in</td><td>{round(yd_sc * 0.85 / 10) * 10:.0f} to {round(yd_sc * 1.15 / 10) * 10:.0f} yd</td></tr>")


ccm_rows = "".join(_ccm_row(n, c, L) for _, n, c, L in CCM_SIZES)

ccm = top("Free crochet mittens pattern (any size)", "Crochet mittens are worked from the fingertips down in rounds, with a simple chain-and-skip hole for the thumb. Pick a size and yarn and the writer gives every round for your pair, from toddler to men's large, or turns them into fingerless mitts, in US or UK terms with the yarn and time.", "Crochet mittens pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet mittens, start at the <strong>fingertips with 6 single crochet in a magic ring</strong> and <strong>add 6 stitches a round</strong> until the circle fits round your hand (30 stitches for a women's medium in worsted). Work even rounds to the base of the thumb, then on one round <strong>chain 5 and skip 5</strong> to leave a thumb hole. Carry on to the wrist, add a <strong>2 in ribbed cuff</strong>, then crochet the thumb in rounds around the hole. A pair of adult mittens in worsted takes roughly <strong>140 to 200 yards</strong> and 3 to 5 hours.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet mitten pattern writer</h3>
<div class="row2"><div class="field"><label for="ccm-z">Size</label><select id="ccm-z">{ccm_opts}</select></div>
<div class="field" id="ccm-own" hidden><label for="ccm-c">Hand around x wrist to fingertip (in)</label><div class="row2"><input type="number" id="ccm-c" value="7.5" min="4" max="11" step="0.25" inputmode="decimal" aria-label="Hand circumference in inches"><input type="number" id="ccm-l" value="7" min="3.5" max="9.5" step="0.25" inputmode="decimal" aria-label="Wrist to fingertip length in inches"></div></div></div>
<div class="row2"><div class="field"><label for="ccm-f">Style</label><select id="ccm-f"><option value="full" selected>Full mittens</option><option value="fl">Fingerless mitts (open at the knuckles)</option></select></div>
<div class="field"><label for="ccm-y">Yarn</label><select id="ccm-y"><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky / bulky (5)</option></select></div></div>
<div class="row2"><div class="field"><label for="ccm-s">Stitch</label><select id="ccm-s"><option value="sc" selected>Single crochet (dense, warmest)</option><option value="hdc">Half double crochet (quicker, softer)</option></select></div>
<div class="field"><label for="ccm-g">Your swatch: stitches per 4 in (optional)</label><input type="number" id="ccm-g" placeholder="leave blank for a typical firm gauge" min="6" max="30" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="ccm-k">Cuff</label><select id="ccm-k"><option value="rib" selected>Ribbed (front and back post stitches)</option><option value="sc">Plain rounds (easiest)</option><option value="long">Long ribbed (tucks into sleeves)</option></select></div>
<div class="field"><label for="ccm-t">Terms</label><select id="ccm-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
</div><div class="result" aria-live="polite" id="ccm-out" data-rc="{href("row-counter.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_ccm_pair()}<figcaption><strong>Two ways to finish.</strong> Our own drawing: a full mitten with a ribbed cuff, and a fingerless mitt that stops at the knuckles. The writer does both.</figcaption></div></figure></div>
<h2>How to crochet mittens, step by step</h2>
<div class="gq-figs">{_cards27(_ccm_svg, CCM_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> a soft worsted (weight 4) is the easiest to start with. Wool and wool blends are warmest; acrylic is cheap and washable, which matters for children's mittens. The writer says how much for your size.</li>
<li><strong>Hook:</strong> about half a size smaller than the yarn label suggests, so the fabric is dense and wind can't get through. For worsted that's about 4.5 to 5 mm (7 to H-8).</li>
<li><strong>Also:</strong> a stitch marker for the first stitch of each round (you'll work in a spiral), a tape measure and a tapestry needle.</li></ul>
<p>New to crochet? Learn the stitches in <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a>, the start in <a href="{href("how-to-crochet-magic-ring.html")}">how to make a magic ring</a>, and the thumb top in <a href="{href("how-to-crochet-decrease.html")}">how to decrease in crochet</a>.</p>
<h2>Mitten size chart</h2>
<p>Measure round the hand at the knuckles, not counting the thumb, and from the wrist crease to the tip of the middle finger. Mittens are made the same size as the hand or a touch bigger, so you can move your fingers.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Size</th><th>Hand around</th><th>Wrist to fingertip</th><th>Wrist to thumb hole</th><th>Yarn per pair (worsted sc)</th></tr></thead><tbody>{ccm_rows}</tbody></table></div>
<p>Hand sizes are typical figures, the same as on our <a href="{href("how-to-knit-mittens.html")}">knitted mitten pattern</a>; measure the hand you're making for if you can. Thumb-hole heights and yarn amounts are our estimates for a standard ribbed cuff.</p>
<h2>Why start at the fingertips?</h2>
<p>Working top down means you can try the mitten on as you go. The fingertip circle sets the width, so once it fits round your hand you just keep going until it reaches your thumb, then your wrist. Nothing to guess and no sewing at the end. It also means both mittens are the same, so either one fits either hand.</p>
<h2>Getting the thumb right</h2>
<p>The thumb hole is a single round where you chain some stitches and skip the same number. On the thumb, you work round the skipped stitches on one side and the chains on the other, plus one extra stitch at each corner. Those corner stitches close the little gaps that mittens tend to get. If you still see a hole, pull it shut with the yarn tail when you <a href="{href("how-to-weave-in-ends.html")}">weave in the ends</a>.</p>
<p>Too tight to get your thumb in? Undo the thumb-hole round and chain one or two more. Too baggy? Chain fewer.</p>
<h2>Fingerless mitts</h2>
<p>Choose "Fingerless mitts" in the writer and the pattern starts with a chain ring at the knuckles instead of the fingertip circle. You work down to the wrist the same way, add the cuff, and give the thumb just a few rounds. They're quicker, use about a third less yarn and let you type, scroll and drive, which makes them a popular gift for teens and office workers. Add a round of single crochet at the top edge so it doesn't stretch.</p>
<h2>Matching sets and gifts</h2>
<ul><li><strong>Hat and mittens:</strong> use the same yarn for a <a href="{href("how-to-crochet-a-hat.html")}">crochet hat</a> (every round written for any head) and an <a href="{href("crochet-headband-pattern.html")}">ear warmer</a>, and keep feet warm too with our <a href="{href("crochet-slippers-pattern.html")}">crochet slippers pattern</a> (any shoe size).</li>
<li><strong>Scarf:</strong> finish the set with <a href="{href("how-to-crochet-a-scarf.html")}">how to crochet a scarf</a> or a quick <a href="{href("how-to-crochet-a-cowl.html")}">cowl</a>.</li>
<li><strong>Children's mittens:</strong> chain a long cord, about the child's arm span, and sew one end to each cuff so they can't get lost.</li>
<li><strong>Making several before Christmas?</strong> Check they'll be done in time with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>.</li></ul>
<h2>How long do crochet mittens take?</h2>
<p>About 3 to 5 hours for a pair of adult mittens in worsted single crochet, 2 to 3 hours for a child's pair, and less for fingerless mitts or half double crochet, by our estimates. Chunky yarn is quickest. A <a href="{href("row-counter.html")}">row counter</a> helps you make the second mitten exactly like the first.</p>
<h2>Selling crochet mittens</h2>
<p>Mittens sell best in sets with a hat, and in child sizes for winter fairs. Count your yarn and hours with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>, and see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a> for other quick sellers.</p>
<p class="note">Pattern, writer and drawings are our own. Working mittens top down from a magic ring with a chain-and-skip thumb opening and a post-stitch rib cuff is standard crochet technique, checked against free crochet mitten patterns from EasyCrochet, Jo to the World, Briana K Designs, A Crocheted Simplicity and Yarnspirations (1 Dec 2026). Hand sizes are typical figures; gauges, yarn and time are estimates, so try the mitten on as you go.</p>
</div></div></section>'''
ccm_faq = [
    ("Are crochet mittens easy for beginners?", "Yes. If you can make a magic ring, single crochet and work in rounds, you can make mittens. The thumb is just one round where you chain and skip a few stitches."),
    ("How many stitches do I need for crochet mittens?", "Multiply the hand measurement by your stitches per inch. For a women's medium hand (7.5 in) in worsted single crochet at about 4 stitches per inch that's 30 stitches; for a child of 4 to 6 about 24."),
    ("How much yarn do I need to crochet mittens?", "A pair of adult mittens in worsted takes roughly 140 to 200 yards; children's mittens about 70 to 120 yards; fingerless mitts about a third less, by our estimates. The writer works it out for your size."),
    ("What hook size is best for crochet mittens?", "Go about half a size smaller than the yarn label says so the fabric is dense and warm: around 4.5 to 5 mm (7 to H-8) for worsted yarn, 3.75 to 4 mm for DK and 6 to 6.5 mm for chunky."),
    ("Should crochet mittens be top down or cuff up?", "Either works. Top down from the fingertips is easiest for beginners because you can try it on and stop at the right length; cuff-up patterns start with the rib and close the top at the end."),
    ("How do you crochet a thumb on mittens?", "On one round, chain a few stitches and skip the same number. Later, join yarn at that hole and work round it, one stitch in each skipped stitch and chain plus one at each corner, then work rounds to the thumb length and close the top with decreases."),
    ("How do I make crochet fingerless gloves?", "Start with a chain ring as wide as your hand at the knuckles instead of the fingertip circle, work rounds down to the wrist with a thumb hole on the way, add a cuff, and crochet just a few rounds on the thumb. Choose Fingerless mitts in the writer for the numbers."),
]
exec((ROOT / "rec71.py").read_text())  # 30 Dec run 71: warmest stitch table + layers drawing, thumb-corner drawing, second-mitten yarn check, problems, how-we-checked
SHOP_FOR["crochet-mittens-pattern.html"] = ["crochet-knitting-pricing-calculator", "2027-crochet-knitting-planner", "yarn-stash-tracker", "christmas-gift-planner-budget"]
page("crochet-mittens-pattern.html", "Free Crochet Mittens Pattern (Any Size, or Fingerless)",
     "Free crochet mittens pattern with a writer for any size from toddler to men's large: every round, the thumb, cuff, yarn and time, or fingerless mitts.",
     ccm, ccm_faq, "Crochet mittens pattern", app_name="Crochet mitten pattern writer")
