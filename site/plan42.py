# ---------------- 3 Dec 2026 run 42: CROCHET BLANKET BORDER (how many stitches per side, corners, rounds, yarn; 3 finishing edges) ----------------
# Executed from build.py after plan41.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27 from plan27).
# Quality rules (DEMAND.md 30 Nov): the run's only NEW page (3rd and last new page on 3 Dec); the rest improves existing pages.
# Demand: AB1 'how to crochet a border on a blanket easy' (SERP 3 Dec: Make and Do Crew crochet borders x2, B.Hooked '5 easy borders',
# EasyCrochet '14 quick borders', AllFreeCrochetAfghanPatterns how-to, Heart Hook Home 'how to add a border', Love Life Yarn ribbed border +
# 'perfect borders', Christa Co Design 'border that works for any afghan', FaveCrafts sc border for beginners, eHow corner + dc border,
# Ravelry easy borders x2) and 'crochet border how many sc per row end / corners' (Heart Hook Home, Love Life Yarn, Crochet Spot
# 'crochet evenly around', Crochet Crowd mixing borders, FaveCrafts sc border on treble rows).
# All are photo tutorials or listicles; none counts the stitches for YOUR blanket or fits the repeat of a shell/picot edge to the side.
# Gauges: Craft Yarn Council single crochet ranges per weight (midpoints). Row heights, yarn per sq in and speed are our estimates
# (same model as the granny square / blanket calculators: ~0.85 yd per sq in of solid worsted crochet border).
# JS in assets/app.js (bbd-*).

_BB_SPI = {2: 18 / 4, 3: 15 / 4, 4: 13 / 4, 5: 10 / 4, 6: 7.5 / 4}
_BB_WF = {2: 1.35, 3: 1.18, 4: 1.0, 5: 0.72, 6: 0.52}


def _bb_est(W_in, L_in, rounds=5, w=4):
    """Yarn (yd) and border width (in) for rounds of sc on a blanket: same model as app.js bbd-*."""
    spi, h = _BB_SPI[w], 0.9 / _BB_SPI[w]
    yd, depth = 0, 0
    for _ in range(rounds):
        per = 2 * (W_in + L_in) + 8 * (depth + h / 2)
        yd += per * h * 0.85 * _BB_WF[w]
        depth += h
    return yd, depth


_BB_SIZES = [("Baby", 30, 36), ("Stroller", 30, 40), ("Lapghan", 36, 48), ("Throw", 50, 60), ("Twin", 66, 90), ("Queen", 90, 90)]


def _bb_row(n, W, L):
    y3, d3 = _bb_est(W, L, 3)
    y6, d6 = _bb_est(W, L, 6)
    sW, sL = int(W * _BB_SPI[4] + 0.5), int(L * _BB_SPI[4] + 0.5)
    return (f'<tr><td><strong>{n}</strong><br><span class="muted">{W} x {L} in</span></td><td>{sW}</td><td>{sL}</td><td>{2 * sW + 2 * sL + 12}</td>'
            f'<td>{round(y3 * 0.9 / 5) * 5:.0f} to {round(y3 * 1.15 / 5) * 5:.0f} yd<br><span class="muted">about {d3:.1f} in wide</span></td>'
            f'<td>{round(y6 * 0.9 / 5) * 5:.0f} to {round(y6 * 1.15 / 5) * 5:.0f} yd<br><span class="muted">about {d6:.1f} in wide</span></td></tr>')


bb_rows = "".join(_bb_row(*x) for x in _BB_SIZES)

_BBY, _BBY2 = "#e7d3a8", "#b9a274"


def _bb_svg(step, label):
    if step == 1:
        s = (f'<rect x="40" y="90" width="200" height="80" fill="{_BBY}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M42 {104 + i * 16} h196" stroke="{_BBY2}" stroke-width="2"/>' for i in range(5))
             + "".join(f'<path d="M{48 + i * 16} 90 q6 -16 12 0" fill="none" stroke="{_TEAL}" stroke-width="3"/>' for i in range(12))
             + f'<text x="140" y="50" {_T12} text-anchor="middle">top and bottom edges:</text><text x="140" y="66" {_T12} text-anchor="middle">1 sc in each stitch</text>')
    elif step == 2:
        s = (f'<rect x="120" y="20" width="120" height="166" fill="{_BBY}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M122 {20 + (i + 1) * 30} h116" stroke="{_BBY2}" stroke-width="2"/>' for i in range(5))
             + "".join(f'<path d="M120 {28 + i * 15} q-14 4 0 8" fill="none" stroke="{_TEAL}" stroke-width="3"/>' for i in range(11))
             + f'<text x="20" y="80" {_T12}>dc rows:</text><text x="20" y="96" {_T12}>2 sc in</text><text x="20" y="112" {_T12}>each row</text><text x="20" y="128" {_T12}>end</text>')
    elif step == 3:
        s = (f'<rect x="40" y="60" width="180" height="130" fill="{_BBY}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M{72 + i * 16} 60 q6 -14 12 0" fill="none" stroke="{_TEAL}" stroke-width="3"/>' for i in range(8))
             + "".join(f'<path d="M220 {80 + i * 16} q14 6 0 12" fill="none" stroke="{_TEAL}" stroke-width="3"/>' for i in range(6))
             + f'<path d="M212 58 l20 -22 M220 60 l26 -6 M222 68 l22 12" stroke="{_BERRY}" stroke-width="4" stroke-linecap="round"/>'
             + f'<circle cx="218" cy="62" r="5" fill="{_GOLD}" stroke="{_INK}"/><text x="40" y="36" {_T12}>3 sc in the corner stitch</text>')
    elif step == 4:
        s = (f'<rect x="20" y="110" width="240" height="50" fill="{_BBY}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M{24 + i * 10} 110 q4 -10 8 0" fill="none" stroke="{_TEAL}" stroke-width="2"/>' for i in range(24))
             + "".join(f'<g><path d="M{40 + i * 100} 96 v18" stroke="{_BERRY}" stroke-width="3"/><circle cx="{40 + i * 100}" cy="92" r="6" fill="{_BERRY}"/></g>' for i in range(3))
             + f'<path d="M40 176 h100" stroke="{_GOLD}" stroke-width="3"/><text x="90" y="192" {_T12} text-anchor="middle">10 in = same count</text>'
             + f'<text x="140" y="52" {_T12} text-anchor="middle">markers every 10 in (25 cm)</text><text x="140" y="68" {_T12} text-anchor="middle">keep the sides even</text>')
    elif step == 5:
        s = (f'<rect x="30" y="40" width="220" height="150" fill="{_TEAL}" stroke="{_INK}" stroke-width="2"/>'
             f'<rect x="42" y="52" width="196" height="138" fill="{_BERRY}"/>'
             f'<rect x="54" y="64" width="172" height="126" fill="{_GOLD}"/>'
             f'<rect x="66" y="76" width="148" height="114" fill="{_BBY}" stroke="{_INK}" stroke-width="1.5"/>'
             + "".join(f'<path d="M68 {92 + i * 16} h144" stroke="{_BBY2}" stroke-width="2"/>' for i in range(6))
             + f'<text x="140" y="26" {_T12} text-anchor="middle">each round adds a band all round</text>')
    else:
        s = (f'<rect x="20" y="46" width="240" height="24" fill="{_BBY}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<circle cx="{38 + i * 34}" cy="38" r="7" fill="none" stroke="{_TEAL}" stroke-width="3"/>' for i in range(7))
             + f'<text x="140" y="20" {_T12} text-anchor="middle">picot</text>'
             + f'<rect x="20" y="110" width="240" height="20" fill="{_BBY}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M{26 + i * 16} 110 c4 -14 14 -14 14 0" fill="none" stroke="{_GOLD}" stroke-width="4"/>' for i in range(15))
             + f'<text x="140" y="92" {_T12} text-anchor="middle">crab stitch</text>'
             + f'<rect x="20" y="176" width="240" height="18" fill="{_BBY}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M{24 + i * 58} 176 q29 -40 58 0" fill="{_BERRY}" fill-opacity=".2" stroke="{_BERRY}" stroke-width="3"/>' for i in range(4))
             + f'<text x="140" y="150" {_T12} text-anchor="middle">shell</text>')
    return _svg12(s, label)


BB_STEPS = [(1, "1. Top and bottom", "Join the yarn in a corner. Along the top, work 1 single crochet in each stitch. Along the bottom, work 1 in each foundation chain (or in the gap under each stitch)."),
            (2, "2. Down the sides", "The sides are row ends, so the count depends on the stitch: about 1 sc per sc row, 3 sc per 2 hdc rows, 2 sc per dc row. The writer gives your number."),
            (3, "3. Turn the corners", "Work 3 sc in each corner stitch. On every later round, work the 3 stitches into the middle stitch of the corner group, so the corner stays square."),
            (4, "4. Keep it even", "Place a marker every 10 in (25 cm) along each side and work the same number of stitches between every pair. Count, then join with a slip stitch."),
            (5, "5. Plain rounds", "Work as many rounds of sc, hdc or dc as you like, 3 stitches (or a corner group) at each corner. Every side grows by 2 to 4 stitches a round."),
            (6, "6. A finishing edge", "End with a crab stitch, picot or shell round if you like. The writer sets the first-round count so the repeat fits every side exactly.")]

def _bb_rib_svg():
    """Own drawing: 1x1 post stitch rib, front posts raised (teal), back posts sunk (berry), with a corner."""
    s = f'<rect x="20" y="150" width="240" height="40" fill="{_BBY}" stroke="{_INK}" stroke-width="2"/>'
    s += "".join(f'<path d="M22 {160 + i * 10} h236" stroke="{_BBY2}" stroke-width="2"/>' for i in range(3))
    for r in range(3):
        y = 116 - r * 34
        for i in range(12):
            x = 26 + i * 19
            if i % 2 == 0:
                s += f'<rect x="{x}" y="{y}" width="14" height="32" rx="6" fill="{_TEAL}" stroke="{_INK}" stroke-width="1.5"/><path d="M{x + 7} {y + 4} v24" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>'
            else:
                s += f'<rect x="{x + 2}" y="{y + 3}" width="10" height="27" rx="4" fill="{_BERRY}" fill-opacity=".55" stroke="{_INK}" stroke-width="1"/>'
    s += f'<text x="140" y="24" {_T12} text-anchor="middle">front post (raised) + back post (sunk)</text>'
    return _svg12(s, "Ribbed crochet border: front post double crochet and back post double crochet alternating, so the ribs stack in columns")


bbd = top("Crochet blanket border: how many stitches, corners and yarn", "How to crochet a border on any blanket: how many stitches to put along each side, what to do at the corners, and how much yarn a border takes. Type your blanket's size and the writer counts every round, with a shell, picot or crab stitch edge that fits.", "Crochet blanket border") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet a border on a blanket, join the yarn in a corner and work <strong>1 single crochet in each stitch</strong> along the top and bottom, about <strong>1 sc per row end</strong> on single crochet sides (<strong>2 per row end on double crochet</strong>, 3 per 2 rows on half double), and <strong>3 sc in each corner</strong>. Join with a slip stitch, then work more rounds the same way, putting 3 stitches in the middle stitch of each corner. A 50 x 60 in throw in worsted yarn takes about 728 single crochet in the first round and roughly 140 to 180 yards for 3 rounds (our estimate).</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Blanket border writer</h3>
<div class="row2"><div class="field"><label for="bbd-w">Blanket width</label><input type="number" id="bbd-w" value="50" min="4" max="140" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="bbd-l">Blanket length</label><input type="number" id="bbd-l" value="60" min="4" max="140" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="bbd-u">Measured in</label><select id="bbd-u"><option value="in" selected>Inches</option><option value="cm">Centimetres</option></select></div>
<div class="field"><label for="bbd-y">Border yarn</label><select id="bbd-y"><option value="2">Sport / fine (2)</option><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky / bulky (5)</option><option value="6">Super bulky (6)</option></select></div></div>
<div class="row2"><div class="field"><label for="bbd-b">Blanket body stitch</label><select id="bbd-b"><option value="sc">Single crochet rows</option><option value="hdc">Half double crochet rows</option><option value="dc" selected>Double crochet rows</option><option value="tr">Treble rows</option><option value="o">Granny squares, C2C, knitted or other</option></select></div>
<div class="field"><label for="bbd-t">Terms</label><select id="bbd-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
<div class="row2"><div class="field"><label for="bbd-n">Stitches across the top (optional)</label><input type="number" id="bbd-n" placeholder="leave blank to work it out" min="4" max="1000" step="1" inputmode="numeric"></div>
<div class="field"><label for="bbd-r">Rows in the blanket (optional)</label><input type="number" id="bbd-r" placeholder="leave blank to work it out" min="2" max="1000" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="bbd-s">Border stitch</label><select id="bbd-s"><option value="sc" selected>Single crochet (neat, firm)</option><option value="hdc">Half double crochet (quicker, soft)</option><option value="dc">Double crochet (quickest, lacy corners)</option></select></div>
<div class="field"><label for="bbd-k">Rounds</label><select id="bbd-k">{"".join(f'<option value="{i}"{" selected" if i == 3 else ""}>{i}</option>' for i in range(1, 13))}</select></div></div>
<div class="row2"><div class="field"><label for="bbd-f">Finishing edge</label><select id="bbd-f"><option value="none" selected>None (plain rounds)</option><option value="crab">Crab stitch (reverse sc): a corded edge</option><option value="picot">Picot: little bumps</option><option value="shell">Shell / scallop</option></select></div>
<div class="field"><label for="bbd-g">Your border gauge: sc per 4 in (optional)</label><input type="number" id="bbd-g" placeholder="leave blank for a typical gauge" min="4" max="30" step="0.5" inputmode="decimal"></div></div>
</div><div class="result" aria-live="polite" id="bbd-out" data-rc="{href("row-counter.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a border on a blanket, step by step</h2>
<div class="gq-figs">{_cards27(_bb_svg, BB_STEPS)}</div>
<h2 id="row-ends">How many stitches along the side of a blanket?</h2>
<p>This is where most borders go wrong. Along the top and bottom you have stitches, so you simply work one stitch into each one. The sides are made of row ends, and a row of double crochet is about twice as tall as a single crochet stitch is wide. Put one stitch in each double crochet row end and the side pulls in; put three and it ripples. These are the usual starting points for a single crochet first round:</p>
<div class="tbl"><table class="mt"><thead><tr><th>Blanket made in</th><th>Single crochet per row end</th><th>Example: 40 rows</th></tr></thead><tbody>
<tr><td>Single crochet (UK double crochet)</td><td>1 in each row end</td><td>40 sc</td></tr>
<tr><td>Half double crochet (UK half treble)</td><td>3 in every 2 row ends (1, then 2)</td><td>60 sc</td></tr>
<tr><td>Double crochet (UK treble)</td><td>2 in each row end</td><td>80 sc</td></tr>
<tr><td>Treble (UK double treble)</td><td>5 in every 2 row ends (2, then 3)</td><td>100 sc</td></tr>
<tr><td>Granny squares, C2C, knitting</td><td>Go by length: about 3.25 sc per inch in worsted</td><td>measure</td></tr></tbody></table></div>
<p>These ratios assume the blanket and the border are the same yarn and hook. Tension varies, so check after the first side: lay the blanket flat. If the edge waves, you have too many stitches; if it pulls in or the corner curls up, too few. The writer also works the count out from the length and a typical gauge, which is the safer number for granny square, corner to corner and knitted blankets.</p>
<h2 id="corners">How to crochet border corners</h2>
<p>A flat corner needs extra stitches, because the outside edge of each round is longer than the one before. The standard way is <strong>3 single crochet (or 3 half double) in the corner stitch</strong>. On the next round, the middle of those three is the new corner stitch: work 3 into it again. Each side then grows by 2 stitches a round and the corners stay square. For double crochet rounds, work <strong>(2 dc, ch 2, 2 dc)</strong> into the corner, then into the chain-2 space on later rounds. A stitch marker in each corner stitch saves a lot of counting.</p>
<h2 id="yarn">How much yarn for a crochet blanket border?</h2>
<p>A border takes more yarn than people expect, because every round goes all the way around the blanket and gets a little longer each time. These estimates are for single crochet rounds in worsted (medium, 4) yarn, with the first round worked to a typical gauge of 13 sc per 4 in:</p>
<div class="tbl"><table class="mt"><thead><tr><th>Blanket</th><th>Sc across top</th><th>Sc down each side</th><th>Round 1 total</th><th>3 rounds</th><th>6 rounds</th></tr></thead><tbody>{bb_rows}</tbody></table></div>
<p>Yarn amounts are our estimates for a firm single crochet; buy an extra skein in the same dye lot, especially for a contrast colour. Half double crochet uses a little less per inch of border and double crochet less again, but they grow faster. Change the yarn weight and stitch in the writer for your own figure. Sizes match our <a href="{href("blanket-size-calculator.html")}">blanket size chart</a>.</p>
<h2 id="ribbed">How to crochet a ribbed border (front post and back post)</h2>
<div class="gq-figs">{_bb_rib_svg()}</div>
<p>A ribbed border looks like the cuff of a knitted jumper: raised columns alternating with sunken ones. It is made with post stitches, which you work around the stem (the post) of the stitch below instead of into its top loops. It's thicker and stretchier than single crochet, and it hides a slightly wobbly edge well, which is why it's popular on modern throws and baby blankets.</p>
<ol><li><strong>Round 1, a base:</strong> work a round of double crochet (or single crochet) all around, using the stitch counts in the writer above, with <strong>(2 dc, ch 2, 2 dc)</strong> in each corner. Aim for an even number of stitches on each side, so the ribs match at both ends.</li>
<li><strong>Front post double crochet (fpdc):</strong> yarn over, push the hook from the front to the back around the post of the next stitch and out to the front again, then finish it like a normal double crochet. The stitch sits on the front.</li>
<li><strong>Back post double crochet (bpdc):</strong> yarn over, push the hook from the back around the post and out to the back again, then finish it as a double crochet. The stitch sinks behind.</li>
<li><strong>Round 2:</strong> chain 2 (it doesn't count as a stitch), then work fpdc and bpdc alternately along each side. In each corner chain space, work <strong>(2 dc, ch 2, 2 dc)</strong> as before.</li>
<li><strong>Every later round:</strong> work the stitches as they look: fpdc around each raised post and bpdc around each sunken one. Carry on the alternation through the new corner stitches. Join each round with a slip stitch to the top of the first stitch.</li></ol>
<p>Three to five rounds give a band of roughly 2 to 3 in in worsted yarn. Post stitches eat yarn, because each one wraps around a stitch: allow about a third more yarn than the writer shows for the same number of plain double crochet rounds (our estimate). If the ribbed band flares, go down a hook size for the rib rounds; if the blanket starts to cup, your base round is short of stitches.</p>
<h2 id="styles">Which border should I choose?</h2>
<ul><li><strong>Single crochet:</strong> the classic. It hides uneven edges, stops stretching and suits any blanket. One to three rounds is enough for a neat frame.</li>
<li><strong>Half double crochet:</strong> softer and quicker, good for a wider band of colour on a baby blanket.</li>
<li><strong>Double crochet:</strong> the quickest way to add width, but looser. Start with one round of single crochet so the edge is even.</li>
<li><strong>Ribbed (post stitch):</strong> alternating front and back post double crochet: thick, stretchy and modern. See <a href="#ribbed">the ribbed border steps</a> above.</li>
<li><strong>Crab stitch:</strong> single crochet worked backwards, left to right (right-handed). It gives a firm, twisted, rope-like edge that doesn't stretch. Great on blankets that get dragged around.</li>
<li><strong>Picot:</strong> tiny chain loops along the edge: pretty on baby blankets and shawls, and very quick.</li>
<li><strong>Shell:</strong> a scallop edge of 5 double crochet fans. It needs a particular stitch count on each side, which is why the writer adjusts the first round for you.</li></ul>
<h2 id="wavy">Why is my blanket border wavy (or pulling in)?</h2>
<p>A wavy or ruffled border has too many stitches; a border that pulls in, makes the blanket cup or curls the corners has too few. Count the stitches between two markers 10 in apart: they should match the gauge (about 32 sc in 10 in of worsted). Also check that you haven't been adding stitches at the corners twice, or skipping the corner stitch altogether. Blocking helps a border lie flat, but it can't fix a count that is far out: see <a href="{href("how-to-block-knitting-crochet.html")}">how to block crochet</a> for the gentle fixes.</p>
<h2>Tips for a neat border</h2>
<ul><li>Work the first round with the right side facing and in the same colour as the edge of the blanket: it fills gaps and makes the colour change on round 2 crisp. See <a href="{href("how-to-change-colors-in-crochet.html")}">how to change colours in crochet</a>.</li>
<li>Start a round a few stitches away from a corner, not in it, so the join doesn't land on the corner.</li>
<li>Weave in the blanket's loose ends before the border, and the border's ends into the border itself (<a href="{href("how-to-weave-in-ends.html")}">how to weave in ends</a>).</li>
<li>On a granny square blanket, work into each stitch and each chain space along the squares, and 1 stitch into each join.</li>
<li>Keep a note of the count for each side. Our <a href="{href("row-counter.html")}">row counter</a> keeps track of rounds.</li></ul>
<p>Still making the blanket? See <a href="{href("how-to-crochet-a-blanket.html")}">how to crochet a blanket</a> (with a pattern writer for any size), the <a href="{href("granny-square-blanket-calculator.html")}">granny square blanket calculator</a> or the <a href="{href("c2c-blanket-calculator.html")}">C2C blanket calculator</a>. Selling it? Count the border yarn and hours in <a href="{href("how-to-price-a-crochet-blanket.html")}">how to price a crochet blanket</a>.</p>
<p class="note">Writer, steps and drawings are our own. Border methods (stitches per row end, 3 sc corners, (2 dc, ch 2, 2 dc) corners, crab stitch, picot and shell edges) checked against Make and Do Crew, Heart Hook Home, Love Life Yarn, Crochet Spot, B.Hooked, EasyCrochet and AllFreeCrochetAfghanPatterns (3 Dec 2026); ribbed post stitch border checked against Love Life Yarn, Daisy Farm Crafts, Winding Road Crochet, Heart Hook Home and Dummies (3 Dec 2026). Gauges are midpoints of the Craft Yarn Council single crochet ranges for each yarn weight. Stitch counts are a starting point; yarn, border width and time are our estimates.</p>
</div></div></section>'''
bbd_faq = [
    ("How do you crochet a simple border on a blanket?", "Join the yarn in a corner, work 1 single crochet in each stitch along the top and bottom, work evenly along the row ends on the sides, and put 3 single crochet in each corner. Join with a slip stitch. Repeat for more rounds, working 3 sc into the middle stitch of each corner."),
    ("How many single crochet do you put on the side of a blanket?", "About 1 sc per row end on single crochet rows, 3 sc per 2 rows of half double crochet, 2 sc per row of double crochet and 5 per 2 rows of treble. For granny squares, C2C or knitting, go by length: about 3.25 sc per inch in worsted yarn."),
    ("How many stitches go in the corner of a crochet border?", "3 stitches in the corner stitch for single and half double crochet rounds. For double crochet rounds, work (2 dc, ch 2, 2 dc) into the corner. On later rounds, work into the middle stitch or the chain space of the corner."),
    ("How much yarn do I need for a crochet blanket border?", "For 3 rounds of single crochet in worsted yarn, roughly 85 to 110 yards on a 30 x 36 in baby blanket and 140 to 180 yards on a 50 x 60 in throw, by our estimates. Six rounds take a little over twice that."),
    ("Why is my crochet border wavy?", "Too many stitches. Count the stitches between markers 10 in apart and compare them with your gauge, and check you aren't adding extra stitches near the corners. If the border pulls in or cups instead, you have too few."),
    ("Should a blanket border be the same hook size?", "Usually the same hook as the blanket, or a half size smaller for a firmer edge that doesn't flare. Go a size smaller if your border ripples even with the right stitch count."),
    ("How do you crochet a ribbed border on a blanket?", "Work a base round of double crochet with (2 dc, ch 2, 2 dc) in each corner. On the next rounds, alternate front post and back post double crochet along each side, keeping (2 dc, ch 2, 2 dc) in the corners, and work each stitch as it looks: front post over raised posts, back post over sunken ones."),
    ("Does a ribbed crochet border use more yarn?", "Yes. Post stitches wrap around the stitch below, so allow about a third more yarn than plain double crochet rounds of the same width (our estimate)."),
    ("What is the easiest border for a crochet blanket?", "Single crochet rounds with 3 sc in each corner. They hide uneven edges and work on any blanket. Finish with a round of crab stitch for a firm, corded look."),
]
exec((ROOT / "rec85.py").read_text())  # 31 Dec run 85: even-count method + side splitter, knitted blanket border, more borders, problems table, how-we-checked
SHOP_FOR["crochet-blanket-border.html"] = ["crochet-knitting-pricing-calculator", "2027-crochet-knitting-planner", "yarn-stash-tracker", "christmas-gift-planner-budget"]
page("crochet-blanket-border.html", "Crochet Blanket Border: Stitches per Side, Corners and Yarn",
     "How to crochet a border on any blanket: a writer counts stitches for each side and corner, every round, and the yarn, with shell, picot or crab stitch edges.",
     bbd, bbd_faq, "Crochet blanket border", app_name="Crochet blanket border writer")
