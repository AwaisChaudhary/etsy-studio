# ---------------- 4 Dec 2026 run 45: HOW TO DECREASE IN KNITTING + HOW TO READ KNITTING PATTERNS ----------------
# Executed from build.py after plan43.py (shares page(), top(), href(), e(), SHOP_FOR, ka_js from build.py; _svg12/_T12 from plan12;
# colours from plan13).
# Quality rules (DEMAND.md 30 Nov): 4 Dec page cap 3; run 44 built 1 (crochet-bow-pattern), so this run adds the last 2 of the day.
# Both are evergreen beginner gaps next to pages we already have (how-to-increase-knitting, how-to-read-crochet-patterns):
# AE1 'how to decrease in knitting k2tog ssk' (SERP 4 Dec: Gathered 'ssk, k2tog and more', Yarnspirations, Wikipedia, AllFreeKnitting
#   video, Nimble Needles x2, LoveCrafts k2tog x2, Love Life Yarn, Vogue Knitting decreasing, Handy Little Me, Good Knit Kisses,
#   Pacific Knit Co, Sarah Maker, Modern Daily Knitting, BHG). Every result explains one or two stitches; none picks the decrease
#   for the lean, side and number of stitches you need, and few show the matching purl-side decreases.
# AE2 'how to read a knitting pattern for beginners' (SERP 4 Dec: yarn.com, LoveCrafts, Make and Do Crew, Yarnspirations x2, Mary Maxim x2,
#   Gathered, AllFreeKnitting x2, Purl Soho, Handy Little Me, Sheep and Stitch, Ribblr, Knit and Note, Craft Yarn Council). All static
#   articles; none pulls YOUR size's numbers out of a '80 (88, 96, 104)' line or translates the line.
# Techniques are standard and described the same way by those publishers; chart symbols follow the Craft Yarn Council chart standard
# (blank = knit on RS, dot = purl on RS, O = yarn over, / = k2tog, \\ = ssk). Wording, drawings and tools are ours.

_KDB = "#5b6b94"


def _kd_svg(kind, label):
    """Two needles; the highlighted stitches show the decrease being worked."""
    mk = f"kda-{kind}"
    n_hi = {"k2tog": 2, "ssk": 2, "p2tog": 2, "k3tog": 3, "cdd": 3, "skpo": 2}.get(kind, 0)
    st = ""
    for i in range(5):  # left needle (right of picture); the first stitch is nearest the tip
        cx = 168 + i * 18
        col = _BERRY if i < n_hi else _KDB
        st += f'<path d="M{cx - 7} 58 Q{cx} 98 {cx + 7} 58" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
    for i in range(4):  # right needle
        cx = 30 + i * 18
        st += f'<path d="M{cx - 7} 58 Q{cx} 98 {cx + 7} 58" fill="none" stroke="{_KDB}" stroke-width="5" stroke-linecap="round"/>'
    needles = ('<rect x="10" y="52" width="104" height="10" rx="5" fill="#d7c39a" stroke="#1f2a44" stroke-width="1.5"/><path d="M114 52 l18 5 l-18 5z" fill="#d7c39a" stroke="#1f2a44" stroke-width="1.5"/>'
               '<rect x="150" y="52" width="110" height="10" rx="5" fill="#d7c39a" stroke="#1f2a44" stroke-width="1.5"/><path d="M150 52 l-18 5 l18 5z" fill="#d7c39a" stroke="#1f2a44" stroke-width="1.5"/>')
    fabric = "".join(f'<path d="M{x - 7} {y} l7 9 l7 -9" fill="none" stroke="#9aa6c4" stroke-width="3"/>' for x in range(30, 260, 18) if not 100 < x < 160 for y in (108, 122))
    T = 'font-size="12" fill="#1f2a44" font-family="Inter,sans-serif"'
    arrow = lambda d, dash="": f'<path d="{d}" fill="none" stroke="{_GOLD}" stroke-width="2.5"{dash} marker-end="url(#{mk})"/>'
    if kind == "k2tog":
        hi = arrow("M112 34 C140 30 170 40 184 60") + f'<text x="135" y="22" {T} text-anchor="middle">into 2 stitches at once, as if to knit</text>'
    elif kind == "ssk":
        hi = (arrow("M176 40 C150 24 110 26 96 48") + f'<text x="135" y="22" {T} text-anchor="middle">slip 1, slip 1 knitwise, then knit</text>'
              f'<text x="135" y="142" {T} text-anchor="middle">both together through the back loops</text>')
    elif kind == "p2tog":
        hi = (f'<path d="M150 66 C140 80 132 86 120 88" fill="none" stroke="{_TEAL}" stroke-width="3"/><text x="72" y="100" font-size="11" fill="{_TEAL}" font-family="Inter,sans-serif">yarn in front</text>'
              + arrow("M206 36 C196 40 186 46 178 60") + f'<text x="135" y="22" {T} text-anchor="middle">into 2 stitches at once, as if to purl</text>')
    elif kind == "k3tog":
        hi = arrow("M112 34 C150 28 186 38 202 60") + f'<text x="135" y="22" {T} text-anchor="middle">into 3 stitches at once, as if to knit</text>'
    elif kind == "cdd":
        hi = (arrow("M176 40 C150 24 110 26 96 48") + f'<text x="135" y="22" {T} text-anchor="middle">slip 2 together, knit 1,</text>'
              f'<text x="135" y="142" {T} text-anchor="middle">pass the 2 slipped stitches over</text>')
    elif kind == "skpo":
        hi = (arrow("M64 40 C80 20 100 24 104 50", ' stroke-dasharray="4 3"') + f'<text x="135" y="22" {T} text-anchor="middle">slip 1, knit 1, pass the slipped</text>'
              f'<text x="135" y="142" {T} text-anchor="middle">stitch over the knitted one</text>')
    else:
        hi = ""
    return (f'<svg viewBox="0 0 270 150" role="img" aria-label="{e(label)}"><defs><marker id="{mk}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="{_GOLD}"/></marker></defs>'
            f'<rect x="0" y="0" width="270" height="150" rx="10" fill="#f6f1e6"/>{fabric}{st}{needles}{hi}</svg>')


def _kd_lean():
    """Fabric close-up: a k2tog's top stitch lies to the right, an ssk's to the left; paired edge decreases follow the edge."""
    def v(x, y, c=_KDB, w=4):
        return f'<path d="M{x - 7} {y} l7 10 l7 -10" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    s = ""
    for row in range(6):  # a shaped panel narrowing towards the top: one stitch off each edge every second row
        y = 172 - row * 20
        lost = row // 2
        for c in range(lost, 12 - lost):
            s += v(30 + c * 20, y)
    # decrease rows: a RS row starts at the right edge of the picture (ssk) and ends at the left edge (k2tog)
    for row in (1, 3):
        y = 172 - row * 20
        lost = (row + 1) // 2
        xl = 30 + lost * 20
        xr = 30 + (11 - lost) * 20
        s += f'<path d="M{xl - 10} {y + 12} L{xl + 6} {y - 4}" stroke="{_BERRY}" stroke-width="5" stroke-linecap="round"/>'
        s += f'<path d="M{xr + 10} {y + 12} L{xr - 6} {y - 4}" stroke="{_BERRY}" stroke-width="5" stroke-linecap="round"/>'
    T = 'font-size="12" fill="#1f2a44" font-family="Inter,sans-serif"'
    s += (f'<text x="16" y="28" {T}>k2tog: leans right</text><text x="16" y="44" {T}>(end of a RS row)</text>'
          f'<text x="264" y="28" {T} text-anchor="end">ssk: leans left</text><text x="264" y="44" {T} text-anchor="end">(start of a RS row)</text>')
    return f'<svg viewBox="0 0 280 200" role="img" aria-label="Our drawing of a knitted piece narrowing towards the top, with a left-leaning ssk at the right edge and a right-leaning k2tog at the left edge on decrease rows"><rect width="280" height="200" rx="10" fill="#f6f1e6"/>{s}</svg>'


KD_METHODS = [
    ("k2tog", "Knit 2 together (k2tog)", "Put the right needle into two stitches as if to knit and knit them as one. Leans right. The easiest decrease."),
    ("ssk", "Slip, slip, knit (ssk)", "Slip two stitches knitwise one at a time, then knit them together through the back loops. Leans left; the mirror of k2tog."),
    ("skpo", "Slip 1, knit 1, pass over (skp or skpo)", "Slip a stitch, knit the next, then lift the slipped stitch over it. Leans left, like ssk; common in older and UK patterns."),
    ("p2tog", "Purl 2 together (p2tog)", "Purl two stitches as one. On a wrong-side row it looks like a k2tog from the front."),
    ("k3tog", "Knit 3 together (k3tog)", "Knit three stitches as one. Loses two stitches and leans right."),
    ("cdd", "Centred double decrease (s2kp, cdd)", "Slip two together knitwise, knit one, pass the two slipped stitches over. Loses two; the middle stitch stays straight on top."),
]
kd_cards = "".join(f'<figure class="gq-fig"><div>{_kd_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in KD_METHODS)
KD_TABLE = [("k2tog", "Knit 2 together", "1", "Right", "RS", "p2tog"), ("ssk", "Slip, slip, knit", "1", "Left", "RS", "ssp"),
            ("skp / skpo", "Slip 1, knit 1, pass slipped stitch over", "1", "Left", "RS", "ssp"), ("k2tog tbl", "Knit 2 together through back loops", "1", "Left (twisted)", "RS", "ssp"),
            ("p2tog", "Purl 2 together", "1", "Right (seen from the front)", "WS", "k2tog"), ("ssp", "Slip, slip, purl through back loops", "1", "Left (seen from the front)", "WS", "ssk"),
            ("k3tog", "Knit 3 together", "2", "Right", "RS", "p3tog"), ("sssk", "Slip, slip, slip, knit", "2", "Left", "RS", "sssp"),
            ("sk2p", "Slip 1, k2tog, pass slipped stitch over", "2", "Left", "RS", "-"), ("s2kp / cdd", "Slip 2 together, k1, pass 2 slipped over", "2", "None: centred", "RS", "-")]
kd_rows = "".join(f'<tr><td><strong>{e(a)}</strong></td><td>{e(n)}</td><td>{c}</td><td>{e(l)}</td><td>{s}</td><td>{e(m)}</td></tr>' for a, n, c, l, s, m in KD_TABLE)

kdp = top("How to decrease in knitting", "Every common way to lose a stitch, from k2tog and ssk to p2tog and the centred double decrease, drawn step by step, with a picker that tells you which decrease to use and how to pair them at the edges.", "How to decrease in knitting") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> the easiest decrease is <strong>knit 2 together (k2tog)</strong>: put the right needle into the next <em>two</em> stitches as if to knit and knit them as one. It leans to the right. Its mirror is <strong>slip, slip, knit (ssk)</strong>: slip two stitches knitwise one at a time, put the left needle into their fronts and knit them together through the back loops. It leans to the left. To shape both edges neatly, work <strong>k1, ssk</strong> at the start of a right-side row and <strong>k2tog, k1</strong> at the end. Each of these loses one stitch.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Which decrease should I use?</h3>
<div class="field"><span class="label" id="kd-n-l">How many stitches to lose here?</span><div class="seg" role="group" aria-labelledby="kd-n-l" id="kd-n"><button type="button" data-v="1" aria-pressed="true">1 stitch</button><button type="button" data-v="2" aria-pressed="false">2 stitches at once</button></div></div>
<div class="field"><span class="label" id="kd-lean-l">Which way should it lean?</span><div class="seg" role="group" aria-labelledby="kd-lean-l" id="kd-lean"><button type="button" data-v="pair" aria-pressed="true">A pair at both edges</button><button type="button" data-v="right" aria-pressed="false">Right</button><button type="button" data-v="left" aria-pressed="false">Left</button><button type="button" data-v="centre" aria-pressed="false">Straight up the middle</button></div></div>
<div class="field"><span class="label" id="kd-side-l">Which row is it on?</span><div class="seg" role="group" aria-labelledby="kd-side-l" id="kd-side"><button type="button" data-v="rs" aria-pressed="true">Right side (knit) row or a round</button><button type="button" data-v="ws" aria-pressed="false">Wrong side (purl) row</button></div></div>
<div class="field"><label for="kd-st">Stitch pattern</label><select id="kd-st"><option value="st">Stocking stitch (smooth knit side)</option><option value="gt">Garter stitch</option><option value="rib">Ribbing</option><option value="lace">Lace (with yarn overs)</option></select></div>
<p class="sub">Our suggestions follow how craft publishers usually teach decreases. Saved on this device only.</p>
</div><div class="result" aria-live="polite" id="kd-out" data-ev="{href("increase-decrease-calculator.html")}" data-sl="{href("sleeve-decrease-calculator.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>Knitting decreases at a glance</h2>
<p>A decrease turns two (or three) stitches into one. The stitch that ends up on top shows which way it <strong>leans</strong>, and that is the only real difference between most decreases. Right-leaning and left-leaning decreases come in mirror pairs, so you can make both sides of a hat crown, a V-neck or a sleeve look the same.</p>
<div class="gq-figs">{kd_cards}</div>
<div class="tbl"><table class="mt"><thead><tr><th>Abbreviation</th><th>What you do</th><th>Stitches lost</th><th>Leans</th><th>Worked on</th><th>Mirror or purl-side twin</th></tr></thead><tbody>{kd_rows}</tbody></table></div>
<h2 id="k2tog">How to knit 2 together (k2tog)</h2>
<ol><li>Knit to the two stitches the pattern says to decrease.</li>
<li>Put the right needle into the <strong>second stitch and then the first</strong> on the left needle at the same time, from left to right, front to back, as if to knit.</li>
<li>Wrap the yarn and pull one loop through both stitches, then slip both off the left needle. Two stitches have become one.</li></ol>
<p>The second stitch lies on top and points to the right. If it feels tight, push the two stitches nearer the tip of the left needle and keep your tension relaxed on the row before.</p>
<h2 id="ssk">How to slip, slip, knit (ssk)</h2>
<ol><li>Slip the first stitch from the left needle to the right <strong>knitwise</strong> (as if to knit), without knitting it.</li>
<li>Slip the next stitch knitwise as well. Slipping knitwise twists both stitches so they will lie flat.</li>
<li>Put the tip of the left needle into the <strong>front</strong> of both slipped stitches, from left to right, and knit them together through the back loops.</li></ol>
<p>The first stitch lies on top and points to the left. A common fix for an ssk that looks looser than its k2tog twin: slip the first stitch knitwise and the second <strong>purlwise</strong>, then knit them together through the back loops. Many knitters find it lies flatter.</p>
<h2 id="skpo">Slip 1, knit 1, pass over (skp or skpo)</h2>
<p>Slip the next stitch knitwise, knit the stitch after it, then use the left needle to lift the slipped stitch over the knitted one and off the needle, like a bind off. It leans left like ssk and looks a touch looser. Older patterns and UK patterns often use skpo (or "sl1, k1, psso") where a newer pattern would say ssk; you can usually swap one for the other.</p>
<h2 id="purl">Decreasing on the purl side: p2tog and ssp</h2>
<p><strong>P2tog:</strong> with the yarn in front, put the right needle into the first two stitches as if to purl and purl them together. From the right side it looks just like a k2tog, so it leans right. <strong>Ssp</strong> (slip, slip, purl) is its mirror: slip two stitches knitwise one at a time, slip them back to the left needle, then purl them together through the back loops by going in from the back, left to right. From the right side it looks like an ssk. Ssp is awkward at first; if a pattern lets you, move the decrease to a right-side row instead.</p>
<h2 id="double">Double decreases: k3tog, sssk and the centred double decrease</h2>
<p>A double decrease takes away two stitches in one go, so three stitches become one. <strong>K3tog</strong> knits three together and leans right. <strong>Sssk</strong> (slip three knitwise one at a time, then knit them together through the back loops) and <strong>sk2p</strong> (slip 1, k2tog, pass the slipped stitch over) lean left. The <strong>centred double decrease</strong>, written cdd, s2kp or sl2-k1-p2sso, doesn't lean at all:</p>
<ol><li>Slip the next <strong>two stitches together</strong> knitwise, as if you were going to k2tog them.</li>
<li>Knit the next stitch.</li>
<li>Lift both slipped stitches together over the knitted stitch and off the needle.</li></ol>
<p>The middle stitch sits on top in a straight column, which is why it is used for the points of chevron and lace patterns, mitred squares and the tip of a V-neck.</p>
<h2 id="edges">How to decrease at the edges (paired decreases)</h2>
<div class="gq-figs"><figure class="gq-fig" style="grid-column:1/-1;max-width:560px"><div>{_kd_lean()}<figcaption><strong>Decreases that follow the edge.</strong> Our drawing: on a right-side row the ssk at the start leans left and the k2tog at the end leans right, so both slant with the shaped edge.</figcaption></div></figure></div>
<p>For a neat shaped edge on a sweater armhole, raglan, sleeve or the top of a mitten, work the decreases one stitch in from each edge so the edge stitch stays straight for seaming or picking up stitches:</p>
<ul><li><strong>Right-side row:</strong> k1, ssk, knit to the last 3 stitches, k2tog, k1. Two stitches lost.</li>
<li><strong>Wrong-side row (if the pattern decreases every row):</strong> p1, p2tog, purl to the last 3 stitches, ssp, p1.</li></ul>
<p>Some patterns reverse the pair (k2tog at the start, ssk at the end) so the decreases lean against the edge and show as a feature line. Both are correct; follow your pattern, or pick the look you like on a swatch. For a raglan, the pair sits each side of a marker instead: knit to 3 stitches before the marker, k2tog, k1, slip marker, k1, ssk.</p>
<h2 id="evenly">How to decrease evenly across a row</h2>
<p>Divide the stitches you have by the number of decreases to find the spacing. With 90 stitches and 10 decreases, each section is 9 stitches, so work (k7, k2tog) 10 times: every k2tog uses the last 2 of its 9 stitches. If it doesn't divide exactly, spread the leftover stitches across the sections. Our <a href="{href("increase-decrease-calculator.html")}">increase and decrease evenly calculator</a> writes the row out for any numbers, and the <a href="{href("sleeve-decrease-calculator.html")}">sleeve decrease calculator</a> spaces decrease rows along a sleeve.</p>
<h2 id="crown">Decreasing a hat crown</h2>
<p>A knitted hat crown is decreases spaced evenly round after round. A typical crown on 80 stitches: place a marker every 10 stitches, then (knit to 2 stitches before the marker, k2tog) on every other round until about 6 stitches are left in each section, then on every round until 8 stitches remain; draw the yarn through them and pull tight. Because every decrease leans the same way, the crown gets a gentle swirl. Our <a href="{href("how-to-knit-a-hat.html")}">how to knit a hat</a> writer works out the crown for any size, and the <a href="{href("hat-size-chart.html")}">hat size chart</a> gives the cast on.</p>
<h2 id="rib">Decreasing in rib, garter and lace</h2>
<ul><li><strong>Garter stitch:</strong> the lean barely shows, so k2tog anywhere is fine for beginners.</li>
<li><strong>Ribbing:</strong> decrease so the next column still matches: k2tog two knit stitches to keep a knit column, or p2tog two purl stitches to narrow a purl column. In k2, p2 rib a common crown decrease is (k2, p2tog) all round, then (k2tog, p1) all round.</li>
<li><strong>Lace:</strong> every yarn over adds a stitch, so lace pairs each yarn over with a decrease to keep the count the same: yo, ssk or k2tog, yo. If your stitch count grows, a decrease has gone missing; count after each pattern row.</li></ul>
<h2>Common decrease problems</h2>
<ul><li><strong>A hole next to the decrease:</strong> usually a loose stitch before an ssk. Tug the yarn snug after the decrease, or try the slip-knitwise, slip-purlwise ssk.</li>
<li><strong>The ssk looks bigger than the k2tog:</strong> normal at first. The variation above helps, and blocking evens it out (see <a href="{href("how-to-block-knitting-crochet.html")}">how to block knitting</a>).</li>
<li><strong>Too many or too few stitches:</strong> a decrease was missed or doubled. Count after every decrease row and keep a <a href="{href("row-counter.html")}">row counter</a> going.</li>
<li><strong>A stitch dropped while slipping:</strong> catch it with a crochet hook, as in <a href="{href("how-to-fix-a-dropped-stitch.html")}">how to fix a dropped stitch</a>.</li>
<li><strong>Decreases lean the wrong way:</strong> check you slipped knitwise for ssk (purlwise slipping makes it twist) and that you read the pattern's abbreviation correctly in the <a href="{href("knitting-abbreviations.html")}">knitting abbreviations list</a>.</li></ul>
<p>Decreases are half of shaping; the other half is in <a href="{href("how-to-increase-knitting.html")}">how to increase in knitting</a>. New to knitting? Start with <a href="{href("how-to-knit-and-purl.html")}">how to knit and purl</a>, then see <a href="{href("how-to-read-knitting-patterns.html")}">how to read a knitting pattern</a> so the abbreviations make sense in context.</p>
<p class="note">These are standard knitting techniques, described the same way by established craft publishers and designers (Gathered, Yarnspirations, Vogue Knitting, LoveCrafts, Nimble Needles, Love Life Yarn, Handy Little Me; checked 4 Dec 2026). Our wording, diagrams and picker.</p>
</div></div></section>'''
kd_faq = [
    ("What is the easiest way to decrease in knitting?", "Knit 2 together (k2tog): put the right needle into the next two stitches as if to knit and knit them as one. It loses one stitch and leans to the right."),
    ("What is the difference between k2tog and ssk?", "They both lose one stitch but lean opposite ways. K2tog leans right; ssk (slip, slip, knit the two together through the back loops) leans left. Used as a pair, they make both edges of a piece look the same."),
    ("Is skpo the same as ssk?", "Nearly. Both lean left and lose one stitch. Skpo (slip 1, knit 1, pass the slipped stitch over) looks slightly looser, and you can usually use one in place of the other."),
    ("How do you decrease on a purl row?", "Purl 2 together (p2tog), which looks like a right-leaning k2tog from the front. For a left lean, use ssp: slip two knitwise, return them to the left needle and purl them together through the back loops."),
    ("How do you decrease 2 stitches at once in knitting?", "Use a double decrease: k3tog (leans right), sssk or sk2p (lean left), or the centred double decrease (slip 2 together knitwise, knit 1, pass the 2 slipped stitches over), which doesn't lean."),
    ("Where should I put decreases at the edge of my knitting?", "One stitch in from each edge keeps a straight edge stitch for seaming: on a right-side row, k1, ssk, knit to the last 3 stitches, k2tog, k1."),
    ("Why does my ssk leave a hole?", "Usually the stitch before it is loose. Snug the yarn after the decrease, or slip the first stitch knitwise and the second purlwise before knitting them together through the back loops."),
]
exec((ROOT / "rec82.py").read_text())  # 31 Dec run 82: ssk vs skpo vs k2tog tbl, shape rates + wedge toe drawing + stitch count checker, problems table, how-we-checked
SHOP_FOR["how-to-decrease-knitting.html"] = ["2027-crochet-knitting-planner", "yarn-stash-tracker", "crochet-knitting-pricing-calculator", "christmas-gift-tags"]
page("how-to-decrease-knitting.html", "How to Decrease in Knitting: K2tog, SSK, P2tog and More",
     "How to decrease in knitting: k2tog, ssk, skpo, p2tog, ssp, k3tog and the centred double decrease, with diagrams, a decrease picker and paired edges.",
     kdp, kd_faq, "How to decrease in knitting", app_name="Knitting decrease picker")


# ======== HOW TO READ A KNITTING PATTERN ========
def _rk_chart():
    """An 8-stitch, 6-row lace chart of our own, numbered the standard way."""
    rows = {1: "k o \\ k k / o k", 2: "k k k k k k k k", 3: "k k o \\ / o k k", 4: "k k k k k k k k", 5: "k p k k k k p k", 6: "k p k k k k p k"}
    # symbols listed left to right as drawn
    s, cell, x0, y0 = "", 26, 44, 20
    for r in range(1, 7):
        y = y0 + (6 - r) * cell
        for c, sym in enumerate(rows[r].split()):
            x = x0 + c * cell
            s += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fff" stroke="#1f2a44" stroke-width="1"/>'
            cx, cy = x + cell / 2, y + cell / 2
            if sym == "p": s += f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="#1f2a44"/>'
            elif sym == "o": s += f'<circle cx="{cx}" cy="{cy}" r="7" fill="none" stroke="{_BERRY}" stroke-width="2"/>'
            elif sym == "/": s += f'<path d="M{x + 6} {y + cell - 6} L{x + cell - 6} {y + 6}" stroke="{_TEAL}" stroke-width="2.6"/>'
            elif sym == "\\": s += f'<path d="M{x + 6} {y + 6} L{x + cell - 6} {y + cell - 6}" stroke="{_TEAL}" stroke-width="2.6"/>'
        T = 'font-size="12" fill="#1f2a44" font-family="Inter,sans-serif"'
        if r % 2: s += f'<text x="{x0 + 8 * cell + 8}" y="{y + 17}" {T}>{r}</text>'
        else: s += f'<text x="{x0 - 8}" y="{y + 17}" {T} text-anchor="end">{r}</text>'
    T = 'font-size="11" fill="#1f2a44" font-family="Inter,sans-serif"'
    for c in range(8):
        s += f'<text x="{x0 + c * cell + cell / 2}" y="{y0 + 6 * cell + 14}" {T} text-anchor="middle">{8 - c}</text>'
    s += (f'<path d="M296 {y0 + 5 * cell + 13} h16" stroke="{_GOLD}" stroke-width="2.5"/><path d="M294 {y0 + 5 * cell + 13} l8 -5 v10z" fill="{_GOLD}"/>'
          f'<text x="318" y="{y0 + 5 * cell + 17}" {T}>row 1 (RS): right to left</text>'
          f'<path d="M296 {y0 + 4 * cell + 13} h16" stroke="{_GOLD}" stroke-width="2.5"/><path d="M314 {y0 + 4 * cell + 13} l-8 -5 v10z" fill="{_GOLD}"/>'
          f'<text x="318" y="{y0 + 4 * cell + 17}" {T}>row 2 (WS): left to right</text>')
    key = [("", "knit on RS, purl on WS"), ("p", "purl on RS, knit on WS"), ("o", "yarn over"), ("/", "k2tog"), ("\\", "ssk")]
    for i, (sym, txt) in enumerate(key):
        kx, ky = 300, 18 + i * 22
        s += f'<rect x="{kx}" y="{ky}" width="16" height="16" fill="#fff" stroke="#1f2a44"/>'
        if sym == "p": s += f'<circle cx="{kx + 8}" cy="{ky + 8}" r="2.6" fill="#1f2a44"/>'
        elif sym == "o": s += f'<circle cx="{kx + 8}" cy="{ky + 8}" r="5" fill="none" stroke="{_BERRY}" stroke-width="1.8"/>'
        elif sym == "/": s += f'<path d="M{kx + 3} {ky + 13} L{kx + 13} {ky + 3}" stroke="{_TEAL}" stroke-width="2"/>'
        elif sym == "\\": s += f'<path d="M{kx + 3} {ky + 3} L{kx + 13} {ky + 13}" stroke="{_TEAL}" stroke-width="2"/>'
        s += f'<text x="{kx + 22}" y="{ky + 12}" {T}>{txt}</text>'
    return (f'<svg viewBox="0 0 460 200" role="img" aria-label="Our own 8-stitch, 6-row knitting chart with row numbers on the right for right-side rows and on the left for wrong-side rows, stitch numbers along the bottom, and a key: blank square knit, dot purl, circle yarn over, forward slash k2tog, back slash ssk">'
            f'<rect width="460" height="200" rx="10" fill="#f6f1e6"/>{s}</svg>')


RK_EX = [("Sizes", "Cast on 80 (88, 96, 104, 112) sts. Work in k2, p2 rib for 2 (2, 2.5, 2.5, 3) in, ending with a WS row."),
         ("Decrease row", "Dec row (RS): K1, ssk, k to last 3 sts, k2tog, k1. 2 sts dec'd. Rep dec row every 4th row 6 (7, 8, 8, 9) times more."),
         ("Repeat", "Row 1 (RS): K3, *p2, k2; rep from * to last st, k1."),
         ("Hat crown", "Rnd 1: *K6, k2tog; rep from * to end. 70 (77, 84) sts.")]
rk_ex = "".join(f'<button type="button" class="lock" data-ex="{e(t)}">{e(n)}</button>' for n, t in RK_EX)

rkp = top("How to read a knitting pattern", "What every part of a knitting pattern means, from the sizes in brackets and the repeats to 'at the same time' and charts, with a line reader that pulls out your size's numbers and translates the abbreviations.", "How to read a knitting pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> read the whole pattern once before you start. Check the <strong>finished measurements</strong> to choose your size, then knit a <strong>gauge swatch</strong> to match the stitches and rows per 4 in (10 cm). Numbers are given for the smallest size first, with the others <strong>in brackets</strong>: in "cast on 80 (88, 96) sts", the second size casts on 88. Highlight your size all the way through. A <strong>*</strong> marks the start of a repeat ("rep from *"), and brackets with "x times" repeat what's inside. Look up each abbreviation, such as <strong>k2tog</strong> or <strong>RS</strong>, in the pattern's key.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Knitting pattern line reader</h3>
<div class="field"><label for="rk-in">Paste a line from your pattern</label><textarea id="rk-in" rows="3">{e(RK_EX[0][1])}</textarea></div>
<div class="field"><label>Or try an example</label><div class="ka-ex rk-ex">{rk_ex}</div></div>
<div class="field"><label for="rk-size">My size is the</label><select id="rk-size"><option value="0" selected>1st size (the number outside the brackets)</option><option value="1">2nd size (first number in brackets)</option><option value="2">3rd size</option><option value="3">4th size</option><option value="4">5th size</option><option value="5">6th size</option><option value="6">7th size</option></select></div>
<p class="sub">It reads the usual "80 (88, 96)" style. Abbreviations come from our <a href="{href("knitting-abbreviations.html")}">knitting abbreviations list</a>. Nothing leaves your device.</p>
</div><div class="result" aria-live="polite" id="rk-out"><h3>Your size only</h3><p class="ka-line" id="rk-mine"></p><h3>In plain English</h3><p class="ka-line" id="rk-plain"></p><hr><h3>Abbreviations in this line</h3><ul class="ka-found" id="rk-found"></ul></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2 id="parts">The parts of a knitting pattern</h2>
<p>Most patterns, from a free dishcloth to a sweater, follow the same order. Knowing what each part is for saves most beginner mistakes:</p>
<ul><li><strong>Skill level:</strong> the Craft Yarn Council's scale runs Beginner, Easy, Intermediate and Experienced. Beginner and Easy patterns use knit, purl and simple shaping.</li>
<li><strong>Sizes and finished measurements:</strong> the size the <em>finished</em> piece measures, not your body. The difference is the ease. Our <a href="{href("sweater-size-calculator.html")}">sweater size calculator</a> picks a size from your chest and the ease you like.</li>
<li><strong>Materials:</strong> the yarn (weight, fibre, yards per ball and how many balls for each size), the needle size and type (straight, circular, double-pointed), and notions such as stitch markers, a cable needle or buttons. Swapping yarn? Use the <a href="{href("yarn-substitution-calculator.html")}">yarn substitution calculator</a> and match the <a href="{href("yarn-weights.html")}">yarn weight</a>.</li>
<li><strong>Gauge (UK: tension):</strong> for example "20 sts and 28 rows = 4 in (10 cm) in stockinette stitch, after blocking". If your swatch has more stitches, go up a needle size; fewer, go down. The <a href="{href("gauge-converter.html")}">gauge converter</a> shows how much a small difference changes the size.</li>
<li><strong>Abbreviations and special stitches:</strong> the key for this pattern. Most follow the standard list; anything unusual (a special cable or slipped stitch) is spelled out here.</li>
<li><strong>Notes:</strong> how the piece is built (flat or in the round, top down or bottom up), where the right side is, and tips. Read them; they often explain the line that confuses you later.</li>
<li><strong>Instructions:</strong> the rows or rounds, usually in sections (back, front, sleeves, or brim, body, crown).</li>
<li><strong>Schematic:</strong> a line drawing of each piece with its measurements in every size. It is the quickest way to check length and width before you start.</li>
<li><strong>Finishing:</strong> blocking, seaming, picking up stitches for bands, and weaving in ends.</li></ul>
<h2 id="sizes">Reading the sizes in brackets</h2>
<p>A pattern written for several sizes lists the smallest first and the rest in brackets: <em>"Cast on 80 (88, 96, 104) sts."</em> If you knit the third size, you cast on 96. The same order is used every time a number changes, all the way through. When only one number is given, it applies to every size. A "0" or "-" means that step doesn't apply to your size: skip it.</p>
<p>Before you start, go through a copy with a highlighter and mark your number in every line, or use the line reader above. Some knitters write their numbers in pencil at the margin. It is the single best habit for avoiding a wrong-size sweater.</p>
<h2 id="repeats">Stars, brackets and repeats</h2>
<ul><li><strong>* (asterisk):</strong> "*k2, p2; rep from * to end" means work k2, p2, and keep repeating it until the end of the row.</li>
<li><strong>"rep from * to last 2 sts, k2":</strong> repeat until 2 stitches are left, then knit them. The extra stitches balance the pattern at the edges.</li>
<li><strong>Brackets with a count:</strong> "(k1, p1) 3 times" means k1, p1, k1, p1, k1, p1. Some patterns use [square brackets] for this, and some use them for the sizes; the notes say which.</li>
<li><strong>** (double asterisk):</strong> marks a longer section to repeat, as in "rep from ** to ** once more".</li>
<li><strong>Multiple of stitches:</strong> "a multiple of 4 sts + 2" means the cast on must be divisible by 4, plus 2 for the edges (for example 42 or 82).</li></ul>
<h2 id="phrases">Phrases you'll meet in knitting patterns</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Phrase</th><th>What it means</th></tr></thead><tbody>
<tr><td><strong>Work even</strong> (or work straight)</td><td>Keep going in the stitch pattern with no increases or decreases.</td></tr>
<tr><td><strong>Ending with a WS row</strong></td><td>Stop after a wrong-side row, so the next row you work is a right-side row.</td></tr>
<tr><td><strong>Every other row / every alt row</strong></td><td>Do it on one row, not the next, then again: rows 1, 3, 5 and so on (usually right-side rows).</td></tr>
<tr><td><strong>Every 4th row 6 times</strong></td><td>Work the decrease or increase, then 3 plain rows, and repeat until you've done it 6 times.</td></tr>
<tr><td><strong>At the same time</strong></td><td>Two things happen together, for example neck shaping while you also shape the armhole. Read ahead and mark both on your row counter.</td></tr>
<tr><td><strong>As established</strong> (or keeping pattern correct)</td><td>Carry on the stitch pattern you set up, even when the stitch count changes at the edges.</td></tr>
<tr><td><strong>Reverse shaping</strong></td><td>Work the second side the mirror way: decreases that were at the start of a row go at the end.</td></tr>
<tr><td><strong>Place marker (pm), slip marker (sm), BOR</strong></td><td>Put a stitch marker on the needle; move it across when you reach it. BOR is the beginning of the round.</td></tr>
<tr><td><strong>X sts dec'd / inc'd</strong></td><td>A check: you should have that many fewer or more stitches after the row. The number after a row, such as "70 (77, 84) sts", is your stitch count.</td></tr>
<tr><td><strong>Knitwise / purlwise</strong></td><td>Put the needle in as if to knit or as if to purl, usually when slipping a stitch.</td></tr></tbody></table></div>
<p>Every abbreviation in these phrases is in the <a href="{href("knitting-abbreviations.html")}">knitting abbreviations list</a>. The two you'll meet in almost every shaped pattern, k2tog and ssk, are drawn step by step in <a href="{href("how-to-decrease-knitting.html")}">how to decrease in knitting</a>, and M1L and M1R in <a href="{href("how-to-increase-knitting.html")}">how to increase in knitting</a>.</p>
<h2 id="charts">How to read a knitting chart</h2>
<div class="gq-figs"><figure class="gq-fig" style="grid-column:1/-1"><div>{_rk_chart()}<figcaption><strong>A small lace chart of our own.</strong> Each square is one stitch, shown as it looks from the right side. Odd (right-side) rows are numbered on the right and read right to left; even (wrong-side) rows are numbered on the left and read left to right.</figcaption></div></figure></div>
<ul><li><strong>Start at the bottom right</strong> with row 1. Each square is one stitch and each line is one row, so the chart looks like the knitting itself.</li>
<li><strong>Flat knitting:</strong> right-side rows go right to left, wrong-side rows left to right. On a wrong-side row, a blank square (knit on the right side) is purled, and a dot (purl on the right side) is knitted.</li>
<li><strong>In the round:</strong> every round is a right-side round, so read every line right to left and work the symbols as shown.</li>
<li><strong>The key</strong> explains each symbol. The common ones follow the Craft Yarn Council standard: blank = knit, dot = purl, O = yarn over, / = k2tog, \\ = ssk. A grey "no stitch" square just keeps the grid lined up: skip it.</li>
<li><strong>A box or bold outline</strong> marks the repeat: work it across as many times as the stitches allow.</li></ul>
<p>In our chart, row 1 reads (right to left): k1, yo, ssk, k2, k2tog, yo, k1. Row 3: k2, yo, ssk, k2tog, yo, k2. Each yarn over adds a stitch and each decrease takes one away, so every row keeps its 8 stitches. Lay a ruler or sticky note above the row you're on so you don't drift up a line. For colourwork charts, each square is a colour instead of a stitch; the <a href="{href("cross-stitch-calculator.html")}">same grid idea</a> is used in cross stitch.</p>
<h2 id="tips">Tips for your first knitting pattern</h2>
<ul><li><strong>Choose an Easy pattern</strong> in worsted (medium) yarn with a smooth, light colour, so you can see the stitches: a <a href="{href("how-to-knit-a-dishcloth.html")}">dishcloth</a>, <a href="{href("how-to-knit-a-scarf.html")}">scarf</a> or <a href="{href("how-to-knit-a-hat.html")}">hat</a>.</li>
<li><strong>Knit the gauge swatch.</strong> It is boring, but a sweater 2 stitches per 4 in off can end up 4 in too big or small.</li>
<li><strong>Count your stitches</strong> whenever the pattern gives a stitch count, and fix mistakes there rather than 20 rows later (see <a href="{href("how-to-fix-a-dropped-stitch.html")}">how to fix a dropped stitch</a>).</li>
<li><strong>Track your rows.</strong> Tick each row on a printed copy, or use our free <a href="{href("row-counter.html")}">row counter</a>. "Every 4th row 6 times" is much easier with a counter.</li>
<li><strong>Use markers</strong> at the start of each repeat in a long row; when the count is off, you only check one section.</li>
<li><strong>Check for errata.</strong> Designers post corrections on their site or the pattern page. If a line truly makes no sense, look there before you rip back.</li>
<li><strong>UK patterns</strong> use slightly different words: cast off (bind off), tension (gauge), stocking stitch (stockinette), moss stitch (seed stitch) and yfwd or yrn (yarn over). The stitches are the same.</li></ul>
<p>Also crochet? The same ideas, with the US and UK stitch name trap, are in <a href="{href("how-to-read-crochet-patterns.html")}">how to read crochet patterns</a>.</p>
<p class="note">How patterns are laid out, the skill levels and the chart symbols follow the Craft Yarn Council standards; we checked the reading advice against beginner guides from Yarnspirations, LoveCrafts, Purl Soho, Gathered, Make and Do Crew, AllFreeKnitting and Sheep and Stitch (4 Dec 2026). Our wording, chart, examples and line reader.</p>
</div></div></section>'''
rk_faq = [
    ("How do you read the sizes in a knitting pattern?", "The smallest size comes first and the others follow in brackets in the same order every time. In 'cast on 80 (88, 96) sts' the first size casts on 80, the second 88 and the third 96. A single number applies to all sizes; 0 or - means skip that step for your size."),
    ("What does * mean in a knitting pattern?", "The asterisk marks the start of a repeat. '*K2, p2; rep from * to end' means knit 2, purl 2 and repeat that until the end of the row."),
    ("What does 'at the same time' mean in knitting?", "Two pieces of shaping happen together, such as decreasing for the neck while still shaping the armhole. Read the whole section first and track both on your row counter."),
    ("What does 'work even' mean in knitting?", "Keep working in the stitch pattern without any increases or decreases until you reach the length or row the pattern gives."),
    ("Do you read knitting charts from right to left?", "Right-side rows, yes. Start at the bottom right. On flat knitting, wrong-side rows are read left to right; in the round, every round is read right to left."),
    ("What does 'ending with a WS row' mean?", "Finish on a wrong-side row, so the next row you knit is a right-side row."),
    ("What does 'multiple of 4 plus 2' mean?", "The number of stitches must be divisible by 4, with 2 extra stitches added: for example 42, 82 or 102 stitches."),
]
exec((ROOT / "rec61.py").read_text())  # 28 Dec run 61: sizes/ease/schematic, shaping planner, stuck table
SHOP_FOR["how-to-read-knitting-patterns.html"] = ["2027-crochet-knitting-planner", "yarn-stash-tracker", "crochet-knitting-pricing-calculator", "christmas-gift-tags"]
page("how-to-read-knitting-patterns.html", "How to Read a Knitting Pattern (Sizes, Repeats, Charts)",
     "How to read a knitting pattern: pick your size with ease and the schematic, sizes in brackets, repeats, 'every 4th row' shaping and charts, with free tools.",
     rkp, rk_faq, "How to read a knitting pattern", scripts=f"<script>window.KA={ka_js};</script>", app_name="Knitting pattern line reader")
