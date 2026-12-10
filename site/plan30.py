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


def _wr_holly_svg():
    # our own drawing: holly leaf worked along both sides of a chain of 9, with the stitch heights labelled
    T = 'font-family="Inter,sans-serif" font-size="13" fill="#1f2a44"'
    bg = '<rect width="420" height="210" rx="10" fill="#f6f1e6"/>'
    # leaf outline with two points per side
    leaf = ('<path d="M52 105 C80 78 104 70 128 76 L150 48 L162 74 C190 68 214 66 238 74 L262 46 L272 76 C300 82 330 92 360 105 '
            'C330 118 300 128 272 134 L262 164 L238 136 C214 144 190 142 162 136 L150 162 L128 134 C104 140 80 132 52 105Z" '
            'fill="#2f7d4a" stroke="#1f2a44" stroke-width="1.5"/>')
    chain = "".join(f'<ellipse cx="{70 + i * 34}" cy="105" rx="13" ry="6" fill="none" stroke="#f6f1e6" stroke-width="2"/>' for i in range(9))
    lab = (f'<text x="60" y="30" {T}>sl st</text><path d="M72 36 L70 92" stroke="#b8326a" stroke-width="1.5"/>'
           f'<text x="96" y="30" {T}>sc, hdc</text><path d="M114 36 L114 78" stroke="#b8326a" stroke-width="1.5"/>'
           f'<text x="146" y="22" {T}>ch-2 point</text><path d="M160 26 L152 46" stroke="#b8326a" stroke-width="1.5"/>'
           f'<text x="200" y="30" {T}>dc</text><path d="M206 36 L204 68" stroke="#b8326a" stroke-width="1.5"/>'
           f'<text x="404" y="156" {T} text-anchor="end">3 sc round</text><text x="404" y="172" {T} text-anchor="end">the end</text><path d="M372 142 L358 110" stroke="#b8326a" stroke-width="1.5"/>'
           f'<text x="200" y="190" {T} text-anchor="middle">ch 9, work along one side, round the end,</text><text x="200" y="205" {T} text-anchor="middle">then back along the other side</text>')
    return _svg12(bg + leaf + chain + lab, "Holly leaf: a chain of 9 worked along both sides with slip stitch, single, half double and double crochet, a chain-2 point on each side and 3 single crochet round the end", "0 0 420 214")


WR_STEPS = [(1, "1. Measure the ring", "Measure your foam wreath ring across the outside and how thick the tube is. For a flat-backed ring, wrap a tape measure round it and divide by 3.14 to get the thickness."),
            (2, "2. Chain the width, work rows", "Chain enough to reach round the tube (the writer gives the count), then work rows of single crochet, turning with ch 1, so the strip stretches snugly round it."),
            (3, "3. Work until it goes round", "Keep adding rows until the strip reaches round the middle of the ring. Change colour every few rows for candy-cane bands."),
            (4, "4. Wrap and seam", "Wrap the strip round the ring with the right side out. Sew or slip stitch the long edges together at the back, then join the two short ends."),
            (5, "5. Make the trims", "Crochet holly leaves and small stuffed berries, plus a bow if you like. The writer says how many for your size."),
            (6, "6. Decorate and hang", "Pin the trims in place, step back to check the spacing, then sew them on. Add a chained hanging loop at the top.")]

wr = top("Free crochet Christmas wreath pattern (any size)", "A crochet wreath lasts for years, never drops needles and makes a lovely handmade gift. Choose your ring size and yarn and the writer gives the strip that covers a foam ring (or the stitches over a metal ring), how many holly leaves and berries to make, and how much yarn and time it takes, in US or UK terms.", "Crochet wreath pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> crochet a <strong>strip of single crochet</strong> that wraps round a foam wreath ring, <strong>sew it closed at the back</strong>, then add crochet holly leaves, berries and a bow. A <strong>12 in ring 2 in thick</strong> in worsted yarn takes about 20 chains wide, 110 rows, 160 to 220 yards of green and 4 to 6 hours (our estimates; the writer below sizes it to your ring).</div><p class="note" style="margin-top:8px">Updated 10 December 2026.</p></div></section>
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
<h2 id="base">Which wreath base should I use?</h2>
<p>The base sets how full the wreath looks and how long it takes. A foam ring gives the classic plump wreath; a flat ring is much quicker.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Base</th><th>Look</th><th>How to cover it</th><th>Good for</th></tr></thead><tbody>
<tr><td>Foam wreath ring</td><td>Round, plump, classic</td><td>Sew a single crochet strip round it (the writer sizes it)</td><td>Front doors, gifts, selling</td></tr>
<tr><td>Pool noodle</td><td>Round and plump, cheap</td><td>Bend into a ring, join the ends with strong tape, then cover like a foam ring (measure the tube, about 2.5 in thick)</td><td>Big wreaths on a budget</td></tr>
<tr><td>Embroidery hoop (inner ring)</td><td>Flat, modern, Scandi</td><td>Single crochet over the ring, or leave the wood bare and sew a cluster of leaves on one side</td><td>Walls, windows, quick gifts</td></tr>
<tr><td>Metal or macrame ring</td><td>Flat and neat</td><td>Single crochet over the ring until covered, then add leaves all round</td><td>Mini ornaments (3 to 4 in), quick wreaths</td></tr>
<tr><td>Wire wreath frame</td><td>Full, if you add lots of leaves</td><td>Wrap in green yarn first, then tie on many leaves and berries</td><td>Using up scraps</td></tr></tbody></table></div>
<p>Wood and metal rings show through gaps, so wrap them in matching yarn first if you're adding only a few leaves. For a pool noodle, choose a thick one and tape the join well; the crochet cover hides the tape.</p>
<h2 id="holly">Holly leaf, berry and bow (US terms)</h2>
<div class="gq-figs"><figure class="gq-fig"><div>{_wr_holly_svg()}<figcaption><strong>The holly leaf.</strong> Our own drawing: one chain of 9 worked along both sides, with a chain-2 point on each side.</figcaption></div></figure></div>
<ul><li><strong>Holly leaf:</strong> ch 9. In the 2nd ch from the hook: sl st, sc, hdc, dc, (ch 2, sl st in the top of the dc for a point), dc, hdc, sc, and 3 sc in the last ch to turn round the end. Work back along the other side of the chain: sc, hdc, dc, (point), dc, hdc, sc, sl st. Fasten off, leaving a tail to sew with. For a plain leaf, skip the points.</li>
<li><strong>Berry:</strong> magic ring with 6 sc; round 2: 2 sc in each (12); round 3: sc round (12); round 4: sc2tog round (6). Push in a little stuffing or the yarn tail, then pull the last stitches closed.</li>
<li><strong>Bow:</strong> a strip of sc about 1.5 in tall and twice the bow width long, sewn into a loop and flattened, with a shorter strip folded into a V for the tails and yarn wrapped tightly round the middle. The writer gives the chain counts.</li></ul>
<p>In UK terms, sc is dc, hdc is htr and dc is tr; see the <a href="{href("crochet-terms.html")}">US vs UK crochet terms</a> chart.</p>
<h2 id="fix">Crochet wreath problems and fixes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Problem</th><th>Why</th><th>Fix</th></tr></thead><tbody>
<tr><td>Foam or ring shows through</td><td>Stitches too loose, or the strip is stretched too far</td><td>Use a hook a size smaller, or add 1 to 2 chains to the width so it isn't pulled tight. A green foam ring hides gaps best.</td></tr>
<tr><td>Strip won't meet at the back</td><td>Too few chains for the tube</td><td>Add rows along one long edge, or redo the strip 2 chains wider.</td></tr>
<tr><td>Cover bunches on the inside edge</td><td>The inner edge is shorter than the outer edge</td><td>Ease the strip in as you seam: pin it at quarters first, then sew between the pins.</td></tr>
<tr><td>Seam shows from the front</td><td>Seam sits on the side</td><td>Turn the cover so the seam is centred on the back before you join the short ends.</td></tr>
<tr><td>Leaves curl</td><td>Tight tension on a small leaf</td><td>Pin them flat, spray with water and let them dry (blocking), or work them with a larger hook.</td></tr>
<tr><td>Wreath hangs crooked</td><td>Trims make one side heavy</td><td>Move the hanging loop toward the heavy side, or balance the cluster with a second smaller one.</td></tr>
<tr><td>Wreath sags outdoors</td><td>Damp yarn stretches</td><td>Bring it in when it rains; acrylic dries quickly. Keep it on a sheltered door.</td></tr></tbody></table></div>
<h2 id="hang">How to hang and store a crochet wreath</h2>
<ul><li><strong>Loop:</strong> chain about 30 at the top, slip stitch into the cover and sew the end in firmly, or tie a ribbon round the ring.</li>
<li><strong>On a door:</strong> an over-the-door wreath hanger means no holes; a removable adhesive hook works on a smooth door for a light wreath (check the weight on the pack).</li>
<li><strong>Storing:</strong> crochet wreaths don't shed, so they keep for years. Wrap it in tissue and store it flat in a box, away from damp, with nothing heavy on top so the berries and bow keep their shape.</li></ul>
<h2>Ideas and variations</h2>
<ul><li><strong>Candy-cane wreath:</strong> change between red and white every inch of rows on the strip for bands that wrap round the ring.</li>
<li><strong>Poinsettia wreath:</strong> swap the holly cluster for three <a href="{href("crochet-poinsettia-pattern.html")}">crochet poinsettias</a> (choose Gift topper or wreath trim in that writer).</li>
<li><strong>Snowy wreath:</strong> cover in white or cream and add <a href="{href("crochet-snowflake-pattern.html")}">crochet snowflakes</a> instead of holly.</li>
<li><strong>Bauble wreath:</strong> sew small <a href="{href("crochet-christmas-ornament-pattern.html")}">crochet baubles</a> round a green ring, or add a tiny <a href="{href("crochet-gnome-pattern.html")}">gnome</a> at the bottom.</li>
<li><strong>Heart wreath for Valentine's:</strong> keep the ring and swap the trims for <a href="{href("how-to-crochet-a-heart.html")}">crochet hearts</a>.</li>
<li><strong>Mini wreath ornaments:</strong> choose a metal ring of 3 to 4 in in the writer; they're quick stocking fillers and craft fair sellers.</li></ul>
<h2>Selling crochet wreaths</h2>
<p>Wreaths are a showpiece at Christmas fairs, but they take hours, so price your time honestly with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>, and see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a> for quicker items to fill the table. Posting them? Check the <a href="{href("etsy-shipping-calculator.html")}#christmas">Christmas 2026 shipping deadlines</a>: a 12 in wreath needs a box, so dimensional weight can apply. Planning gifts instead? Add it to the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a> to check it fits before Christmas.</p>
<p class="note">Pattern, writer and drawings are our own. Covering a foam ring with a crochet strip and working single crochet over a ring are standard methods; checked against free wreath patterns from Yarnspirations (Lily Sugar'n Cream), Hanjan Crochet, Gathered and Love Life Yarn (29 Nov 2026). Pool noodle and embroidery hoop bases checked against House Digest and This Old House wreath guides (10 Dec 2026). Gauge from the Craft Yarn Council crochet ranges. Stitch counts follow from your measurements; strip length, yarn and time are estimates, so wrap the strip round your ring and check as you go.</p>
</div></div></section>'''
wr_faq = [
    ("How do you crochet a Christmas wreath for beginners?", "Crochet a strip of single crochet wide enough to wrap round a foam wreath ring and long enough to go round it, sew the long edges together at the back, then sew on crochet holly leaves, berries and a bow. It uses only chains and basic stitches."),
    ("How much yarn do I need to crochet a wreath?", "For a 12 in foam ring 2 in thick, about 160 to 220 yards of worsted yarn for the cover, plus about 30 to 45 yards for leaves, berries and a bow, by our estimates. The writer works it out for your ring and yarn."),
    ("What size foam ring for a crochet wreath?", "A 10 to 14 in foam ring with a tube about 1.5 to 2 in thick suits most doors and walls. Use 3 to 4 in metal rings for mini wreath ornaments."),
    ("Can you crochet a wreath without a foam ring?", "Yes. Work single crochet over a metal, wooden or macrame ring until it's covered, then sew leaves all round for fullness. It's flatter and quicker than covering a foam ring."),
    ("How long does it take to crochet a wreath?", "About 4 to 6 hours for a 12 in covered wreath in worsted yarn with holly and a bow, and well under an hour for a 3 in mini wreath, by our estimates. Chunky yarn is quicker."),
    ("How do you crochet holly leaves?", "Chain 9 and work sl st, sc, hdc, dc, a ch-2 point, dc, hdc, sc along the chain, 3 sc in the last chain, then the same back along the other side. Make them in dark green and sew two or three together with red berries."),
    ("Can I use a pool noodle for a crochet wreath?", "Yes. Bend a pool noodle into a ring, join the ends firmly with strong tape and cover it with a crochet strip exactly as you would a foam ring. Measure its thickness (often about 2.5 in) and enter it in the writer so the strip is wide enough."),
    ("Why does the foam show through my crochet wreath?", "The stitches are too loose or the strip is stretched too tight round the tube. Use a smaller hook, add a chain or two to the width, or choose a green foam ring so small gaps don't show."),
    ("How do I hang a crochet wreath without nails?", "Use an over-the-door wreath hanger, or a removable adhesive hook on a smooth door if the wreath is light. Chain a loop of about 30 at the top of the wreath, or tie a ribbon round the ring."),
    ("Can a crochet wreath go on an outside door?", "On a covered porch, yes, especially in acrylic yarn. Rain and frost will soak and stretch it, so bring it in during bad weather."),
]
SHOP_FOR["crochet-wreath-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-planner-budget", "christmas-gift-tags", "2027-crochet-knitting-planner"]
page("crochet-wreath-pattern.html", "Free Crochet Christmas Wreath Pattern (Any Size)",
     "Free crochet Christmas wreath pattern for any ring size: strip, holly leaf diagram, berries and bow, plus base options (foam, pool noodle, hoop) and fixes.",
     wr, wr_faq, "Crochet wreath pattern", app_name="Crochet wreath pattern writer")
