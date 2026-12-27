# ---------------- 28 Nov 2026 run 17: CROCHET CHRISTMAS ORNAMENT (BAUBLE) + CROCHET SNOWFLAKE + HOW TO CROCHET A BLANKET ----------------
# Executed from build.py after plan16.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13).
# Demand evidence in DEMAND.md (RADAR 28 Nov run 17). Patterns, drawings and wording our own. JS in assets/app.js (cxo-*, csf-*, cbk-*).
import math as _m17


# ======== FREE CROCHET CHRISTMAS ORNAMENT (BAUBLE) ========
# Demand: Q4 'crochet christmas ornaments free pattern easy' + 'easy crochet christmas bauble ornament pattern free beginner'
# (SERP 28 Nov: Ravelry x12 bauble listings, Ribblr, Juniper & Oakes granny bauble, Make and Do Crew, EasyCrochet 37 ornaments).
# Method: standard amigurumi sphere (6 sts per increase round, as many even rounds as increase rounds, then decrease back).

def _bauble(cx, cy, r, body="#b8326a", band="#fbfcfa", cap=None):
    cap = cap or _GOLD
    s = (f'<line x1="{cx}" y1="{cy - r - 30}" x2="{cx}" y2="{cy - r - 6}" stroke="{_INK}" stroke-width="1.5"/>'
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{body}" stroke="{_INK}" stroke-width="2"/>'
         f'<path d="M{cx - r * 0.98} {cy - r * 0.18} Q{cx} {cy - r * 0.05} {cx + r * 0.98} {cy - r * 0.18} L{cx + r * 0.98} {cy + r * 0.18} Q{cx} {cy + r * 0.31} {cx - r * 0.98} {cy + r * 0.18} Z" fill="{band}" stroke="{_INK}" stroke-width="1.2"/>'
         + "".join(f'<path d="M{cx - r + i * r / 4} {cy - r * 0.02} l4 6 l4 -6" fill="none" stroke="{body}" stroke-width="1.6"/>' for i in range(1, 7))
         + f'<rect x="{cx - r * 0.32}" y="{cy - r - 8}" width="{r * 0.64}" height="12" rx="3" fill="{cap}" stroke="{_INK}" stroke-width="1.6"/>'
         f'<path d="M{cx - 6} {cy - r - 8} q6 -16 12 0" fill="none" stroke="{_INK}" stroke-width="1.6"/>'
         f'<ellipse cx="{cx - r * 0.42}" cy="{cy - r * 0.45}" rx="{r * 0.14}" ry="{r * 0.22}" fill="#fff" opacity=".35"/>')
    return s


def _cxo_svg(step, label):
    if step == 1:
        s = (f'<circle cx="140" cy="92" r="16" fill="none" stroke="{_BERRY}" stroke-width="4"/>' + "".join(
            f'<circle cx="{140 + 26 * _m17.cos(a * _m17.pi / 3)}" cy="{92 + 26 * _m17.sin(a * _m17.pi / 3)}" r="6" fill="{_BERRY}" stroke="{_INK}" stroke-width="1.2"/>' for a in range(6))
             + f'<text x="140" y="180" {_T12} text-anchor="middle">6 sc in a magic ring</text>')
    elif step == 2:
        s = "".join(f'<circle cx="140" cy="92" r="{r}" fill="none" stroke="{c}" stroke-width="8"/>' for r, c in ((12, _BERRY), (24, "#d4577f"), (36, _BERRY), (48, "#d4577f"), (60, _BERRY))) + f'<text x="140" y="184" {_T12} text-anchor="middle">add 6 stitches every round</text>'
    elif step == 3:
        s = (f'<path d="M80 130 L80 70 Q80 40 140 40 Q200 40 200 70 L200 130 Z" fill="{_BERRY}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<line x1="80" y1="{y}" x2="200" y2="{y}" stroke="#fbfcfa" stroke-width="1.5" opacity=".5"/>' for y in range(72, 130, 11))
             + f'<rect x="80" y="92" width="120" height="16" fill="#fbfcfa" stroke="{_INK}" stroke-width="1.2"/><text x="140" y="178" {_T12} text-anchor="middle">plain rounds (change colour for a band)</text>')
    elif step == 4:
        s = (f'<path d="M86 70 Q86 150 140 150 Q194 150 194 70 Z" fill="{_BERRY}" stroke="{_INK}" stroke-width="2"/><ellipse cx="140" cy="70" rx="54" ry="12" fill="#f7efe2" stroke="{_INK}" stroke-width="1.6"/>'
             + "".join(f'<circle cx="{120 + i * 12}" cy="{66 + (i % 2) * 6}" r="7" fill="#fff" stroke="#c9c2b4" stroke-width="1"/>' for i in range(4))
             + f'<text x="140" y="184" {_T12} text-anchor="middle">decrease, stuffing as you go</text>')
    elif step == 5:
        s = (f'<rect x="108" y="56" width="64" height="34" rx="6" fill="{_GOLD}" stroke="{_INK}" stroke-width="2"/>' + "".join(
            f'<line x1="{x}" y1="60" x2="{x}" y2="86" stroke="{_INK}" stroke-width="1" opacity=".35"/>' for x in range(116, 170, 8))
             + f'<path d="M126 56 q14 -34 28 0" fill="none" stroke="{_GOLD}" stroke-width="5"/><path d="M126 56 q14 -34 28 0" fill="none" stroke="{_INK}" stroke-width="1" opacity=".5"/>'
             + f'<text x="140" y="130" {_T12} text-anchor="middle">a small gold cap</text><text x="140" y="148" {_T12} text-anchor="middle">and a chain loop</text>')
    else:
        s = _bauble(140, 110, 52) + f'<text x="140" y="190" {_T12} text-anchor="middle">sew on the cap: ready for the tree</text>'
    return _svg12(s, label)


def _cxc_svg():
    # our own drawing: cross-section of a crochet cover round a plastic bauble (recovery run 11, 10 Dec 2026)
    T = 'font-family="Inter,sans-serif" font-size="13" fill="#1f2a44"'
    bg = '<rect width="420" height="230" rx="10" fill="#f6f1e6"/>'
    ball = '<circle cx="150" cy="125" r="70" fill="#c9ced6" stroke="#1f2a44" stroke-width="1.5"/><rect x="138" y="44" width="24" height="14" rx="3" fill="#e39a14" stroke="#1f2a44"/><path d="M150 44 C140 26 160 26 150 44" fill="none" stroke="#1f2a44" stroke-width="1.5"/>'
    segs = []
    for j in range(15):
        t = _m17.radians(6 + j * 11)
        col = "#b8326a" if j < 5 else ("#2f8f8a" if j < 10 else "#e39a14")
        for sg in (-1, 1):
            x, y = 150 + sg * 76 * _m17.sin(t), 125 + 76 * _m17.cos(t)
            segs.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{col}" stroke="#1f2a44" stroke-width="0.8"/>')
    lab = (f'<rect x="262" y="48" width="12" height="12" fill="#e39a14" stroke="#1f2a44"/><text x="280" y="59" {T}>decreases, last</text>'
           f'<text x="280" y="75" {T}>(stop at the cap)</text>'
           f'<rect x="262" y="104" width="12" height="12" fill="#2f8f8a" stroke="#1f2a44"/><text x="280" y="115" {T}>plain rounds</text>'
           f'<text x="280" y="131" {T}>(bauble goes in)</text>'
           f'<rect x="262" y="160" width="12" height="12" fill="#b8326a" stroke="#1f2a44"/><text x="280" y="171" {T}>increase rounds</text>'
           f'<text x="280" y="187" {T}>(from the ring)</text>'
           f'<text x="150" y="222" {T} text-anchor="middle">magic ring at the bottom</text>')
    return _svg12(bg + ball + "".join(segs) + lab, "Cross-section of a crochet cover on a plastic bauble: increase rounds from the magic ring at the bottom, plain rounds past the widest point, then decrease rounds closing up to the metal cap", "0 0 420 230")


CXO_STEPS = [(1, "1. Start with a ring", "Make a magic ring and work 6 single crochet into it. Pull the tail to close the hole. Work in a spiral and move a stitch marker up each round."),
             (2, "2. Increase", "Add 6 stitches every round until you reach the widest point (24, 30 or 36 stitches, depending on the size you pick)."),
             (3, "3. Work even", "Crochet one stitch in every stitch for as many rounds as you increased. Switch colour for a few rounds to make a stripe or band."),
             (4, "4. Decrease and stuff", "Decrease 6 stitches every round. Stuff firmly when the opening is about the size of a coin so the ball stays round."),
             (5, "5. Make the cap", "In gold or silver, make a tiny cup (12 stitches) and a chain loop for hanging."),
             (6, "6. Finish", "Close the ball, sew the cap on top, thread the loop through and tie. Add sparkle with a few cross stitches of white yarn.")]
cxo_cards = "".join(f'<figure class="gq-fig"><div>{_cxo_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in CXO_STEPS)

cxo = top("Free crochet Christmas ornament pattern (easy bauble)", "A round crochet bauble is the easiest Christmas ornament you can make: it's one stuffed ball in single crochet with a little gold cap and a hanging loop. Pick a size and a stripe style below and the pattern rewrites itself, round by round, with tick boxes so you never lose your place.", "Crochet Christmas ornament pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> the easiest crochet Christmas ornament is a stuffed bauble: <strong>6 sc in a magic ring</strong>, <strong>add 6 stitches a round to 30</strong>, work <strong>5 plain rounds</strong>, then <strong>take away 6 a round</strong> while you stuff it, and sew on a little gold cap and loop. In worsted yarn with a 3.5 mm hook it's about 2 in (5 cm) across, uses about 15 yards and takes 45 to 60 minutes (our estimates).</div><p class="note" style="margin-top:8px">Updated 10 December 2026. Also on this page: <a href="#which">which ornament to make</a>, <a href="#cover">covering a plastic bauble</a>, <a href="#star">star</a>, <a href="#candy-cane">candy cane</a>, <a href="#angel">angel</a>, <a href="#granny-tree">granny tree</a> and <a href="#fix">fixes</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Bauble pattern writer</h3>
<div class="row2"><div class="field"><label for="cxo-k">Size</label><select id="cxo-k"><option value="4">Small (24 stitches round the middle)</option><option value="5" selected>Medium (30 stitches)</option><option value="6">Large (36 stitches)</option><option value="7">Extra large (42 stitches)</option></select></div>
<div class="field"><label for="cxo-y">Yarn</label><select id="cxo-y"><option value="dk">DK / light (3), 3 mm hook</option><option value="w" selected>Worsted / aran (4), 3.5 mm hook</option><option value="ch">Chunky (5), 5 mm hook</option></select></div></div>
<div class="row2"><div class="field"><label for="cxo-s">Colours</label><select id="cxo-s"><option value="plain">One colour</option><option value="band" selected>Wide band round the middle</option><option value="stripes">Two thin stripes</option><option value="half">Two-tone (top and bottom)</option></select></div>
<div class="field"><label for="cxo-n">How many baubles</label><input type="number" id="cxo-n" value="6" min="1" max="60" inputmode="numeric"></div></div>
<div class="field"><span class="label" id="cxo-t-l">Terms</span><div class="seg" role="group" aria-labelledby="cxo-t-l" id="cxo-t"><button type="button" data-v="us" aria-pressed="true">US</button><button type="button" data-v="uk" aria-pressed="false">UK</button></div></div>
</div><div class="result" aria-live="polite" id="cxo-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_svg12(_bauble(80, 110, 44) + _bauble(200, 116, 38, body=_TEAL, band=_GOLD, cap="#c9ced6"), "Two finished crochet baubles: berry with a white band, teal with a gold band")}<figcaption><strong>The finished baubles.</strong> Our own drawing: one with a wide band, one with a gold stripe and a silver cap.</figcaption></div></figure></div>
<h2 id="which">Which crochet ornament should I make?</h2>
<p>All of these use scraps of worsted yarn. Times are for someone who knows single and double crochet, by our estimates.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Ornament</th><th>Time</th><th>Yarn</th><th>Skill</th></tr></thead><tbody>
<tr><td><a href="#star">Flat star</a></td><td>10 to 15 min</td><td>3 to 5 yd</td><td>Easiest: one ring and 5 points</td></tr>
<tr><td><a href="#granny-tree">Granny square tree</a></td><td>20 to 30 min</td><td>about 8 yd + brown scrap</td><td>Easy if you can make a granny square</td></tr>
<tr><td><a href="#candy-cane">Candy cane</a></td><td>30 to 40 min</td><td>3 to 4 yd each of red and white</td><td>Easy, but a narrow tube</td></tr>
<tr><td>Stuffed bauble (writer above)</td><td>45 to 60 min</td><td>10 to 25 yd</td><td>Easy: rounds, increases, decreases</td></tr>
<tr><td><a href="#cover">Cover for a plastic bauble</a></td><td>45 to 75 min</td><td>15 to 30 yd</td><td>Easy, no stuffing</td></tr>
<tr><td><a href="#angel">Angel</a></td><td>45 to 60 min</td><td>8 to 10 yd + gold</td><td>Easy to intermediate: three parts</td></tr>
<tr><td><a href="{href("crochet-snowflake-pattern.html")}">Snowflake</a></td><td>20 to 40 min</td><td>a few yards of cotton</td><td>Needs stiffening</td></tr>
<tr><td><a href="{href("crochet-poinsettia-pattern.html")}">Poinsettia</a></td><td>45 min to 2 h</td><td>15 to 50 yd</td><td>Easy petals, some sewing</td></tr></tbody></table></div>
<p>For a quick batch to give away or sell, stars and granny trees are the fastest; baubles and angels look the most finished in a gift box.</p>
<h2>How to crochet a Christmas bauble, step by step</h2>
<div class="gq-figs">{cxo_cards}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> a smooth acrylic or cotton in Christmas colours, plus a scrap of gold or silver (a metallic yarn or embroidery thread held together with yarn looks lovely). One ball makes lots: a medium bauble takes about 15 yards.</li>
<li><strong>Hook:</strong> about two sizes smaller than the yarn label suggests, so the stitches are tight and the stuffing doesn't show (3.5 mm for worsted).</li>
<li><strong>Also:</strong> a stitch marker, a little polyester toy stuffing, a tapestry needle and scissors. Ribbon or baker's twine works instead of a chain loop.</li></ul>
<h2>Abbreviations</h2>
<p><strong>sc</strong> single crochet (UK double crochet, dc), <strong>inc</strong> 2 sc in the same stitch, <strong>dec</strong> sc 2 together (the invisible decrease through the front loops looks neatest), <strong>BLO</strong> back loop only, <strong>sl st</strong> slip stitch. The number in brackets is the stitch count at the end of the round. Switch the writer to UK terms and every stitch name changes for you. Colours are called <strong>A</strong> (main) and <strong>B</strong> (contrast); change colour on the last pull-through of the round before, as in our guide to <a href="{href("how-to-change-colors-in-crochet.html")}">changing colours in crochet</a>.</p>
<h2>The cap and hanging loop</h2>
<ol><li>With gold yarn, make a magic ring and work 6 sc into it (6).</li>
<li>Inc in each stitch around (12).</li>
<li>Sc in the back loop only of each stitch around (12). This makes the sides turn up like a cup.</li>
<li>Sc in each stitch around (12). Sl st to the next stitch and fasten off with a long tail.</li>
<li>For the loop, chain 20 in gold (or cut 8 in of ribbon), thread both ends down through the middle of the cap and knot them inside.</li>
<li>Sit the cap on the top of the bauble, over the closing point, and sew round its edge with the long tail.</li></ol>
<h2>Ideas to decorate your bauble</h2>
<ul><li><strong>Snowy band:</strong> in a white band, stitch little Vs or crosses with red yarn to look like a Nordic jumper.</li>
<li><strong>Christmas pudding:</strong> brown ball, a wavy white top (crochet a small circle, then sc-hdc-dc scallops round the edge) and a felt holly leaf.</li>
<li><strong>Snowman bauble:</strong> white ball, two embroidered eyes, an orange French knot or tiny cone for the nose, and a scrap-yarn scarf (chain 30, one row of sc). For a proper two- or three-ball snowman with a hat, see our <a href="{href("crochet-snowman-pattern.html")}">crochet snowman pattern</a>.</li>
<li><strong>Granny-stripe look:</strong> change colour every 2 rounds for a candy stripe.</li>
<li><strong>Name bauble:</strong> make the large size and embroider a short name or year across the band in backstitch (see our <a href="{href("embroidery-stitches.html")}">embroidery stitches</a>).</li></ul>
<h2 id="star">How to crochet a star ornament</h2>
<p>A flat star is the quickest ornament of all: about 10 to 15 minutes and 3 to 5 yards of worsted. This is our own simple version (US terms):</p>
<ol><li>Make a magic ring, ch 1 and work 10 sc into it. Pull it closed and sl st to the first sc (10).</li>
<li>For each point: ch 5, then working back down the chain from the 2nd ch from the hook: sl st, sc, hdc, dc. Skip the next sc on the ring and sl st in the following one. That's one point (it uses 2 stitches of the ring).</li>
<li>Repeat 4 more times for 5 points, ending with a sl st in the first stitch. Fasten off and weave in the ends.</li>
<li>For a bigger star, work a second round of 2 sc in each stitch (20) before the points, then make each point ch 7 (sl st, sc, hdc, dc, dc, tr) and skip 3 stitches instead of 1.</li>
<li>For a puffy star, make two, sew them together round the edge and add a little stuffing before you close the last point.</li></ol>
<p>Gold, yellow or white yarn (or a metallic thread held with it) looks best. Stiffen it with starch or fabric stiffener so the points stay sharp, then add a chain loop on one point. For a matching Christmas flower, see our <a href="{href("crochet-poinsettia-pattern.html")}">crochet poinsettia pattern</a>, which sizes the petals for you.</p>
<h2 id="candy-cane">How to crochet a candy cane</h2>
<p>A little striped candy cane takes about 30 to 40 minutes and 3 to 4 yards each of red and white worsted. It's a narrow tube worked in a spiral with a pipe cleaner inside, so it bends into a hook and holds its shape. Our own version (US terms, 3.5 mm hook):</p>
<ol><li>With white, make a magic ring and work 6 sc into it. Pull it closed tight. Don't join: work in continuous rounds and keep a marker in the first stitch.</li>
<li>Join the red. Now repeat <strong>4 sc in white, 3 sc in red</strong> all the way up, carrying the colour you're not using inside the tube. Because the repeat is 7 stitches and each round has only 6, every stripe moves one stitch along each round, and the stripes spiral round the cane by themselves.</li>
<li>Keep going until the tube is about 5 in (13 cm) long, roughly 20 rounds. Don't count rounds, just measure.</li>
<li>Fold a pipe cleaner (chenille stem) in half, push it inside and add a tiny bit of stuffing round it if you like. Finish with sc2tog round until the end closes, and fasten off.</li>
<li>Bend the top into a hook. Add a chain loop or just hang it over a branch. For a fatter cane, start with 8 sc and repeat 5 white, 4 red (9 stitches over 8).</li></ol>
<p>Make a few in red and green, or all white with a gold thread held along, and string them on a garland with <a href="{href("crochet-poinsettia-pattern.html")}">poinsettias</a> and <a href="{href("crochet-snowflake-pattern.html")}">snowflakes</a>. Need help with the colour change? See <a href="{href("how-to-change-colors-in-crochet.html")}">how to change colours in crochet</a>.</p>
<h2 id="angel">How to crochet an angel ornament</h2>
<p>A little angel is a classic heirloom ornament and only needs about 8 to 10 yards of white or cream worsted, a scrap of yellow or brown for the hair and a bit of gold for the halo. It takes about 45 minutes to an hour. Our own simple version (US terms, 3.5 mm hook) has three parts:</p>
<ol><li><strong>Head:</strong> make a small ball: 6 sc in a magic ring, inc in each st (12), (sc 1, inc) x 6 (18), then 3 rounds of 18 sc, (sc 1, dec) x 6 (12), stuff it, dec x 6 (6). Leave a tail.</li>
<li><strong>Dress (a cone):</strong> start at the neck with 6 sc in a magic ring. Round 2: (sc 1, inc) x 3 (9). Then work in hdc and increase 3 stitches every second round (hdc 2, inc) x 3 (12), plain round, (hdc 3, inc) x 3 (15), plain round, and so on to 24 stitches. Finish with a round of (sc, ch 3, skip 1) for a lacy hem. The dress is about 2.5 in (6 cm) tall. Stuff it lightly or slip a cardboard cone inside so it stands.</li>
<li><strong>Wings:</strong> make a magic ring and work (3 dc, ch 2, 3 dc, ch 2, 3 dc) into it, pull it closed: that's a fan. Make two fans, or one bow-shaped piece, and sew them to the back of the dress.</li>
<li><strong>Finishing:</strong> sew the head on top of the dress. For the halo, chain 14 in gold, join into a ring and sew it on the head, or use a little ring of gold pipe cleaner. Add a few loops of yarn for hair and a chain loop to hang her.</li></ol>
<p>Cotton thread and a 1.75 mm hook make a delicate lacy angel about half the size; stiffen the dress and wings with starch as you would a <a href="{href("crochet-snowflake-pattern.html")}">crochet snowflake</a>. A set of angels in white, cream and gold makes a lovely gift: work out a fair price with the <a href="{href("how-to-price-amigurumi.html")}">amigurumi price calculator</a> if you sell them.</p>
<h2 id="granny-tree">How to crochet a granny square Christmas tree ornament</h2>
<p>If you can make a <a href="{href("how-to-crochet-a-granny-square.html")}">granny square</a>, you can make this tree: it's the same corner and side clusters, but with <strong>3 corners instead of 4</strong>, so it grows as a triangle. Three rounds make a tree about 3.5 in (9 cm) tall in worsted yarn, in roughly 20 to 30 minutes, with about 8 yards of green and a scrap of brown. Our own version (US terms, 4 to 5 mm hook):</p>
<ol><li><strong>Round 1:</strong> in green, make a magic ring. Ch 3 (counts as a dc), 2 dc in the ring, ch 3. Then [3 dc, ch 3] twice. Pull the ring closed and sl st to the top of the first ch 3. You have three 3-dc clusters and three ch-3 corners.</li>
<li><strong>Round 2:</strong> sl st across to the first corner space. Ch 3, (2 dc, ch 3, 3 dc) in that corner, ch 1. In each of the next 2 corners work (3 dc, ch 3, 3 dc), ch 1. Sl st to the top of the first ch 3.</li>
<li><strong>Round 3:</strong> sl st to the first corner. Work (3 dc, ch 3, 3 dc) in every corner as before, and 3 dc in each ch-1 space along the sides, with ch 1 between every group. Sl st to join and fasten off. For a bigger tree, keep going: each new round adds one more 3-dc group to every side.</li>
<li><strong>Trunk:</strong> turn the triangle so one corner points up. Join brown in the middle of the bottom edge and work 3 or 4 sc across, then 3 rows of sc on those stitches (ch 1 and turn each row). Fasten off.</li>
<li><strong>Finish:</strong> sew a small button, a yellow French knot or a mini <a href="#star">crochet star</a> on the top point, add a few beads or French knots as baubles, and chain 15 in gold for a hanging loop at the top. Weave in the ends.</li></ol>
<p>Make the last round in white or a sparkly yarn for a snowy edge, or change colour every round for a scrappy tree. A row of granny trees sewn to a ribbon makes a quick garland; for a solid amigurumi tree that stands up, see our <a href="{href("crochet-christmas-tree-pattern.html")}">crochet Christmas tree pattern</a>.</p>
<h2 id="cover">How to crochet a cover for a plastic bauble</h2>
<p>A crochet cover over a cheap plastic bauble needs no stuffing, keeps a perfect round shape and hangs from the bauble's own metal cap. Measure your bauble across (most are 60, 70 or 80 mm) and this sizer works out the stitches. It's the same ball shape as above, but the bauble goes in after the plain rounds and you decrease round it, stopping at the cap.</p>
</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Bauble cover sizer</h3>
<div class="row2"><div class="field"><label for="cxc-d">Bauble size across</label><input type="number" id="cxc-d" value="80" min="1" max="200" step="1" inputmode="decimal"></div>
<div class="field"><label for="cxc-u">Units</label><select id="cxc-u"><option value="mm" selected>mm</option><option value="in">inches</option></select></div></div>
<div class="row2"><div class="field"><label for="cxc-y">Yarn</label><select id="cxc-y"><option value="dk">DK / light (3), 3 mm hook</option><option value="w" selected>Worsted / aran (4), 3.5 mm hook</option><option value="ch">Chunky (5), 5 mm hook</option></select></div>
<div class="field"><label for="cxc-t">Terms</label><select id="cxc-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
</div><div class="result" aria-live="polite" id="cxc-out"></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_cxc_svg()}<figcaption><strong>How the cover fits.</strong> Our own drawing: increase rounds make a cup, plain rounds reach past the widest point, the bauble goes in, and the decreases close round it up to the cap.</figcaption></div></figure></div>
<ol><li>Measure across the widest part of the bauble, or round it with a tape and divide by 3.14.</li>
<li>Work the increase and plain rounds the sizer gives. Hold the cup against the bauble: it should be a touch smaller, so the cover hugs it.</li>
<li>Pop the bauble in, cap up, and decrease round it. Stop when the opening fits snugly under the metal cap, then pull the tail tight.</li>
<li>Glass baubles work too, but plastic is safer to stretch a tight cover over and won't break if a child pulls it off the tree.</li></ol>
<p>Want a lacy or striped cover? Keep the same stitch counts and change colour every few rounds, or work the plain rounds in (sc, ch 1, skip 1) for a mesh that lets a shiny bauble show through.</p>
<h2 id="fix">Crochet ornament problems and fixes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Problem</th><th>Why</th><th>Fix</th></tr></thead><tbody>
<tr><td>Stuffing shows through</td><td>Hook too big or tension loose</td><td>Go down a hook size (about two below the label is normal for toys), use stuffing in a matching colour, or slip a little ball of stuffing inside a scrap of tights first.</td></tr>
<tr><td>Bauble is egg-shaped</td><td>Too many or too few plain rounds</td><td>Work the same number of plain rounds as increase rounds, as the writer does. Roll the finished ball between your hands.</td></tr>
<tr><td>Stripes have a step where the round starts</td><td>Rounds are a spiral, so the end of one round sits above the start</td><td>For neat stripes, cut the yarn at the end of each striped round and join it invisibly, moving the join along a little each time. Keep the step at the back, where the cap loop isn't.</td></tr>
<tr><td>Hole or pucker at the top</td><td>The last 6 stitches weren't pulled closed</td><td>Thread the tail through the front loops of the last 6 stitches, pull hard and sew a stitch across. The cap hides the rest.</td></tr>
<tr><td>Cap tilts or slides</td><td>Sewn at one point only</td><td>Sew all the way round the cap edge, centred over the closing point.</td></tr>
<tr><td>Star points curl</td><td>Tight chains, small yarn</td><td>Pin the star flat, spray with starch or fabric stiffener and leave it to dry overnight.</td></tr>
<tr><td>Candy cane stripes don't spiral</td><td>Repeat matches the stitches in the round</td><td>Use a repeat one stitch longer than the round (7 stitches over 6), as in the pattern.</td></tr>
<tr><td>Cover is loose on a plastic bauble</td><td>Your tension is looser than ours</td><td>Redo it with 6 fewer stitches round the middle (one less increase round), or a hook size smaller.</td></tr></tbody></table></div>
<h2>How do you keep a crochet ball round?</h2>
<p>Stuff it firmly, a little at a time, and push the stuffing outwards with the end of your hook before the hole gets small. Work the same number of plain rounds as increase rounds (the writer does this), and use the invisible decrease, which doesn't leave gaps. If it looks a bit square, roll it between your hands for a minute.</p>
<h2>Selling crochet ornaments</h2>
<p>Crochet baubles are a good craft fair seller because they're quick, light and use up scraps. You're welcome to sell baubles made from this pattern (please don't share the pattern itself as your own). Sets of 3 or 6 in matching colours sell better than singles. Work out a fair price from your hours and materials with the <a href="{href("how-to-price-amigurumi.html")}">amigurumi price calculator</a>, and see more quick ideas in <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>.</p>
<p>More to make: a <a href="{href("crochet-snowflake-pattern.html")}">free crochet snowflake pattern</a> for the tree, a <a href="{href("knit-christmas-ornament-pattern.html")}">knitted Christmas ornament</a> (ball or tree) if you knit too, a <a href="{href("crochet-sheep-pattern.html")}">little crochet sheep</a>, a <a href="{href("christmas-stocking-calculator.html")}">Christmas stocking</a>, <a href="{href("how-to-make-a-pom-pom.html")}">pom poms</a> for garlands, and a <a href="{href("crochet-wreath-pattern.html")}">crochet wreath</a> to hang a few baubles on. Check what you can finish before Christmas with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>.</p>
<p>Want a matching centrepiece? Our <a href="{href("crochet-christmas-tree-pattern.html")}">free crochet Christmas tree pattern</a> writes every round for any height, from a tree ornament to a tabletop tree.</p>
<p class="note">Pattern, drawings and wording are our own (28 Nov 2026), using the standard amigurumi ball maths (6 stitches added or taken away per round). Sizes, yarn amounts and times are estimates: tension and yarn change them.</p>
</div></div></section>'''
cxo_faq = [
    ("How do you crochet an easy Christmas ornament?", "Crochet a small stuffed ball: 6 sc in a magic ring, add 6 stitches a round to 30, work 5 plain rounds, then decrease 6 a round back to 6, stuffing as you go. Add a small gold cap and a chain loop to hang it."),
    ("How much yarn does a crochet bauble take?", "About 10 yards for a small bauble and 15 to 25 yards for a medium or large one in worsted yarn (our estimates). A 100 g ball of worsted makes 8 to 12 baubles."),
    ("How long does it take to crochet a Christmas ornament?", "About 30 to 60 minutes for a small or medium bauble once you're used to working in the round."),
    ("What yarn is best for crochet Christmas ornaments?", "A smooth acrylic or cotton in worsted or DK weight. Cotton holds its shape best; add a metallic thread for a bit of sparkle."),
    ("How big is a crochet bauble?", "With worsted yarn and a 3.5 mm hook, roughly 1.7 in for 24 stitches, 2.1 in for 30 and 2.5 in for 36 (our estimates). Chunky yarn makes them about half as big again."),
    ("How do you crochet a star ornament?", "Work 10 sc in a magic ring, then make 5 points: ch 5, work sl st, sc, hdc, dc back down the chain, skip 1 stitch on the ring and sl st in the next. Stiffen it and add a loop. It takes about 10 to 15 minutes."),
    ("How do you crochet a candy cane?", "Work 6 sc in a magic ring in white, then crochet in a continuous spiral repeating 4 sc in white and 3 sc in red. The 7-stitch repeat on a 6-stitch round makes the stripes spiral. At about 5 in, slip in a folded pipe cleaner, close the end with sc2tog and bend the top into a hook."),
    ("How do you crochet an angel ornament?", "Crochet a small stuffed ball for the head, a cone-shaped dress worked from the neck down in hdc with 3 increases every second round to about 24 stitches, and two fan-shaped wings (3 dc, ch 2 groups in a magic ring). Sew them together and add a gold chain halo. It takes about 45 minutes to an hour and 8 to 10 yards of worsted."),
    ("How do you crochet a granny square Christmas tree?", "Work a granny triangle: in a magic ring make three 3-dc clusters with ch-3 corners. Each round, work (3 dc, ch 3, 3 dc) in every corner and 3 dc in each side space, with ch 1 between groups. After 3 rounds, turn it point up, add a few rows of brown sc for the trunk, a star on top and a loop to hang it."),
    ("Can I cover a plastic bauble with crochet?", "Yes. Work increase rounds to a little less than the bauble's circumference, the same number of plain rounds, then put the bauble in cap up and decrease round it until the opening fits snugly under the metal cap. The bauble cover sizer on this page gives the stitches for your bauble and yarn."),
    ("How many stitches do I need to cover an 80 mm bauble?", "In worsted yarn with a 3.5 mm hook, about 42 stitches round the middle: 7 increase rounds and 7 plain rounds, then decrease round the bauble (our estimate). A 60 mm bauble needs about 30 stitches. Hold the cup against the bauble before you put it in to check the fit."),
    ("Why does the stuffing show through my crochet ornament?", "The stitches are too open. Use a hook about two sizes smaller than the yarn label suggests, keep your tension firm, and choose stuffing close to the yarn colour. Stuffing a little at a time also stops it pushing through the gaps."),
    ("Why do my crochet stripes have a step in them?", "Crochet in the round works as a spiral, so the last stitch of a round sits higher than the first and the stripe jumps up there. Cut the yarn at the end of each striped round and join it invisibly, moving the join a little each time, or simply keep the step at the back of the ornament."),
]
SHOP_FOR["crochet-christmas-ornament-pattern.html"] = ["christmas-gift-tags", "crochet-knitting-pricing-calculator", "christmas-gift-planner-budget", "2027-crochet-knitting-planner"]
page("crochet-christmas-ornament-pattern.html", "Free Crochet Christmas Ornament Pattern (Easy Bauble)",
     "Free easy crochet Christmas ornament patterns: a bauble writer with tick boxes, a plastic bauble cover sizer, plus a star, candy cane, angel and granny tree.",
     cxo, cxo_faq, "Crochet Christmas ornament pattern", app_name="Crochet bauble pattern writer")


# ======== FREE CROCHET SNOWFLAKE PATTERN ========
# Demand: Q5 'how to make a crochet snowflake for beginners' (SERP 27-28 Nov: Skillshare x2, Ravelry x6, Craftaholic Witch, Instructables x2,
# B.Hooked, Bella Coco, AllFreeCrochet) + 'how to stiffen crochet snowflakes starch glue' (Hunker, Crochet Spot, Itchin' for some Stitchin',
# The Purple Poncho, The Crochet Crowd, WonderHowTo, Dummies spray starch, eHow, Mumsnet thread). Pattern is our own 4-round design.

def _snowflake(cx, cy, R, col="#fbfcfa", stroke=_INK):
    s = ""
    for i in range(6):
        a = i * _m17.pi / 3 - _m17.pi / 2
        ca, sa = _m17.cos(a), _m17.sin(a)
        tip = (cx + R * ca, cy + R * sa)
        s += f'<line x1="{cx + R * 0.38 * ca:.1f}" y1="{cy + R * 0.38 * sa:.1f}" x2="{tip[0]:.1f}" y2="{tip[1]:.1f}" stroke="{stroke}" stroke-width="5" stroke-linecap="round"/>'
        s += f'<line x1="{cx + R * 0.38 * ca:.1f}" y1="{cy + R * 0.38 * sa:.1f}" x2="{tip[0]:.1f}" y2="{tip[1]:.1f}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
        for side in (-1, 1):
            b = a + side * 0.55
            px, py = cx + R * 0.72 * ca, cy + R * 0.72 * sa
            s += f'<circle cx="{px + R * 0.17 * _m17.cos(b):.1f}" cy="{py + R * 0.17 * _m17.sin(b):.1f}" r="{R * 0.075:.1f}" fill="none" stroke="{stroke}" stroke-width="3.4"/><circle cx="{px + R * 0.17 * _m17.cos(b):.1f}" cy="{py + R * 0.17 * _m17.sin(b):.1f}" r="{R * 0.075:.1f}" fill="none" stroke="{col}" stroke-width="1.6"/>'
        s += f'<ellipse cx="{cx + R * 0.93 * ca:.1f}" cy="{cy + R * 0.93 * sa:.1f}" rx="{R * 0.07:.1f}" ry="{R * 0.12:.1f}" transform="rotate({a * 180 / _m17.pi + 90:.0f} {cx + R * 0.93 * ca:.1f} {cy + R * 0.93 * sa:.1f})" fill="none" stroke="{stroke}" stroke-width="3.4"/>'
        b2 = a + _m17.pi / 6
        s += f'<path d="M{cx + R * 0.36 * _m17.cos(a):.1f} {cy + R * 0.36 * _m17.sin(a):.1f} Q{cx + R * 0.5 * _m17.cos(b2):.1f} {cy + R * 0.5 * _m17.sin(b2):.1f} {cx + R * 0.36 * _m17.cos(a + _m17.pi / 3):.1f} {cy + R * 0.36 * _m17.sin(a + _m17.pi / 3):.1f}" fill="none" stroke="{stroke}" stroke-width="4"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{R * 0.3:.1f}" fill="none" stroke="{stroke}" stroke-width="{R * 0.12 + 2:.1f}"/><circle cx="{cx}" cy="{cy}" r="{R * 0.3:.1f}" fill="none" stroke="{col}" stroke-width="{R * 0.12:.1f}"/>'
    return s


def _csf_svg(step, label):
    if step == 1:
        s = (f'<circle cx="140" cy="90" r="34" fill="none" stroke="{_INK}" stroke-width="14"/><circle cx="140" cy="90" r="34" fill="none" stroke="#fbfcfa" stroke-width="11"/>'
             + "".join(f'<line x1="{140 + 28 * _m17.cos(i * _m17.pi / 6)}" y1="{90 + 28 * _m17.sin(i * _m17.pi / 6)}" x2="{140 + 40 * _m17.cos(i * _m17.pi / 6)}" y2="{90 + 40 * _m17.sin(i * _m17.pi / 6)}" stroke="{_TEAL}" stroke-width="2"/>' for i in range(12))
             + f'<text x="140" y="172" {_T12} text-anchor="middle">Round 1: 12 dc in a magic ring</text>')
    elif step == 2:
        s = (f'<circle cx="140" cy="90" r="30" fill="none" stroke="{_INK}" stroke-width="12"/><circle cx="140" cy="90" r="30" fill="none" stroke="#fbfcfa" stroke-width="9"/>'
             + "".join(f'<path d="M{140 + 36 * _m17.cos(i * _m17.pi / 3)} {90 + 36 * _m17.sin(i * _m17.pi / 3)} Q{140 + 58 * _m17.cos(i * _m17.pi / 3 + 0.52)} {90 + 58 * _m17.sin(i * _m17.pi / 3 + 0.52)} {140 + 36 * _m17.cos((i + 1) * _m17.pi / 3)} {90 + 36 * _m17.sin((i + 1) * _m17.pi / 3)}" fill="none" stroke="{_TEAL}" stroke-width="4"/>' for i in range(6))
             + f'<text x="140" y="172" {_T12} text-anchor="middle">Round 2: 6 chain-3 loops</text>')
    elif step == 3:
        s = (f'<circle cx="140" cy="90" r="26" fill="none" stroke="{_INK}" stroke-width="10"/><circle cx="140" cy="90" r="26" fill="none" stroke="#fbfcfa" stroke-width="7"/>'
             + "".join(f'<path d="M{140 + 34 * _m17.cos(a - 0.3)} {90 + 34 * _m17.sin(a - 0.3)} L{140 + 60 * _m17.cos(a)} {90 + 60 * _m17.sin(a)} L{140 + 34 * _m17.cos(a + 0.3)} {90 + 34 * _m17.sin(a + 0.3)}" fill="none" stroke="{_TEAL}" stroke-width="6" stroke-linejoin="round"/>' for a in [i * _m17.pi / 3 + 0.52 for i in range(6)])
             + f'<text x="140" y="172" {_T12} text-anchor="middle">Round 3: a shell in each loop</text>')
    elif step == 4:
        s = _snowflake(140, 88, 70, col="#fbfcfa") + f'<text x="140" y="188" {_T12} text-anchor="middle">Round 4: picot points</text>'
    elif step == 5:
        s = (f'<rect x="40" y="24" width="200" height="140" rx="6" fill="#e9eef0" stroke="{_INK}" stroke-width="2"/>' + _snowflake(140, 94, 56, col="#fbfcfa")
             + "".join(f'<circle cx="{140 + 60 * _m17.cos(i * _m17.pi / 3 - _m17.pi / 2)}" cy="{94 + 60 * _m17.sin(i * _m17.pi / 3 - _m17.pi / 2)}" r="4" fill="{_BERRY}" stroke="{_INK}" stroke-width="1.2"/>' for i in range(6))
             + f'<text x="140" y="188" {_T12} text-anchor="middle">pin every point on a covered board</text>')
    else:
        s = (f'<line x1="140" y1="10" x2="140" y2="34" stroke="{_INK}" stroke-width="1.5"/>' + _snowflake(140, 96, 60, col="#fbfcfa")
             + f'<text x="140" y="188" {_T12} text-anchor="middle">dry overnight, then hang</text>')
    return _svg12(s, label)


CSF_STEPS = [(1, "1. Round 1", "Magic ring, chain 3 (counts as a dc), 11 dc into the ring. Pull it closed and join to the top of the chain 3 (12 stitches)."),
             (2, "2. Round 2", "Chain 1, sc in the same stitch, chain 3, skip 1, *sc in the next stitch, chain 3, skip 1*; repeat 4 more times and join (6 loops)."),
             (3, "3. Round 3", "Slip stitch into the first loop and work a shell, (2 dc, ch 2, 2 dc), into every loop. Join to the top of the first chain 3."),
             (4, "4. Round 4", "In each shell's chain-2 space make a point: (sc, ch 3, sc, ch 6, sc, ch 3, sc). Between points: ch 3, sc between the shells, ch 3."),
             (5, "5. Stiffen and pin", "Soak the snowflake in stiffener, squeeze it out, then pin it flat on a board covered in cling film, one pin in every point and loop."),
             (6, "6. Dry and hang", "Leave it to dry completely (overnight). Unpin, tie on a thread loop and hang it on the tree or in a window.")]
csf_cards = "".join(f'<figure class="gq-fig"><div>{_csf_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in CSF_STEPS)

CSF_ROUNDS = [("1", "Make a magic ring. Ch 3 (counts as dc), 11 dc in the ring. Pull the ring closed. Sl st to the top of the ch 3.", "12 dc"),
              ("2", "Ch 1, sc in the same st, ch 3, sk 1, *sc in the next st, ch 3, sk 1*; repeat from * 4 more times. Sl st to the first sc.", "6 sc, 6 ch-3 loops"),
              ("3", "Sl st into the first ch-3 loop. Ch 3 (counts as dc), (dc, ch 2, 2 dc) in the same loop. *(2 dc, ch 2, 2 dc) in the next loop*; repeat from * 4 more times. Sl st to the top of the ch 3.", "6 shells"),
              ("4", "Sl st in the next dc and into the ch-2 space. Ch 1, (sc, ch 3, sc, ch 6, sc, ch 3, sc) in the same space, ch 3, sc in the gap between this shell and the next, ch 3. *(sc, ch 3, sc, ch 6, sc, ch 3, sc) in the next ch-2 space, ch 3, sc between shells, ch 3*; repeat from * 4 more times. Sl st to the first sc. Fasten off.", "6 points")]
csf_rounds = "".join(f'<li><label class="chk"><input type="checkbox" data-csf="{i}"> <span><strong>R{rn}:</strong> <span data-us="{e(t)}">{e(t)}</span> <em>(<span data-us="{e(c)}">{e(c)}</span>)</em></span></label></li>' for i, (rn, t, c) in enumerate(CSF_ROUNDS))

def _csf_spike_svg():
    # our own drawing: the 2-round spike snowflake (12 sc ring, 6 spikes worked down a chain-6)
    g = '<rect width="280" height="200" rx="10" fill="#1f2a44"/>'
    cx, cy = 140, 100
    for i in range(6):
        a = i * _m17.pi / 3 - _m17.pi / 2
        ca, sa = _m17.cos(a), _m17.sin(a)
        px, py = -sa, ca
        b1 = (cx + 26 * ca + 9 * px, cy + 26 * sa + 9 * py); b2 = (cx + 26 * ca - 9 * px, cy + 26 * sa - 9 * py); t = (cx + 84 * ca, cy + 84 * sa)
        g += f'<path d="M{b1[0]:.1f} {b1[1]:.1f} L{t[0]:.1f} {t[1]:.1f} L{b2[0]:.1f} {b2[1]:.1f} Z" fill="#fbfcfa" stroke="#9fb4c8" stroke-width="2" stroke-linejoin="round"/>'
        for k, f in enumerate((0.38, 0.55, 0.72)):
            w = 9 * (1 - (f - 0.31) / 0.69)
            mx, my = cx + 84 * f * ca, cy + 84 * f * sa
            g += f'<line x1="{mx + w * px:.1f}" y1="{my + w * py:.1f}" x2="{mx - w * px:.1f}" y2="{my - w * py:.1f}" stroke="#9fb4c8" stroke-width="1.4"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="20" fill="none" stroke="#9fb4c8" stroke-width="12"/><circle cx="{cx}" cy="{cy}" r="20" fill="none" stroke="#fbfcfa" stroke-width="9"/>'
    return _svg12(g, "The 2-round spike snowflake: a ring of 12 single crochet with six pointed spikes", "0 0 280 200")


csf = top("Free crochet snowflake pattern (easy, 4 rounds)", "This little six-point snowflake is only four rounds, so it's a good first snowflake: a ring of double crochet, a round of chain loops, a round of shells, then picot points. Make it in cotton thread for a delicate tree decoration or in yarn for a quick window snowflake, then stiffen it so it stays flat.", "Crochet snowflake pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet an easy snowflake, work <strong>12 dc in a magic ring</strong>, then <strong>6 chain-3 loops</strong>, a <strong>shell in each loop</strong> and a <strong>picot point in each shell</strong>: four rounds and about 20 to 30 minutes. Stiffen it in <strong>white PVA glue mixed half and half with water</strong>, pin every point flat on a board covered in cling film and let it dry overnight.</div><p class="note" style="margin-top:8px">Updated 9 December 2026.</p></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Snowflake size and stiffener helper</h3>
<div class="row2"><div class="field"><label for="csf-y">Thread or yarn</label><select id="csf-y"><option value="t10">Size 10 crochet cotton, 1.75 mm hook</option><option value="t3" selected>Size 3 cotton, 2.5 mm hook</option><option value="sp">Sport / 4 ply (2), 3 mm hook</option><option value="dk">DK / light (3), 4 mm hook</option><option value="w">Worsted / aran (4), 5 mm hook</option></select></div>
<div class="field"><label for="csf-n">How many snowflakes</label><input type="number" id="csf-n" value="6" min="1" max="100" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="csf-m">Stiffen with</label><select id="csf-m"><option value="glue" selected>White PVA (school) glue and water</option><option value="starch">Liquid laundry starch</option><option value="corn">Cornflour (cornstarch) paste</option><option value="sugar">Sugar syrup (very stiff)</option><option value="spray">Spray starch (light hold)</option></select></div>
<div class="field"><span class="label" id="csf-t-l">Terms</span><div class="seg" role="group" aria-labelledby="csf-t-l" id="csf-t"><button type="button" data-v="us" aria-pressed="true">US</button><button type="button" data-v="uk" aria-pressed="false">UK</button></div></div></div>
</div><div class="result" aria-live="polite" id="csf-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_svg12('<rect x="0" y="0" width="280" height="200" rx="10" fill="#1f2a44"/>' + _snowflake(140, 100, 82, col="#fbfcfa", stroke="#9fb4c8"), "The finished crochet snowflake: a ring, six shells and six picot points", "0 0 280 200")}<figcaption><strong>The finished snowflake.</strong> Our own drawing of the pattern on this page.</figcaption></div></figure></div>
<h2>The pattern, round by round</h2>
<p class="sub">Stitch names follow the US / UK switch in the helper above (US by default). Tick each round as you finish it (kept on this device).</p>
<ul class="shp-list" id="csf-rounds">{csf_rounds}</ul>
<h2 id="easiest">Easiest crochet snowflake: 2 rounds, 10 minutes</h2>
<p>Never made a snowflake? Start with this spike snowflake. It's our own design and only uses chains, slip stitches and the four basic stitches, worked into a small ring. In worsted yarn it's about 4 in (10 cm) across; in size 3 cotton about 2.5 in (our estimates).</p>
<div class="gq-figs"><figure class="gq-fig"><div>{_csf_spike_svg()}<figcaption><strong>The spike snowflake.</strong> Our own drawing: 12 stitches in the middle and six spikes, each one worked down a chain.</figcaption></div></figure></div>
<ol><li><strong>Round 1:</strong> make a magic ring, ch 1, work 12 sc into the ring. Pull it closed tight and sl st to the first sc (12).</li>
<li><strong>Round 2:</strong> *sl st in the next stitch, ch 6; starting in the 2nd chain from the hook, work back down the chain: sl st, sc, hdc, dc, dc. Skip the next stitch of the ring.* Repeat from * 5 more times (6 spikes). Sl st to the first sl st and fasten off.</li>
<li><strong>Finish:</strong> weave in the ends, pin each spike out straight and stiffen it like the 4-round snowflake. For a bigger flake, make each spike ch 8 and work sl st, sc, hdc, hdc, dc, dc, tr back down.</li></ol>
<p>In UK terms: sc is dc, hdc is htr, dc is tr and tr is dtr. Once this feels easy, move on to the lacy 4-round pattern below.</p>
<h2>How to crochet a snowflake, step by step</h2>
<div class="gq-figs">{csf_cards}</div>
<h2>What you need</h2>
<ul><li><strong>Thread or yarn:</strong> white or ice-blue cotton holds its shape best and takes stiffener well. Size 10 crochet thread gives the classic lacy look; size 3 cotton or a DK cotton is easier for beginners because you can see the stitches. Acrylic works, but it never goes quite as crisp.</li>
<li><strong>Hook:</strong> 1.5 to 1.75 mm for size 10 thread, 2.25 to 2.5 mm for size 3, or the label size for yarn.</li>
<li><strong>To finish:</strong> a stiffener (see below), a bowl, an old towel, a foam board, cork board or folded cardboard covered with cling film or a plastic bag, and rust-proof pins.</li></ul>
<h2>Abbreviations</h2>
<p><strong>ch</strong> chain, <strong>sl st</strong> slip stitch, <strong>sc</strong> single crochet (UK double crochet), <strong>dc</strong> double crochet (UK treble), <strong>sk</strong> skip, <strong>st</strong> stitch, <strong>*…*</strong> repeat the part between the stars. A <strong>ch-3 loop</strong> is the space under a chain 3. New to these? See <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a>, <a href="{href("how-to-crochet-magic-ring.html")}">the magic ring</a> and <a href="{href("how-to-slip-stitch-crochet.html")}">joining with a slip stitch</a>.</p>
<h2 id="stiffen">How to stiffen crochet snowflakes</h2>
<p>All the usual methods work the same way: soak, squeeze, pin, dry. The difference is how stiff the snowflake ends up and how it copes with damp.</p>
<table class="mt"><thead><tr><th>Stiffener</th><th>How to mix it</th><th>Result</th></tr></thead><tbody>
<tr><td>White PVA glue</td><td>About equal parts glue and water (more glue for stiffer)</td><td>Firm, lasts for years, dries clear. The easiest choice.</td></tr>
<tr><td>Liquid laundry starch</td><td>Use straight from the bottle</td><td>Medium stiff; washes out, so you can re-shape it next year.</td></tr>
<tr><td>Cornflour paste</td><td>Stir about 1 tablespoon cornflour into a little cold water, add to 1 cup of boiling water, stir until it thickens a little, cool</td><td>Medium; cheap and kitchen-safe. Can soften in damp rooms.</td></tr>
<tr><td>Sugar syrup</td><td>Equal parts sugar and water, warmed until the sugar dissolves, cooled</td><td>Very stiff, but goes sticky in humid air and can attract insects. Store in a dry box.</td></tr>
<tr><td>Spray starch</td><td>Pin the snowflake first, then spray until damp; repeat once dry</td><td>Light hold; good for big yarn snowflakes or a quick touch-up.</td></tr>
<tr><td>Ready-made fabric stiffener</td><td>As the bottle says</td><td>Very firm and reliable; the most expensive.</td></tr></tbody></table>
<ol><li><strong>Soak</strong> the snowflake in the mixture for a minute, working it in with your fingers.</li>
<li><strong>Squeeze</strong> out the extra (don't wring it), then blot it in a towel so the holes aren't filled with glue.</li>
<li><strong>Pin</strong> it face up on your covered board. Put a pin in the centre of the ring first, then one in each of the 6 points, then the side picots. Use a printed hexagon or a ruler so the points are evenly spaced.</li>
<li><strong>Dry</strong> it completely, usually overnight (up to 24 hours for glue in a cool room). Don't use a hair dryer on sugar syrup.</li>
<li><strong>Unpin</strong> and check: if it's still floppy, give it a second, slightly stronger coat.</li></ol>
<p>Our guide to <a href="{href("how-to-block-knitting-crochet.html")}">blocking knitting and crochet</a> covers pinning and spray blocking for larger pieces.</p>
<p>Want a whole flurry for the windows in minutes? Cut some <a href="{href("how-to-make-paper-snowflakes.html")}">paper snowflakes</a> with our free printable templates.</p>
<h2 id="fix">Snowflake problems and fixes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Problem</th><th>Why</th><th>Fix</th></tr></thead><tbody>
<tr><td>It cups or curls</td><td>Chains tighter than the stitches</td><td>Go up a hook size for round 2, or chain more loosely; stiffening also flattens it</td></tr>
<tr><td>It ruffles</td><td>Shells too big for the loops</td><td>Use 1 dc either side of the ch 2 instead of 2</td></tr>
<tr><td>Points are uneven</td><td>Different chain counts, or uneven pinning</td><td>Count the chains in every point (3, 6, 3) and pin them all to the same circle</td></tr>
<tr><td>Big hole in the middle</td><td>Magic ring not pulled tight</td><td>Pull the tail hard before you join round 1, then weave it in firmly</td></tr>
<tr><td>Glue left a film in the holes</td><td>Too much glue, not blotted</td><td>Poke it out with a pin while wet, blot in a towel, and add a little more water next time</td></tr>
<tr><td>It stuck to the board</td><td>Pinned straight onto card or foam</td><td>Cover the board with cling film, wax paper or a plastic bag first</td></tr>
<tr><td>Sticky or attracting ants</td><td>Sugar syrup in damp air</td><td>Wash it out and re-stiffen with glue or starch</td></tr>
<tr><td>Floppy next year</td><td>Starch and cornflour soften over time</td><td>Give it a fresh coat, pin and dry again</td></tr>
</tbody></table></div>
<h2 id="garland">How many snowflakes for a garland?</h2>
<p>Space them about one snowflake-width apart so each one shows. This table uses about 6 in (15 cm) from centre to centre for yarn snowflakes and 4 in (10 cm) for thread snowflakes, our own spacing; add a few spares for the ends.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Garland length</th><th>Yarn snowflakes (6 in apart)</th><th>Thread snowflakes (4 in apart)</th></tr></thead><tbody>
<tr><td>3 ft (90 cm), a small window</td><td>6</td><td>9</td></tr>
<tr><td>6 ft (1.8 m), a mantel</td><td>12</td><td>18</td></tr>
<tr><td>9 ft (2.7 m), a tree garland</td><td>18</td><td>27</td></tr>
<tr><td>12 ft (3.6 m), a doorway or staircase</td><td>24</td><td>36</td></tr>
</tbody></table></div>
<p>Thread them onto a long chain or a ribbon, or tie each one on with clear fishing line so they seem to float. The <a href="#easiest">2-round spike snowflake</a> is the quickest way to fill a long garland.</p>
<h2 id="store">How to store crochet snowflakes</h2>
<ul><li><strong>Keep them flat and dry.</strong> Lay them in a flat box between sheets of wax paper or tissue, so the points don't bend. Avoid damp lofts and basements: moisture softens starch, cornflour and sugar, and can cause mildew.</li>
<li><strong>Glue lasts, starch doesn't.</strong> A glue-stiffened snowflake stays stiff for years but can't be washed. Starched snowflakes can be washed and re-stiffened when they go limp.</li>
<li><strong>Skip sugar for outdoor or humid spots.</strong> It can go sticky and attract ants; use glue or a ready-made stiffener instead.</li></ul>
<h2>Ideas for your snowflakes</h2>
<p>Hang them on the tree with fishing line, string a garland across a window, stitch one onto a <a href="{href("christmas-stocking-calculator.html")}">Christmas stocking</a>, use one as a gift topper with our <a href="{href("christmas-crafts.html")}">printable gift tags</a>, or glue a flat stiffened one into a <a href="{href("junk-journal-page-ideas.html")}#christmas">Christmas junk journal</a> spread. Pair them with our <a href="{href("crochet-christmas-ornament-pattern.html")}">crochet bauble pattern</a> for a matching set. Selling them? Sets of 6 or 12 sell better than singles: price your time with the <a href="{href("how-to-price-crochet-items.html")}">crochet pricing guide</a>.</p>
<p class="note">Pattern, drawings and wording are our own (28 Nov 2026). Stiffening methods are standard craft practice, checked against The Purple Poncho, Crochet Spot, Hunker and Itchin' for some Stitchin' tutorials (storage and re-stiffening rechecked 9 Dec 2026 against Crochet Spot and Itchin' for some Stitchin'); mixing amounts vary between sources, so test on a swatch. Sizes, yarn and time are our estimates.</p>
</div></div></section>'''
csf_faq = [
    ("How do you crochet a simple snowflake for beginners?", "Work 12 double crochet in a magic ring, then 6 chain-3 loops, then a shell of (2 dc, ch 2, 2 dc) in each loop, and finish with a point of (sc, ch 3, sc, ch 6, sc, ch 3, sc) in each shell. Stiffen it and pin it flat to dry."),
    ("How do you stiffen crochet snowflakes?", "Soak them in white PVA glue mixed about half and half with water (or liquid starch), squeeze out the extra, pin every point flat on a board covered with cling film and leave them to dry overnight."),
    ("Can you stiffen crochet snowflakes with cornstarch?", "Yes. Cook a thin cornflour paste (about a tablespoon in a cup of water, heated until it thickens slightly), cool it, soak the snowflakes, pin and dry. It gives a medium hold and can soften in damp rooms."),
    ("What thread is best for crochet snowflakes?", "Mercerised cotton crochet thread in size 10 for a classic lacy snowflake, or size 3 cotton for an easier, slightly bigger one. Cotton holds stiffener better than acrylic."),
    ("How big is a crochet snowflake?", "This 4-round pattern is about 3 in across in size 10 thread, 3.75 in in size 3 cotton and 5.5 in in worsted yarn (our estimates)."),
    ("What is the easiest crochet snowflake?", "A 2-round spike snowflake: 12 sc in a magic ring, then six spikes, each one a chain 6 worked back down with sl st, sc, hdc, dc, dc, skipping one stitch of the ring between spikes. It takes about 10 minutes."),
    ("How do you store crochet snowflakes?", "Lay them flat in a box between wax paper or tissue, somewhere dry. Damp air softens starch and sugar stiffening and can cause mildew."),
    ("Can you wash a stiffened crochet snowflake?", "Starched or sugar-stiffened snowflakes can be washed and then re-stiffened. Glue stiffening is permanent and should not be washed."),
    ("How long does a crochet snowflake take?", "About 20 to 30 minutes for this pattern once you know it, plus overnight drying after stiffening."),
]
SHOP_FOR["crochet-snowflake-pattern.html"] = ["christmas-gift-tags", "december-days-journal-kit", "crochet-knitting-pricing-calculator", "christmas-gift-planner-budget"]
page("crochet-snowflake-pattern.html", "Free Crochet Snowflake Pattern (Easy) + How to Stiffen It",
     "Free easy 4-round crochet snowflake pattern with tick boxes and drawn steps, plus how to stiffen snowflakes with glue, starch, cornflour or sugar.",
     csf, csf_faq, "Crochet snowflake pattern", app_name="Crochet snowflake size and stiffener helper")


# ======== HOW TO CROCHET A BLANKET ========
# Demand: 'how to crochet a blanket for beginners step by step' (SERP 28 Nov: Apartment Therapy, Make and Do Crew, LoveCrafts UK, EasyCrochet,
# Jo to the World baby + throw, Skillshare x3, Stylist, Daily Crochet, B.Hooked, Handy Little Me, eHow, Caydo, Storables). We had size, chain,
# granny, C2C and pricing tools but no step-by-step 'first blanket' guide. Gauges and yardage use the same model as /blanket-size-calculator and
# /temperature-blanket-planner (CYC-based sc gauge by weight x stitch factors); all amounts labelled estimates.

def _cbk_svg(step, label):
    if step == 1:
        s = "".join(f'<ellipse cx="{40 + i * 20}" cy="100" rx="10" ry="6" fill="none" stroke="{_BERRY}" stroke-width="4"/>' for i in range(11)) + f'<text x="140" y="160" {_T12} text-anchor="middle">a long foundation chain</text>'
    elif step == 2:
        s = ("".join(f'<ellipse cx="{40 + i * 20}" cy="120" rx="10" ry="6" fill="none" stroke="{_BERRY}" stroke-width="4"/>' for i in range(11))
             + "".join(f'<rect x="{32 + i * 20}" y="84" width="16" height="30" rx="4" fill="{_TEAL}" stroke="{_INK}" stroke-width="1.4"/>' for i in range(10))
             + f'<text x="140" y="168" {_T12} text-anchor="middle">row 1: a stitch in each chain</text>')
    elif step == 3:
        s = ("".join(f'<rect x="{32 + i * 20}" y="104" width="16" height="30" rx="4" fill="{_TEAL}" stroke="{_INK}" stroke-width="1.4"/>' for i in range(10))
             + f'<path d="M240 104 q22 -10 0 -34" fill="none" stroke="{_GOLD}" stroke-width="4" marker-end="url(#a17)"/><defs><marker id="a17" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="{_GOLD}"/></marker></defs>'
             + "".join(f'<ellipse cx="236" cy="{62 - i * 12}" rx="5" ry="7" fill="none" stroke="{_BERRY}" stroke-width="3"/>' for i in range(2))
             + f'<text x="140" y="168" {_T12} text-anchor="middle">turn, chain up, work back</text>')
    elif step == 4:
        s = ("".join(f'<rect x="60" y="{30 + j * 22}" width="160" height="20" rx="3" fill="{(_TEAL, "#5fb1ac")[j % 2]}" stroke="{_INK}" stroke-width="1.2"/>' for j in range(6))
             + f'<text x="140" y="180" {_T12} text-anchor="middle">row after row, count every few rows</text>')
    elif step == 5:
        s = ("".join(f'<rect x="60" y="{30 + j * 22}" width="160" height="20" rx="3" fill="{_TEAL if j < 3 else _BERRY}" stroke="{_INK}" stroke-width="1.2"/>' for j in range(6))
             + f'<path d="M226 96 q20 6 20 30" fill="none" stroke="{_BERRY}" stroke-width="4"/><path d="M226 92 q24 -6 26 -30" fill="none" stroke="{_TEAL}" stroke-width="4"/>'
             + f'<text x="140" y="180" {_T12} text-anchor="middle">join a new skein at the edge</text>')
    else:
        s = (f'<rect x="54" y="24" width="172" height="140" rx="4" fill="{_GOLD}" stroke="{_INK}" stroke-width="2"/><rect x="66" y="36" width="148" height="116" rx="2" fill="{_TEAL}" stroke="{_INK}" stroke-width="1.2"/>'
             + "".join(f'<line x1="66" y1="{y}" x2="214" y2="{y}" stroke="#fbfcfa" stroke-width="1" opacity=".4"/>' for y in range(46, 152, 10))
             + f'<text x="140" y="186" {_T12} text-anchor="middle">a border all round, then weave in ends</text>')
    return _svg12(s, label)


CBK_STEPS = [(1, "1. Chain the width", "Make a slip knot and chain the number the writer gives you. Keep it loose: a tight chain makes the bottom edge pull in. Count twice."),
             (2, "2. Work row 1", "Work your stitch into the right chain from the hook (2nd for sc, 3rd for hdc, 4th for dc), then one stitch in every chain to the end."),
             (3, "3. Turn and chain", "Turn the work, chain 1 (sc), 2 (hdc) or 3 (dc) to climb up to the next row, then work one stitch in each stitch back across."),
             (4, "4. Keep going", "Repeat row after row. Count your stitches every few rows: one missing stitch at the edge is the most common beginner slip."),
             (5, "5. Join new yarn", "When a skein runs out, change at the end of a row: finish the last stitch with the new yarn and leave 6 in tails to weave in."),
             (6, "6. Add a border", "Work 1 to 3 rounds of sc all round, with 3 sc in each corner. It hides the uneven edges. Then weave in every end.")]
cbk_cards = "".join(f'<figure class="gq-fig"><div>{_cbk_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in CBK_STEPS)

_bk_opts = "".join(f'<option value="{b["id"]}"{" selected" if b["id"] == "throw" else ""}>{e(b["name"])} ({b["w"]} x {b["l"]} in)</option>' for b in D["blankets"]) + '<option value="custom">My own size</option>'

cbk = top("How to crochet a blanket for beginners", "A plain blanket worked in rows is the classic first big crochet project: you only need one stitch and a lot of rows. Every step is drawn below, and the writer tells you how many chains to start with, how many rows to work, how much yarn to buy and roughly how long it'll take, for any size from a lovey to a king.", "How to crochet a blanket") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet a blanket, <strong>chain the width you want</strong> (about 150 chains for a 50 in throw in worsted half double crochet), work <strong>one stitch in each chain</strong> for the first row, then <strong>turn, chain up and work one stitch in each stitch</strong>, row after row, until it's long enough. Finish with a <strong>border of single crochet all round</strong> (3 sc in each corner) and weave in the ends. A 50 x 60 in throw in worsted hdc takes roughly 2,350 to 3,000 yards, about 12 to 15 skeins of 200 yd, and 20 to 30 hours (our estimates). Half double crochet is the best beginner stitch: quicker than single crochet, less holey than double.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Beginner blanket pattern writer</h3>
<div class="row2"><div class="field"><label for="cbk-z">Blanket size</label><select id="cbk-z">{_bk_opts}</select></div>
<div class="field" id="cbk-own" hidden><label for="cbk-w">Width x length (in)</label><div class="row2"><input type="number" id="cbk-w" value="50" min="8" max="120" inputmode="decimal" aria-label="Width in inches"><input type="number" id="cbk-l" value="60" min="8" max="120" inputmode="decimal" aria-label="Length in inches"></div></div></div>
<div class="row2"><div class="field"><label for="cbk-y">Yarn</label><select id="cbk-y"><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky / bulky (5)</option><option value="6">Super bulky (6)</option><option value="7">Jumbo (7)</option></select></div>
<div class="field"><label for="cbk-s">Stitch</label><select id="cbk-s"><option value="sc">Single crochet (dense, warm, slowest)</option><option value="hdc" selected>Half double crochet (best for beginners)</option><option value="dc">Double crochet (quickest, more holes)</option></select></div></div>
<div class="row2"><div class="field"><label for="cbk-k">Yards per skein (from the label)</label><input type="number" id="cbk-k" value="200" min="20" max="2000" inputmode="numeric"></div>
<div class="field"><label for="cbk-g">Your swatch: stitches per 4 in (optional)</label><input type="number" id="cbk-g" placeholder="leave blank for a typical gauge" min="2" max="40" step="0.5" inputmode="decimal"></div></div>
<div class="field"><span class="label" id="cbk-t-l">Terms</span><div class="seg" role="group" aria-labelledby="cbk-t-l" id="cbk-t"><button type="button" data-v="us" aria-pressed="true">US</button><button type="button" data-v="uk" aria-pressed="false">UK</button></div></div>
</div><div class="result" aria-live="polite" id="cbk-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a blanket, step by step</h2>
<div class="gq-figs">{cbk_cards}</div>
<h2>What you need for your first blanket</h2>
<ul><li><strong>Yarn:</strong> a smooth, light-coloured acrylic or acrylic blend in worsted (4) or chunky (5). It's soft, machine washable and kind to your budget. Buy all the skeins at once and check they share the same dye lot number, or colours can differ slightly.</li>
<li><strong>Hook:</strong> the size on the yarn label or one bigger for a softer drape: about 5.5 to 6 mm (I-9 to J-10) for worsted, 8 mm (L-11) for chunky. An ergonomic handle saves your wrist on a big project.</li>
<li><strong>Also:</strong> stitch markers (one in the first and last stitch of each row makes edges easy), a tape measure, scissors and a tapestry needle.</li></ul>
<h2>Which crochet stitch is best for a beginner blanket?</h2>
<p><strong>Half double crochet</strong> is the sweet spot: it grows faster than single crochet but stays solid and warm. <strong>Single crochet</strong> is easiest to count but makes a stiffer, heavier blanket and uses more yarn. <strong>Double crochet</strong> is quickest and drapes nicely, but the gaps make it a bit less warm. Once you're happy with rows, try the <a href="{href("how-to-crochet-a-granny-square.html")}">granny square</a> (and <a href="{href("granny-square-blanket-calculator.html")}">how many squares you need</a>), corner to corner with the <a href="{href("c2c-blanket-calculator.html")}">C2C calculator</a>, or stripes with the <a href="{href("stripe-generator.html")}">stripe generator</a>. See all the basics on <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a>.</p>
<h2>How many chains for a crochet blanket?</h2>
<p>Multiply the width you want by your stitches per inch, then add the turning chain: 1 extra for sc, 2 for hdc and 2 for dc (with the skipped chains counted as the first dc). The writer does this; if you crocheted a swatch, type your own stitches per 4 in for a more exact number. The <a href="{href("foundation-chain-calculator.html")}">foundation chain calculator</a> handles pattern multiples and other stitches, and the <a href="{href("blanket-size-calculator.html")}">blanket size chart</a> lists standard sizes.</p>
<h2>How to keep crochet blanket edges straight</h2>
<ul><li>Put a stitch marker in the first and the last stitch of every row, so you never miss or add one.</li>
<li>Know whether your turning chain counts as a stitch (it doesn't for sc and hdc in this writer; it does for dc, so skip the first stitch and work into the top of the turning chain at the end).</li>
<li>Count your stitches every 5 to 10 rows. A <a href="{href("row-counter.html")}">row counter</a> helps keep track of rows too.</li>
<li>If the blanket gets wider or narrower, pull back (frog) to the last good row: it's quicker than fighting it later.</li></ul>
<h2>How long does it take to crochet a blanket?</h2>
<p>For a beginner, a baby blanket in worsted hdc is about 9 to 13 hours, a throw 20 to 30 and a queen 60 or more. Chunky yarn and double crochet are the quickest ways to cut it down. The writer gives a rough time for your size, and the <a href="{href("crochet-time-estimator.html")}">crochet time calculator</a> tells you if it'll be ready for a date.</p>
<h2>Finishing your blanket</h2>
<p>For the border, the <a href="{href("crochet-blanket-border.html")}">crochet blanket border writer</a> counts the stitches for each side and corner, round by round, with the yarn it takes.</p>
<p>Weave in every end at least 2 in in three directions (see <a href="{href("how-to-weave-in-ends.html")}">how to weave in ends</a>), then wash and lay it flat or block it to straighten the edges (<a href="{href("how-to-block-knitting-crochet.html")}">how to block crochet</a>). Prefer needles? See <a href="{href("how-to-knit-a-blanket.html")}">how to knit a blanket</a>. Making it to sell or gift? Work out a fair price with the <a href="{href("how-to-price-a-crochet-blanket.html")}">crochet blanket price calculator</a>.</p>
<p class="note">Method is standard crochet technique, checked against LoveCrafts, EasyCrochet and Jo to the World beginner blanket guides (28 Nov 2026). Gauges use typical Craft Yarn Council ranges for each yarn weight; chain counts, rows, yardage and hours are our estimates, so make a swatch and buy a spare skein. Drawings and wording are our own.</p>
</div></div></section>'''
cbk_faq = [
    ("How do you crochet a blanket for beginners?", "Chain the width you want, work one stitch in each chain for row 1, then turn, chain 1 to 3 and work one stitch in each stitch, row after row, until it's long enough. Finish with a single crochet border and weave in the ends."),
    ("How many chains do I need for a crochet blanket?", "Width in inches times your stitches per inch, plus the turning chain. For a 50 in throw in worsted half double crochet that's about 150 chains; for a 36 in baby blanket about 110 (our estimates)."),
    ("How much yarn do I need to crochet a blanket?", "Roughly 1,000 to 1,300 yards of worsted for a 36 in baby blanket and 2,350 to 3,000 yards for a 50 x 60 in throw in half double crochet (our estimates). Single crochet uses more."),
    ("What is the easiest crochet stitch for a blanket?", "Half double crochet: it's quick, solid and easy to count. Single crochet is simpler but slower; double crochet is quickest but more open."),
    ("How long does it take to crochet a blanket?", "About 9 to 13 hours for a baby blanket and 20 to 30 hours for a throw in worsted half double crochet, for a beginner. Chunky yarn is much quicker."),
    ("Why is my crochet blanket getting wider?", "You're adding a stitch at the ends of rows, usually by working into the turning chain or the first stitch twice. Mark the first and last stitch of each row and count every few rows."),
]
exec((ROOT / "rec50.py").read_text())
SHOP_FOR["how-to-crochet-a-blanket.html"] = ["2027-crochet-knitting-planner", "crochet-knitting-pricing-calculator", "yarn-stash-tracker", "christmas-gift-planner-budget"]
page("how-to-crochet-a-blanket.html", "How to Crochet a Blanket for Beginners (+ Pattern Writer)",
     "How to crochet a blanket for beginners: six drawn steps, easy blanket stitches compared, moss stitch, border counts for the sides and a free pattern writer.",
     cbk, cbk_faq, "How to crochet a blanket", app_name="Beginner crochet blanket pattern writer")
