# ---------------- 29 Nov 2026 run 30: CROCHET CHRISTMAS WREATH PATTERN (size writer) + USPS Christmas 2026 ship-by dates H2 (trio.py) ----------------
# Executed from build.py after plan29.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27/_ring27 from plan27).
# Indexing-first rule (DEMAND.md 29 Nov): this is the run's only NEW page; the rest of the run improves existing pages.
# Demand: 'crochet wreath pattern free christmas' (SERP 29 Nov: Yarnspirations Lily Sugar'n Cream Merry Christmas Wreath, Hanjan Crochet,
# Gathered colourful wreath, Love Life Yarn, Oombawka quick wreath, Ribblr mini wreath x2, Ravelry x8 listings; fixed sizes, no size writer).
# Pattern, drawings and wording are our own. Cover-a-foam-ring and sc-over-a-metal-ring are standard crochet methods.
# Gauge from Craft Yarn Council crochet ranges; strip size, yarn and time are our estimates. JS in assets/app.js (wr-*).
import math as _m30


def _wr_svg(step, label):
    if step == 1:
        s = (f'<circle cx="140" cy="94" r="62" fill="none" stroke="#d9c59a" stroke-width="22"/>'
             f'<path d="M78 94 H202" stroke="{_BERRY}" stroke-width="2.5" marker-end="url(#a30)" marker-start="url(#a30)"/>'
             f'<path d="M218 94 h22" stroke="{_TEAL}" stroke-width="2.5"/><path d="M191 94 h20" stroke="{_TEAL}" stroke-width="2.5"/>'
             f'<defs><marker id="a30" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="{_BERRY}"/></marker></defs>'
             f'<text x="140" y="86" {_T12} text-anchor="middle">outer size</text><text x="140" y="184" {_T12} text-anchor="middle">measure across the ring and how thick it is</text>')
    elif step == 2:
        rows = "".join(f'<rect x="{40 + r * 10}" y="58" width="9" height="72" rx="2" fill="{_TEAL}"/>' for r in range(12))
        s = rows + f'<text x="140" y="46" {_T12} text-anchor="middle">chain = distance round the tube</text><text x="140" y="176" {_T12} text-anchor="middle">rows of sc, ch 1 and turn</text>'
    elif step == 3:
        s = (f'<path d="M50 140 Q140 20 230 140" fill="none" stroke="{_TEAL}" stroke-width="26" stroke-linecap="round"/>'
             f'<text x="140" y="184" {_T12} text-anchor="middle">keep going until it reaches round the ring</text>')
    elif step == 4:
        s = (f'<circle cx="140" cy="94" r="60" fill="none" stroke="{_TEAL}" stroke-width="28"/>'
             f'<circle cx="140" cy="94" r="47" fill="none" stroke="{_INK}" stroke-width="2" stroke-dasharray="4 4"/>'
             f'<text x="140" y="184" {_T12} text-anchor="middle">wrap it round, seam the edges at the back</text>')
    elif step == 5:
        lf = f'<path d="M70 96 Q100 56 130 96 Q100 136 70 96z" fill="{_TEAL}" stroke="{_INK}" stroke-width="1.5"/><path d="M70 96 H130" stroke="{_INK}" stroke-width="1"/>'
        s = (lf + f'<circle cx="172" cy="88" r="12" fill="{_BERRY}"/><circle cx="196" cy="104" r="12" fill="{_BERRY}"/><circle cx="170" cy="114" r="12" fill="{_BERRY}"/>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">crochet leaves and stuffed berries</text>')
    else:
        leaves = "".join(f'<ellipse cx="{140 + 60 * _m30.cos(a):.1f}" cy="{92 + 60 * _m30.sin(a):.1f}" rx="13" ry="6" transform="rotate({_m30.degrees(a) + 90:.0f} {140 + 60 * _m30.cos(a):.1f} {92 + 60 * _m30.sin(a):.1f})" fill="#226e69"/>'
                         for a in [2 * _m30.pi * i / 16 for i in range(16)])
        s = (f'<circle cx="140" cy="92" r="60" fill="none" stroke="{_TEAL}" stroke-width="26"/>{leaves}'
             f'<circle cx="122" cy="146" r="6" fill="{_BERRY}"/><circle cx="158" cy="146" r="6" fill="{_BERRY}"/><circle cx="140" cy="38" r="6" fill="{_BERRY}"/>'
             f'<path d="M140 150 l-24 -12 v24z M140 150 l24 -12 v24z" fill="{_BERRY}"/><circle cx="140" cy="150" r="5" fill="{_GOLD}"/>'
             f'<path d="M140 32 V10" stroke="{_GOLD}" stroke-width="3"/>'
             f'<text x="140" y="192" {_T12} text-anchor="middle">sew on leaves, berries, a bow and a loop</text>')
    return _svg12(s, label)


WR_STEPS = [(1, "1. Measure the ring", "Measure your foam wreath ring across the outside and how thick the tube is. For a flat-backed ring, wrap a tape measure round it and divide by 3.14 to get the thickness."),
            (2, "2. Chain the width, work rows", "Chain enough to reach round the tube (the writer gives the count), then work rows of single crochet, turning with ch 1, so the strip stretches snugly round it."),
            (3, "3. Work until it goes round", "Keep adding rows until the strip reaches round the middle of the ring. Change colour every few rows for candy-cane bands."),
            (4, "4. Wrap and seam", "Wrap the strip round the ring with the right side out. Sew or slip stitch the long edges together at the back, then join the two short ends."),
            (5, "5. Make the trims", "Crochet holly leaves and small stuffed berries, plus a bow if you like. The writer says how many for your size."),
            (6, "6. Decorate and hang", "Pin the trims in place, step back to check the spacing, then sew them on. Add a chained hanging loop at the top.")]

wr = top("Free crochet Christmas wreath pattern (any size)", "A crochet wreath lasts for years, never drops needles and makes a lovely handmade gift. Choose your ring size and yarn and the writer gives the strip that covers a foam ring (or the stitches over a metal ring), how many holly leaves and berries to make, and how much yarn and time it takes, in US or UK terms.", "Crochet wreath pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet a Christmas wreath, <strong>crochet a strip of single crochet</strong> wide enough to wrap round a foam wreath ring and long enough to go round it, <strong>sew it on at the back</strong>, then add crochet holly leaves, berries and a bow. For a <strong>12 in ring 2 in thick</strong> in worsted yarn, chain about 20, work about 110 rows, and allow roughly 160 to 220 yards of green and 4 to 6 hours, by our estimates. No foam ring? Work single crochet over a metal ring and cover it with leaves.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet wreath pattern writer</h3>
<div class="row2"><div class="field"><label for="wr-m">Base</label><select id="wr-m"><option value="foam" selected>Foam ring (covered)</option><option value="hoop">Metal or wooden ring</option></select></div>
<div class="field"><label for="wr-d">Ring size across (in)</label><input type="number" id="wr-d" value="12" min="3" max="24" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field" id="wr-thf"><label for="wr-th">Ring thickness (in)</label><input type="number" id="wr-th" value="2" min="0.5" max="4" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="wr-y">Yarn</label><select id="wr-y"><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky (5)</option><option value="6">Super bulky (6)</option></select></div></div>
<div class="row2"><div class="field"><label for="wr-s">Stitch for the strip</label><select id="wr-s"><option value="sc" selected>Single crochet (firm)</option><option value="hdc">Half double (quicker)</option></select></div>
<div class="field"><label for="wr-dec">Decoration</label><select id="wr-dec"><option value="cluster" selected>Holly cluster and bow</option><option value="all">Holly leaves all round</option><option value="stripe">Candy stripes and bow</option></select></div></div>
<div class="row2"><div class="field"><label for="wr-t">Terms</label><select id="wr-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div>
<div class="field"><label for="wr-n">How many wreaths</label><input type="number" id="wr-n" value="1" min="1" max="50" step="1" inputmode="numeric"></div></div>
</div><div class="result" aria-live="polite" id="wr-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a wreath, step by step</h2>
<div class="gq-figs">{_cards27(_wr_svg, WR_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>A wreath ring:</strong> a round foam wreath form from a craft shop (a 10 to 14 in ring suits most doors), or a metal or wooden ring for a flat, quick wreath. A mini wreath ornament can use a 3 to 4 in macrame ring or a plastic bangle.</li>
<li><strong>Yarn:</strong> green worsted or chunky acrylic for the cover and leaves (it holds its colour and shrugs off damp on a sheltered door), plus red for berries and the bow. Cotton or wool look softer indoors.</li>
<li><strong>Hook:</strong> a size or so smaller than the yarn label suggests so the cover is firm and the foam doesn't show through.</li>
<li><strong>Also:</strong> a tapestry needle, a little stuffing or yarn scraps for the berries, pins, and ribbon or yarn for hanging.</li></ul>
<p>New to crochet? Learn the stitches in <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a>, and the start of each berry in <a href="{href("how-to-crochet-magic-ring.html")}">how to make a magic ring</a>.</p>
<h2>Wreath sizes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Use</th><th>Ring across</th><th>Worsted strip yarn (sc)</th></tr></thead><tbody>
<tr><td>Tree ornament or gift topper</td><td>3 to 4 in</td><td>sc over a ring: about 6 to 10 yd</td></tr>
<tr><td>Window, small door or wall</td><td>8 to 10 in (1.5 in thick)</td><td>about 75 to 140 yd</td></tr>
<tr><td>Most front doors</td><td>12 to 14 in (2 in thick)</td><td>about 160 to 260 yd</td></tr>
<tr><td>Large door or over a fireplace</td><td>16 to 18 in (2 to 2.5 in thick)</td><td>about 220 to 420 yd</td></tr></tbody></table></div>
<p>Yardage is our estimate for the cover only; leaves, berries and a bow add more (the writer adds them up). A common decorating rule of thumb is a wreath about half to two-thirds the width of the door, but a smaller crochet wreath on a hook at eye level looks lovely too.</p>
<h2>Holly leaf, berry and bow (US terms)</h2>
<ul><li><strong>Holly leaf:</strong> ch 9. In the 2nd ch from the hook: sl st, sc, hdc, dc, (ch 2, sl st in the top of the dc for a point), dc, hdc, sc, and 3 sc in the last ch to turn round the end. Work back along the other side of the chain: sc, hdc, dc, (point), dc, hdc, sc, sl st. Fasten off, leaving a tail to sew with. For a plain leaf, skip the points.</li>
<li><strong>Berry:</strong> magic ring with 6 sc; round 2: 2 sc in each (12); round 3: sc round (12); round 4: sc2tog round (6). Push in a little stuffing or the yarn tail, then pull the last stitches closed.</li>
<li><strong>Bow:</strong> a strip of sc about 1.5 in tall and twice the bow width long, sewn into a loop and flattened, with a shorter strip folded into a V for the tails and yarn wrapped tightly round the middle. The writer gives the chain counts.</li></ul>
<p>In UK terms, sc is dc, hdc is htr and dc is tr; see the <a href="{href("crochet-terms.html")}">US vs UK crochet terms</a> chart.</p>
<h2>Ideas and variations</h2>
<ul><li><strong>Candy-cane wreath:</strong> change between red and white every inch of rows on the strip for bands that wrap round the ring.</li>
<li><strong>Poinsettia wreath:</strong> swap the holly cluster for three <a href="{href("crochet-poinsettia-pattern.html")}">crochet poinsettias</a> (choose Gift topper or wreath trim in that writer).</li>
<li><strong>Snowy wreath:</strong> cover in white or cream and add <a href="{href("crochet-snowflake-pattern.html")}">crochet snowflakes</a> instead of holly.</li>
<li><strong>Bauble wreath:</strong> sew small <a href="{href("crochet-christmas-ornament-pattern.html")}">crochet baubles</a> round a green ring, or add a tiny <a href="{href("crochet-gnome-pattern.html")}">gnome</a> at the bottom.</li>
<li><strong>Heart wreath for Valentine's:</strong> keep the ring and swap the trims for <a href="{href("how-to-crochet-a-heart.html")}">crochet hearts</a>.</li>
<li><strong>Mini wreath ornaments:</strong> choose a metal ring of 3 to 4 in in the writer; they're quick stocking fillers and craft fair sellers.</li></ul>
<h2>Selling crochet wreaths</h2>
<p>Wreaths are a showpiece at Christmas fairs, but they take hours, so price your time honestly with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>, and see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a> for quicker items to fill the table. Posting them? Check the <a href="{href("etsy-shipping-calculator.html")}#christmas">Christmas 2026 shipping deadlines</a>: a 12 in wreath needs a box, so dimensional weight can apply. Planning gifts instead? Add it to the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a> to check it fits before Christmas.</p>
<p class="note">Pattern, writer and drawings are our own. Covering a foam ring with a crochet strip and working single crochet over a ring are standard methods; checked against free wreath patterns from Yarnspirations (Lily Sugar'n Cream), Hanjan Crochet, Gathered and Love Life Yarn (29 Nov 2026). Gauge from the Craft Yarn Council crochet ranges. Stitch counts follow from your measurements; strip length, yarn and time are estimates, so wrap the strip round your ring and check as you go.</p>
</div></div></section>'''
wr_faq = [
    ("How do you crochet a Christmas wreath for beginners?", "Crochet a strip of single crochet wide enough to wrap round a foam wreath ring and long enough to go round it, sew the long edges together at the back, then sew on crochet holly leaves, berries and a bow. It uses only chains and basic stitches."),
    ("How much yarn do I need to crochet a wreath?", "For a 12 in foam ring 2 in thick, about 160 to 220 yards of worsted yarn for the cover, plus about 30 to 45 yards for leaves, berries and a bow, by our estimates. The writer works it out for your ring and yarn."),
    ("What size foam ring for a crochet wreath?", "A 10 to 14 in foam ring with a tube about 1.5 to 2 in thick suits most doors and walls. Use 3 to 4 in metal rings for mini wreath ornaments."),
    ("Can you crochet a wreath without a foam ring?", "Yes. Work single crochet over a metal, wooden or macrame ring until it's covered, then sew leaves all round for fullness. It's flatter and quicker than covering a foam ring."),
    ("How long does it take to crochet a wreath?", "About 4 to 6 hours for a 12 in covered wreath in worsted yarn with holly and a bow, and well under an hour for a 3 in mini wreath, by our estimates. Chunky yarn is quicker."),
    ("How do you crochet holly leaves?", "Chain 9 and work sl st, sc, hdc, dc, a ch-2 point, dc, hdc, sc along the chain, 3 sc in the last chain, then the same back along the other side. Make them in dark green and sew two or three together with red berries."),
    ("Can a crochet wreath go on an outside door?", "On a covered porch, yes, especially in acrylic yarn. Rain and frost will soak and stretch it, so bring it in during bad weather."),
]
SHOP_FOR["crochet-wreath-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-planner-budget", "christmas-gift-tags", "2027-crochet-knitting-planner"]
page("crochet-wreath-pattern.html", "Free Crochet Christmas Wreath Pattern (Any Size)",
     "Free crochet Christmas wreath pattern for beginners: six drawn steps and a writer for any ring size, with the strip, holly leaves, berries, bow, yarn and time.",
     wr, wr_faq, "Crochet wreath pattern", app_name="Crochet wreath pattern writer")
