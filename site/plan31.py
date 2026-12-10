# ---------------- 29 Nov 2026 run 31: CROCHET POINSETTIA PATTERN (size writer) + crochet star ornament H2 on the ornament page (plan17 edit) ----------------
# Executed from build.py after plan30.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27/_ring27 from plan27).
# Indexing-first rule (DEMAND.md 29 Nov): this is the run's only NEW page; the rest of the run improves existing pages.
# Demand: 'crochet poinsettia pattern free easy' (SERP 29 Nov: Gathered free poinsettia, Desert Blossom Crafts ornament, PlanetJune poinsettia,
# AllFreeCrochet, Maggie's Crochet, Ribblr, Ravelry x9 listings; all one fixed size, no size writer).
# Pattern, drawings and wording are our own: a yellow picot centre, a red back disc and separate leaf-shaped petals sewn on are standard
# crochet flower methods. Gauge from the Craft Yarn Council crochet ranges; petal length, yarn and time are our estimates. JS in assets/app.js (pn-*).
import math as _m31

_RED31, _GRN31 = "#c8283a", "#2f7d4a"


def _petal31(cx, cy, ang, ln, w, col, stroke="none"):
    a = _m31.radians(ang)
    dx, dy = _m31.cos(a), _m31.sin(a)
    tx, ty = cx + dx * ln, cy + dy * ln
    mx, my = cx + dx * ln * 0.45, cy + dy * ln * 0.45
    px, py = -dy * w, dx * w
    return (f'<path d="M{cx:.1f} {cy:.1f} Q{mx + px:.1f} {my + py:.1f} {tx:.1f} {ty:.1f} Q{mx - px:.1f} {my - py:.1f} {cx:.1f} {cy:.1f}Z" '
            f'fill="{col}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<path d="M{cx + dx * 6:.1f} {cy + dy * 6:.1f} L{tx - dx * 6:.1f} {ty - dy * 6:.1f}" stroke="rgba(0,0,0,.18)" stroke-width="1.4"/>')


def _centre31(cx, cy, r=12):
    loops = "".join(f'<circle cx="{cx + (r + 4) * _m31.cos(2 * _m31.pi * i / 6):.1f}" cy="{cy + (r + 4) * _m31.sin(2 * _m31.pi * i / 6):.1f}" r="4.5" fill="{_GOLD}" stroke="#a86f00" stroke-width="1"/>' for i in range(6))
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{_GOLD}" stroke="#a86f00" stroke-width="1.2"/>' + loops


def _flower31(cx, cy, sc=1.0, n=6, layers=2, leaves=5):
    s = ""
    for i in range(leaves):
        s += _petal31(cx, cy, 90 + 360 / leaves * i + 36, 84 * sc, 24 * sc, _GRN31)
    for i in range(n):
        s += _petal31(cx, cy, -90 + 360 / n * i, 70 * sc, 25 * sc, _RED31)
    if layers == 2:
        for i in range(n):
            s += _petal31(cx, cy, -90 + 360 / n * (i + 0.5), 54 * sc, 20 * sc, "#e0485a")
    return s + _centre31(cx, cy, 11 * sc)


def _pn_svg(step, label):
    if step == 1:
        s = (_centre31(140, 92, 20) + f'<circle cx="140" cy="92" r="6" fill="none" stroke="#a86f00" stroke-width="1.5" stroke-dasharray="3 2"/>'
             f'<text x="140" y="160" {_T12} text-anchor="middle">6 sc in a magic ring, then a little</text><text x="140" y="178" {_T12} text-anchor="middle">loop (ch 3) in each stitch</text>')
    elif step == 2:
        s = (f'<circle cx="140" cy="92" r="44" fill="{_RED31}"/>' + _ring27(140, 92, 30, 12, "#f6d2d7", 3) + _ring27(140, 92, 14, 6, "#f6d2d7", 3) +
             f'<text x="140" y="166" {_T12} text-anchor="middle">a small flat circle in red</text><text x="140" y="184" {_T12} text-anchor="middle">to sew everything onto</text>')
    elif step == 3:
        ch = "".join(f'<ellipse cx="{40 + i * 20}" cy="128" rx="9" ry="5" fill="none" stroke="{_INK}" stroke-width="1.6"/>' for i in range(11))
        hts = [4, 10, 18, 30, 34, 34, 30, 18, 10, 6]
        sts = "".join(f'<rect x="{51 + i * 20}" y="{120 - h}" width="10" height="{h}" rx="2" fill="{_RED31}"/>' for i, h in enumerate(hts))
        s = (ch + sts + f'<text x="34" y="160" {_T12}>tip</text><text x="226" y="160" {_T12}>base</text>'
             f'<text x="140" y="182" {_T12} text-anchor="middle">short stitches at both ends, tall ones in the middle</text>')
    elif step == 4:
        s = "".join(_petal31(30 + i * 46, 150, -90, 100, 21, _RED31) for i in range(6)) + f'<text x="140" y="186" {_T12} text-anchor="middle">make 5 or 6 petals per layer</text>'
    elif step == 5:
        s = (_petal31(70, 150, -60, 110, 22, _GRN31) + _petal31(150, 150, -90, 120, 22, _GRN31) + _petal31(230, 150, -120, 110, 22, _GRN31) +
             f'<text x="140" y="186" {_T12} text-anchor="middle">green leaves, a little longer than the petals</text>')
    else:
        s = _flower31(140, 92, 0.98) + f'<text x="140" y="192" {_T12} text-anchor="middle">leaves, petals, inner petals, centre</text>'
    return _svg12(s, label)


def _pn_petal_svg():
    # our own drawing: one petal worked along both sides of a chain of 9 (recovery run 11, 10 Dec 2026)
    T = 'font-family="Inter,sans-serif" font-size="13" fill="#1f2a44"'
    bg = '<rect width="420" height="230" rx="10" fill="#f6f1e6"/>'
    hts = [(4, "sl st"), (12, "sc"), (20, "hdc"), (30, "dc"), (30, "dc"), (30, "dc"), (20, "hdc"), (12, "sc"), (8, "")]
    x0, cy = 60, 112
    outline = "M44 112 " + " ".join(f"L{x0 + i * 34} {cy - h - 8}" for i, (h, _) in enumerate(hts)) + " C 370 96 370 128 " + f"{x0 + 8 * 34} {cy + 16} " + " ".join(f"L{x0 + i * 34} {cy + h + 8}" for i, (h, _) in reversed(list(enumerate(hts)))) + " Z"
    body = f'<path d="{outline}" fill="#c8283a" stroke="#1f2a44" stroke-width="1.5" stroke-linejoin="round"/>'
    for i, (h, _) in enumerate(hts):
        x = x0 + i * 34
        body += f'<ellipse cx="{x}" cy="{cy}" rx="13" ry="5" fill="none" stroke="#f6f1e6" stroke-width="2"/>'
        body += f'<path d="M{x} {cy - 6} L{x} {cy - h - 4} M{x} {cy + 6} L{x} {cy + h + 4}" stroke="#f6f1e6" stroke-width="2"/>'
    for i, (h, n) in enumerate(hts):
        if n:
            body += f'<text x="{x0 + i * 34}" y="{cy - 50}" {T} text-anchor="middle">{n}</text>'
    body += (f'<text x="22" y="186" {T}>tip: (sl st, ch 2, sl st)</text><path d="M40 172 L44 118" stroke="#b8326a" stroke-width="1.5"/>'
             f'<text x="398" y="186" {T} text-anchor="end">base: 3 sc round the end</text><path d="M356 172 L346 124" stroke="#b8326a" stroke-width="1.5"/>'
             f'<text x="210" y="214" {T} text-anchor="middle">ch 10: one side, round the base, back along the other</text>')
    return _svg12(bg + body, "One crochet poinsettia petal on a chain of 10: slip stitch at the tip, then single, half double and three double crochet in the middle, half double and single, 3 single crochet round the base, and the same back along the other side", "0 0 420 230")


PN_STEPS = [(1, "1. Make the centre", "With yellow, work 6 single crochet in a magic ring and join. Then make a tiny chain-3 loop in each stitch for the little flower buds in the middle."),
            (2, "2. Make the back disc", "With red, work a small flat circle (6 then 12 stitches). Everything gets sewn onto it, so the flower stays flat and strong."),
            (3, "3. Crochet a petal", "Chain the number the writer gives, then work back along the chain: short stitches at the tip, tall ones in the middle and short ones at the base, and the same along the other side."),
            (4, "4. Make all the petals", "Make 5 or 6 petals for the outer layer. For a fuller flower, make a second layer a little shorter, in the same red or a lighter one."),
            (5, "5. Add the leaves", "Make 3 to 6 green leaves the same way, a few chains longer than the petals, so they peep out between them."),
            (6, "6. Sew it together", "Sew the leaves to the back of the disc, then the outer petals, the inner petals in the gaps, and the centre on top. Add a pin back, clip or hanging loop.")]

pn = top("Free crochet poinsettia pattern (any size)", "A crochet poinsettia is a quick Christmas flower for the tree, a gift, a brooch, a garland or the front of a wreath. Choose the size, yarn and how full you'd like it, and the writer gives every chain and stitch for the petals, leaves and centre, how many to make and how much yarn and time it takes, in US or UK terms.", "Crochet poinsettia pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> crochet a <strong>yellow magic ring centre</strong>, a <strong>small red disc</strong> and 5 or 6 <strong>pointed petals</strong> (chain a length, then short stitches at the ends and tall ones in the middle, along both sides of the chain), and sew the petals and a few green leaves behind the centre. A 5 in two-layer flower in worsted yarn starts each petal with about chain 8 and takes roughly 40 to 50 yards and 1.5 to 2 hours (our estimates).</div><p class="note" style="margin-top:8px">Updated 10 December 2026. Also on this page: <a href="#petal">the petal drawn stitch by stitch</a>, <a href="#attach">brooch, clip and wreath fixings</a>, <a href="#fix">fixes</a> and <a href="#pets">a pet-safe poinsettia</a>.</p></div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet poinsettia pattern writer</h3>
<div class="row2"><div class="field"><label for="pn-d">Flower size across (in)</label><input type="number" id="pn-d" value="5" min="2" max="12" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="pn-y">Yarn</label><select id="pn-y"><option value="2">Sport / fine (2)</option><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky (5)</option></select></div></div>
<div class="row2"><div class="field"><label for="pn-p">Petals per layer</label><select id="pn-p"><option value="5">5 petals</option><option value="6" selected>6 petals</option></select></div>
<div class="field"><label for="pn-l">Layers</label><select id="pn-l"><option value="1">1 layer (flat, quick)</option><option value="2" selected>2 layers (fuller)</option></select></div></div>
<div class="row2"><div class="field"><label for="pn-g">Green leaves</label><select id="pn-g"><option value="0">None</option><option value="3">3 leaves</option><option value="5" selected>5 leaves</option><option value="6">6 leaves</option></select></div>
<div class="field"><label for="pn-u">Use it as</label><select id="pn-u"><option value="orn" selected>Tree ornament</option><option value="pin">Brooch or hair clip</option><option value="top">Gift topper or wreath trim</option><option value="gar">Garland</option></select></div></div>
<div class="row2"><div class="field" id="pn-gf"><label for="pn-gl">Garland length (ft)</label><input type="number" id="pn-gl" value="6" min="1" max="30" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="pn-n">How many flowers</label><input type="number" id="pn-n" value="1" min="1" max="60" step="1" inputmode="numeric"></div></div>
<div class="field"><label for="pn-t">Terms</label><select id="pn-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div>
</div><div class="result" aria-live="polite" id="pn-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_svg12(_flower31(80, 100, 0.85, 6, 2, 5) + _flower31(210, 104, 0.62, 5, 1, 3), "Two finished crochet poinsettias: a full two-layer flower with green leaves and a small one-layer flower")}<figcaption><strong>The finished flowers.</strong> Our own drawing: a two-layer poinsettia with 5 leaves, and a quick one-layer one for a garland.</figcaption></div></figure></div>
<h2>How to crochet a poinsettia, step by step</h2>
<div class="gq-figs">{_cards27(_pn_svg, PN_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> red (or white, cream or pale pink for a winter look), green and a scrap of yellow or gold. Smooth acrylic or cotton shows the petal shape best; a metallic thread held with the yellow adds sparkle.</li>
<li><strong>Hook:</strong> a size or so smaller than the yarn label suggests, so the petals are firm and lie flat. The writer suggests one for your yarn.</li>
<li><strong>Also:</strong> a tapestry needle, scissors, and a pin back, hair clip, ribbon or cord depending on how you'll use it. Fabric stiffener or a sugar or glue-and-water mix helps the petals hold their shape.</li></ul>
<p>New to crochet? Learn the stitches in <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a>, and the centre in <a href="{href("how-to-crochet-magic-ring.html")}">how to make a magic ring</a>.</p>
<h2>Poinsettia sizes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Use</th><th>Size across</th><th>Good yarn</th></tr></thead><tbody>
<tr><td>Brooch, hair clip, card topper</td><td>2.5 to 3.5 in</td><td>sport or DK</td></tr>
<tr><td>Tree ornament, gift topper, garland</td><td>4 to 6 in</td><td>DK or worsted</td></tr>
<tr><td>Wreath trim or napkin ring</td><td>4 to 5 in</td><td>worsted</td></tr>
<tr><td>Table centrepiece or door flower</td><td>8 to 12 in</td><td>chunky</td></tr></tbody></table></div>
<p>Sizes are a guide; your tension changes them, so crochet one petal and measure it against the writer's petal length before making the rest.</p>
<h2 id="petal">The petal stitch by stitch (US terms)</h2>
<div class="gq-figs"><figure class="gq-fig"><div>{_pn_petal_svg()}<figcaption><strong>One petal.</strong> Our own drawing: a chain of 9 worked along one side and back along the other, short stitches at the ends and tall ones in the middle.</figcaption></div></figure></div>
<p>Every petal and leaf is the same shape, just a different length. For example, ch 10. In the 2nd ch from the hook (the tip): sl st, sc, hdc, dc, dc, dc, hdc, sc, then 3 sc in the last ch to turn round the base. Along the other side of the chain: sc, hdc, dc, dc, dc, hdc, sc, then (sl st, ch 2, sl st) in the tip for a little point. Fasten off with a long tail to sew with. Longer petals get treble crochet in the middle; the writer works it out. In UK terms sc is dc, hdc is htr, dc is tr and tr is dtr; see <a href="{href("crochet-terms.html")}">US vs UK crochet terms</a>.</p>
<h2 id="attach">How to make it a brooch, hair clip, ornament or wreath trim</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Use</th><th>What you need</th><th>How</th></tr></thead><tbody>
<tr><td>Brooch</td><td>Bar pin back, about 1 in</td><td>Sew the pin across the top half of the back disc (not the middle), so the flower doesn't tip forward on a coat.</td></tr>
<tr><td>Hair clip</td><td>Alligator or snap clip, a felt circle</td><td>Sew or glue the clip to a felt circle the size of the disc, then sew the felt to the back. Use a 2.5 to 3.5 in flower so it isn't heavy.</td></tr>
<tr><td>Tree ornament</td><td>Gold or green yarn</td><td>Chain 20 to 25, join the ends and sew them behind a petal tip, not the centre, so the flower hangs face out.</td></tr>
<tr><td>Wreath or garland</td><td>Yarn tail, or florist wire</td><td>Sew through the back disc onto the wreath cover, or twist a short wire through the disc and round the wreath frame.</td></tr>
<tr><td>Gift topper or napkin ring</td><td>Yarn ties, or a chain ring</td><td>Tie on with two long tails left on the disc, or sew the flower onto a ring of 20 to 25 sc for a napkin.</td></tr></tbody></table></div>
<h2 id="fix">Crochet poinsettia problems and fixes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Problem</th><th>Why</th><th>Fix</th></tr></thead><tbody>
<tr><td>Petals curl or twist</td><td>Uneven tension along the two sides of the chain</td><td>Work into the same loop of the chain on both sides, then pin flat and block with starch or stiffener.</td></tr>
<tr><td>Petals look round, not pointed</td><td>No point at the tip</td><td>Finish each petal with (sl st, ch 2, sl st) in the tip, and keep 1 or 2 short stitches at each end.</td></tr>
<tr><td>Petals flop forward</td><td>Soft yarn or big hook</td><td>Go down a hook size, use cotton or acrylic, and stiffen. Sew each petal to the disc at two points, not one.</td></tr>
<tr><td>Flower is too big</td><td>Tension looser than the writer's</td><td>Measure one petal against the writer's length; take off 1 or 2 chains, or use a smaller hook.</td></tr>
<tr><td>Gaps between the petals</td><td>Too few petals for the disc</td><td>Turn on the second layer, set in the gaps, or choose 6 petals instead of 5.</td></tr>
<tr><td>Centre looks flat</td><td>Loops too small or yellow too thin</td><td>Make chain-4 loops, or sew on 5 to 7 small yellow beads or French knots instead.</td></tr>
<tr><td>Brooch tips forward</td><td>Pin sewn in the middle</td><td>Move the pin to the upper half of the back so the weight hangs below it.</td></tr></tbody></table></div>
<h2>Ideas and variations</h2>
<ul><li><strong>White or pink poinsettia:</strong> poinsettias come in cream, pale pink and marbled colours, so try a white flower with a gold centre for a snowy tree.</li>
<li><strong>Poinsettia garland:</strong> choose Garland in the writer: it counts the flowers for your length and gives the chain cord to sew them on.</li>
<li><strong>Wreath trim:</strong> three flowers on a <a href="{href("crochet-wreath-pattern.html")}">crochet wreath</a> instead of the holly cluster.</li>
<li><strong>Gift topper:</strong> tie one onto a present with yarn, or onto a jar with one of our <a href="{href("christmas-crafts.html")}">printable gift tags</a>.</li>
<li><strong>With other ornaments:</strong> mix poinsettias with <a href="{href("crochet-snowflake-pattern.html")}">crochet snowflakes</a> and <a href="{href("crochet-christmas-ornament-pattern.html")}">baubles</a> on the tree.</li>
<li><strong>Tree skirt motif:</strong> sew a ring of flowers round the edge of a <a href="{href("crochet-tree-skirt-pattern.html")}">crochet tree skirt</a>.</li></ul>
<h2>How do you make crochet petals stiff?</h2>
<p>Pin the flower out flat on a towel or foam mat, brush or spray it with fabric stiffener (or a mix of white glue and water, or a strong sugar solution), and leave it to dry overnight. Starch spray gives a lighter hold. For ornaments that will be stored and reused, a stiffener holds up better than sugar, which can attract moisture. Our guide to <a href="{href("how-to-block-knitting-crochet.html")}">blocking crochet</a> shows how to pin pieces out.</p>
<h2 id="pets">A pet-safe poinsettia</h2>
<p>Real poinsettias are on the ASPCA's list of plants toxic to dogs, cats and horses: the milky sap irritates the mouth and stomach and can cause vomiting. The Pet Poison Helpline rates them only mildly toxic and says the danger is often exaggerated, but many people still keep them out of homes with pets. A crochet poinsettia gives you the Christmas red with no sap at all. Still keep pin backs, clips, beads and buttons away from pets and children under 3, and use a sewn-on yarn centre instead of beads on anything a small child might hold.</p>
<h2>Selling crochet poinsettias</h2>
<p>Poinsettias are quick, use scraps and look great on a Christmas fair table as brooches, clips and ornament sets of 3. Price your hours fairly with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>, and see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a> for more quick sellers. Making them as gifts? Check they'll be ready in time with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>.</p>
<p class="note">Pattern, writer and drawings are our own. A picot centre, a back disc and leaf-shaped petals worked on both sides of a chain are standard crochet flower methods; checked against free poinsettia patterns from Gathered, Desert Blossom Crafts, PlanetJune and AllFreeCrochet (29 Nov 2026). Gauge from the Craft Yarn Council crochet ranges. Petal length, size, yarn and time are estimates: tension changes them, so check one petal first.</p>
</div></div></section>'''
pn_faq = [
    ("How do you crochet an easy poinsettia?", "Make a yellow magic ring centre with 6 sc and tiny chain loops, a small red disc, and 5 or 6 separate petals: chain a length, then work sl st, sc, hdc, tall stitches, hdc, sc along the chain, 3 sc round the end and the same back along the other side. Sew the petals and some green leaves behind the centre."),
    ("How much yarn do you need for a crochet poinsettia?", "About 40 to 50 yards of worsted for a 5 in two-layer flower with 5 leaves (about two thirds of it red), by our estimates. A small one-layer flower in DK with 3 leaves takes about 15 yards, so they're a good scrap project."),
    ("How long does it take to crochet a poinsettia?", "About 1.5 to 2 hours for a 5 in two-layer flower once you know the stitches, including sewing it together, and 45 minutes to an hour for a small one-layer flower, by our estimates. The writer gives a time for your size."),
    ("How many petals does a crochet poinsettia have?", "Usually 5 or 6 red petals in one layer, or 10 to 12 in two layers with the inner ones a little shorter, plus 3 to 6 green leaves behind."),
    ("What size hook for a crochet poinsettia?", "A size or so smaller than the yarn label suggests: about 3.5 mm for sport, 4 mm for DK, 5 mm for worsted and 6 mm for chunky, so the petals are firm and lie flat."),
    ("How do you stop crochet petals curling?", "Keep your tension even along both sides of the chain, work into the same loops of the chain on each side, and block the flower flat with a little fabric stiffener or starch."),
    ("Are crochet poinsettias safe for pets?", "Yes, they have none of the irritant sap that makes real poinsettias mildly toxic to cats and dogs. Just keep small hard parts such as pin backs, clips, beads and buttons away from pets and young children, and use a yarn centre on anything they might chew."),
    ("How do you make a crochet poinsettia brooch?", "Make a small 2.5 to 3.5 in flower in sport or DK yarn, then sew a 1 in bar pin across the upper half of the back disc so the flower doesn't tip forward. A felt circle sewn over the back hides the stitches."),
    ("How do you attach a crochet poinsettia to a wreath?", "Sew through the back disc onto the wreath's crochet cover with a long yarn tail, or thread a short piece of florist wire through the disc and twist it round the wreath frame. Three flowers in a cluster look best."),
    ("Can I sell crochet poinsettias made from this pattern?", "Yes, you're welcome to sell flowers you make from it. Please don't share or sell the pattern itself as your own."),
]
SHOP_FOR["crochet-poinsettia-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-tags", "christmas-gift-planner-budget", "2027-crochet-knitting-planner"]
page("crochet-poinsettia-pattern.html", "Free Crochet Poinsettia Pattern (Easy, Any Size)",
     "Free easy crochet poinsettia pattern: a writer for any size and yarn, the petal drawn stitch by stitch, brooch, clip and wreath fixings, and fixes.",
     pn, pn_faq, "Crochet poinsettia pattern", app_name="Crochet poinsettia pattern writer")
