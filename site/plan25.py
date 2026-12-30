# ---------------- 29 Nov 2026 run 25: HOW TO CROCHET A COWL + HOW TO FINISH A CROSS STITCH ORNAMENT + JUNK JOURNAL FROM AN OLD BOOK ----------------
# Executed from build.py after plan24.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _m).
# Demand evidence in DEMAND.md (RADAR 29 Nov run 25). Patterns, drawings and wording our own. JS in assets/app.js (ccw-*, cso-*, jjb-*).


# ======== HOW TO CROCHET A COWL (joined rounds, or ribbed sideways and seamed) ========
# Demand: AD4/AC5 'how to crochet a cowl for beginners' (SERP 29 Nov: Crochet Crowd x2, Sigoni Macaroni, EasyCrochet 1 hour + chunky,
# Fynes Designs 1 hour, Kirsten Holloway, crochet-kingdom, AOL bobble cowl, Ravelry x8 listings; fixed patterns only, no size writer).
# Gauge = CYC crochet ranges (mid values); sizes = the knit cowl size chart (typical beginner pattern sizes).

def _ccw_svg(step, label):
    P, W = "#f2c8d8", "#fbfcfa"
    if step == 1:
        s = ("".join(f'<circle cx="{140 + 62 * _m.cos(_m.radians(a)):.1f}" cy="{92 + 50 * _m.sin(_m.radians(a)):.1f}" r="5" fill="none" stroke="{_INK}" stroke-width="2"/>' for a in range(0, 360, 15))
             + f'<circle cx="202" cy="92" r="7" fill="{_GOLD}"/><text x="140" y="172" {_T12} text-anchor="middle">chain, then slip stitch to the first chain</text><text x="140" y="188" {_T12} text-anchor="middle">(check the chain isn\'t twisted)</text>')
    elif step == 2:
        s = ("".join(f'<circle cx="{46 + i * 14}" cy="132" r="6" fill="none" stroke="{_INK}" stroke-width="2"/>' for i in range(14))
             + "".join(f'<path d="M{46 + i * 14} 124 v-30" stroke="{_BERRY}" stroke-width="6" stroke-linecap="round"/>' for i in range(14))
             + f'<path d="M232 94 q18 -18 0 -36" fill="none" stroke="{_GOLD}" stroke-width="3"/><text x="140" y="60" {_T12} text-anchor="middle">round 1: a stitch in every chain</text>')
    elif step == 3:
        s = ("".join(f'<rect x="{44 + i * 16}" y="{48 + j * 26}" width="11" height="20" rx="3" fill="{_BERRY if j % 2 == 0 else _TEAL}"/>' for i in range(12) for j in range(4))
             + f'<circle cx="49" cy="44" r="5" fill="{_GOLD}"/><text x="140" y="172" {_T12} text-anchor="middle">join each round with a slip stitch,</text><text x="140" y="188" {_T12} text-anchor="middle">chain up and go round again</text>')
    elif step == 4:
        s = ("".join(f'<rect x="{40 + i * 14}" y="40" width="10" height="110" rx="3" fill="{_TEAL}"/>' for i in range(14))
             + "".join(f'<path d="M{40 + i * 14} 40 h10" stroke="{W}" stroke-width="3"/>' for i in range(14))
             + f'<text x="140" y="174" {_T12} text-anchor="middle">rib option: rows in the back loop only,</text><text x="140" y="190" {_T12} text-anchor="middle">worked sideways for stretch</text>')
    elif step == 5:
        s = (f'<rect x="40" y="40" width="200" height="90" fill="{_TEAL}" opacity=".85"/><path d="M40 40 v90 M240 40 v90" stroke="{_GOLD}" stroke-width="4" stroke-dasharray="6 4"/>'
             f'<path d="M60 150 q80 30 160 0" fill="none" stroke="{_INK}" stroke-width="2"/>'
             f'<text x="140" y="186" {_T12} text-anchor="middle">fold and slip stitch the short ends together</text>')
    else:
        s = (f'<ellipse cx="140" cy="62" rx="74" ry="18" fill="none" stroke="{_BERRY}" stroke-width="10"/><path d="M66 62 v62 q74 36 148 0 v-62" fill="{P}" stroke="{_BERRY}" stroke-width="4"/>'
             + "".join(f'<path d="M{80 + i * 12} 76 v52" stroke="{_BERRY}" stroke-width="2" opacity=".5"/>' for i in range(11))
             + f'<text x="140" y="188" {_T12} text-anchor="middle">weave in the ends: done in an evening</text>')
    return _svg12(s, label)


CCW_STEPS = [(1, "1. Chain and join", "Chain the number the writer gives you, using a hook one size bigger for the chain so the edge isn't tight. Lay it flat with every chain bump on the same side, then slip stitch into the first chain to make a ring."),
             (2, "2. Work round 1", "Chain up (2 for half double crochet), then work one stitch into every chain all the way round. Slip stitch into the top of the first stitch to join."),
             (3, "3. Keep going round", "Chain up and work a stitch into every stitch of the round below, then join again. Put a marker in the first stitch of each round so the join is easy to find. Turning after every round keeps the seam straight."),
             (4, "4. Or make a ribbed cowl", "For a stretchy ribbed cowl, chain for the height instead and work rows of half double crochet in the back loop only. The rows make ridges that stretch like knitted rib."),
             (5, "5. Seam the ribbed version", "When the ribbed strip is as long as the cowl is round, fold it so the last row meets the starting chain, and slip stitch them together through both layers."),
             (6, "6. Finish", "Fasten off and weave in the ends along the stitches. A cowl in chunky yarn takes about an evening: a perfect last-minute gift.")]
ccw_cards = "".join(f'<figure class="gq-fig"><div>{_ccw_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in CCW_STEPS)

ccw = top("How to crochet a cowl for beginners", "A crochet cowl is one of the quickest gifts you can make: a simple tube, no shaping, often finished in an evening in chunky yarn. Every step is drawn below, and the writer turns any size, yarn and stitch into a pattern with the starting chain, rounds or rows, hook and yarn, in US or UK terms.", "How to crochet a cowl") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet a cowl, <strong>chain enough to go about 26 in round</strong> (about 59 chains in chunky yarn with an 8 mm hook), <strong>join with a slip stitch</strong> without twisting, and work <strong>rounds of half double crochet</strong>, joining each round, until it's about 10 in tall. For a stretchy ribbed cowl, work half double crochet rows in the back loop only and seam the ends. A classic chunky cowl takes roughly 170 to 230 yards and 2 to 4 hours, by our estimates.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet cowl pattern writer</h3>
<div class="row2"><div class="field"><label for="ccw-z">Size</label><select id="ccw-z"><option value="18x7">Child neck warmer (18 x 7 in)</option><option value="22x8">Snug neck warmer (22 x 8 in)</option><option value="26x10" selected>Classic cowl (26 x 10 in)</option><option value="26x14">Tall cowl (26 x 14 in)</option><option value="56x10">Long loop / infinity (56 x 10 in)</option><option value="own">My own size</option></select></div>
<div class="field"><label for="ccw-y">Yarn</label><select id="ccw-y"><option value="4">Worsted / aran (4)</option><option value="5" selected>Chunky / bulky (5)</option><option value="6">Super bulky (6)</option><option value="7">Jumbo (7)</option></select></div></div>
<div class="row2" id="ccw-own" hidden><div class="field"><label for="ccw-cw">Circumference (in)</label><input type="number" id="ccw-cw" value="26" min="14" max="80" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="ccw-ch">Height (in)</label><input type="number" id="ccw-ch" value="10" min="3" max="24" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="ccw-s">Stitch</label><select id="ccw-s"><option value="hdc" selected>Half double crochet rounds (easiest)</option><option value="moss">Moss / linen stitch rounds</option><option value="dc">Double crochet rounds (quickest)</option><option value="rib">Ribbed: hdc in back loop, sideways</option></select></div>
<div class="field"><label for="ccw-t">Terms</label><select id="ccw-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
<div class="row2"><div class="field"><label for="ccw-g">Your swatch: stitches per 4 in (optional)</label><input type="number" id="ccw-g" placeholder="leave blank for a typical gauge" min="3" max="26" step="0.5" inputmode="decimal"></div><div class="field"></div></div>
</div><div class="result" aria-live="polite" id="ccw-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to crochet a cowl, step by step</h2>
<div class="gq-figs">{ccw_cards}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> chunky (5) or super bulky (6) is the classic choice: warm, quick and squishy. A soft acrylic, wool blend or alpaca blend all work. Worsted takes longer but drapes more.</li>
<li><strong>Hook:</strong> a little bigger than the yarn label suggests, since cowls should be soft rather than stiff: about 8 mm (L-11) for chunky, 10 mm (N/P-15) for super bulky and 6 mm (J-10) for worsted. The writer picks one for you.</li>
<li><strong>Also:</strong> a stitch marker, a tapestry needle and scissors.</li></ul>
<p>New to crochet? Learn the stitches in <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a>, and see <a href="{href("how-to-slip-stitch-crochet.html")}">how to slip stitch</a> for the join. Finish neatly with <a href="{href("how-to-weave-in-ends.html")}">how to weave in ends</a>.</p>
<h2>Crochet cowl size chart</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Type</th><th>Circumference</th><th>Height</th><th>How it wears</th></tr></thead><tbody>
<tr><td>Child neck warmer</td><td>18 in</td><td>7 in</td><td>Ages about 3 to 10</td></tr><tr><td>Snug neck warmer</td><td>22 in</td><td>8 in</td><td>Close round the neck</td></tr>
<tr><td>Classic cowl</td><td>26 in</td><td>10 in</td><td>Pulls over the head, sits loosely</td></tr><tr><td>Tall cowl</td><td>26 in</td><td>14 in</td><td>Pulls up over the chin</td></tr>
<tr><td>Long loop (infinity)</td><td>56 in</td><td>10 in</td><td>Wraps twice round the neck</td></tr></tbody></table></div>
<p>Typical finished sizes from beginner cowl patterns. Crochet stretches less than knitting, so a cowl that goes over the head needs at least 22 in round unless it's ribbed. For a scarf instead, see the <a href="{href("scarf-size-chart.html")}">scarf size chart</a> or <a href="{href("how-to-crochet-a-scarf.html")}">how to crochet a scarf</a>.</p>
<h2>Rounds or ribbed rows: which should I make?</h2>
<ul><li><strong>Joined rounds</strong> (half double, double or moss stitch) are the simplest: no seam, and you can try it on as you go. Turn after each round if the join starts to slant.</li>
<li><strong>Ribbed rows</strong> (half double crochet in the back loop only) are worked sideways, so the ridges run up and down and the cowl stretches round the neck like a knitted rib. It needs one seam at the end.</li>
<li><strong>Moss stitch</strong> (single crochet and chain 1) gives a flat, woven look that's lovely in two colours; it needs an even number of chains.</li></ul>
<h2>Why is my crochet cowl getting wider or narrower?</h2>
<p>Usually the join. It's easy to work into the slip stitch or the turning chain by mistake (adding a stitch), or to miss the first stitch (losing one). Keep a marker in the first stitch of every round and count the first few rounds. If the starting chain is tight, the bottom edge will pull in: rip back and chain with a bigger hook.</p>
<h2>How long does it take to crochet a cowl?</h2>
<p>For a comfortable beginner (our estimates), a classic cowl takes about 2 to 4 hours in chunky yarn, 1 to 2 in super bulky, and 4 to 6 in worsted. Making several as gifts? The <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a> checks what you can finish in time. Prefer knitting? See <a href="{href("how-to-knit-a-cowl.html")}">how to knit a cowl</a>, or match it with a <a href="{href("crochet-headband-pattern.html")}">crochet ear warmer</a> or <a href="{href("how-to-crochet-a-hat.html")}">beanie</a>.</p>
<p class="note">Steps, writer and drawings are our own. Typical sizes and construction checked against The Crochet Crowd, Sigoni Macaroni and EasyCrochet beginner cowl patterns (29 Nov 2026); gauge from the Craft Yarn Council crochet ranges. Stitch counts are exact for your gauge; rounds, yarn and hours are estimates.</p>
</div></div></section>'''
ccw_faq = [
    ("How do you crochet a cowl for beginners?", "Chain enough to go about 26 in round, slip stitch to join without twisting, and work rounds of half double crochet, joining each round with a slip stitch, until the cowl is about 10 in tall. Fasten off and weave in the ends."),
    ("How many chains do I need for a crochet cowl?", "Multiply the circumference by your stitches per inch. For a 26 in cowl in chunky yarn at about 9 half double crochet per 4 in, that's about 59 chains. The writer works it out for any size and yarn."),
    ("How much yarn do I need to crochet a cowl?", "Roughly 170 to 230 yards of chunky yarn for a classic 26 x 10 in cowl in half double crochet, by our estimates. Crochet uses about a quarter more yarn than knitting the same size."),
    ("What is the best stitch for a crochet cowl?", "Half double crochet in rounds is the easiest. Half double crochet in the back loop only, worked sideways, makes a stretchy ribbed cowl. Moss stitch gives a flat woven texture."),
    ("What size should a crochet cowl be?", "About 22 to 26 in round and 8 to 10 in tall for an adult, 18 in round for a child, and 50 to 60 in round for a long loop that wraps twice."),
    ("Can a beginner crochet a cowl?", "Yes. A cowl in chunky yarn and half double crochet is one of the best first projects: only chains, one stitch and a slip stitch join."),
]
exec((ROOT / "rec74.py").read_text())  # 30 Dec run 74: best stitch table, straight-seam drawing + fixes, problems table, one-skein planner, how-we-checked
SHOP_FOR["how-to-crochet-a-cowl.html"] = ["crochet-knitting-pricing-calculator", "2027-crochet-knitting-planner", "yarn-stash-tracker", "christmas-gift-planner-budget"]
page("how-to-crochet-a-cowl.html", "How to Crochet a Cowl for Beginners (Free Pattern, Any Size)",
     "How to crochet a cowl for beginners: six drawn steps, a size chart and a pattern writer for any size, yarn and stitch (rounds or ribbed), with hook and yarn.",
     ccw, ccw_faq, "How to crochet a cowl", app_name="Crochet cowl pattern writer")


# ======== HOW TO FINISH A CROSS STITCH ORNAMENT ========
# Demand: AD5 'how to finish a cross stitch ornament' (SERP 29 Nov: Shabby Fabrics, Therm O Web x2, Caterpillar Cross Stitch UK guide,
# Fat Quarter Shop, Gathered, Tiny Modernist, cyberstitchers felt ornament, needlepointers, Just Cross Stitch finishing x7; no size helper).
# Finished size = stitches / count (count/2 for evenweave over two). Margins are common finishing practice (estimates).

def _cso_svg(step, label):
    L, F = "#efe6cf", "#cfe7e1"
    X = lambda x, y, c: f'<path d="M{x} {y} l8 8 M{x + 8} {y} l-8 8" stroke="{c}" stroke-width="2.4"/>'
    motif = "".join(X(112 + i * 10, 70 + j * 10, _BERRY if (i + j) % 3 else "#2f8f5a") for i in range(6) for j in range(5) if abs(i - 2.5) + abs(j - 2) < 3.6)
    if step == 1:
        s = (f'<rect x="60" y="30" width="160" height="140" fill="{L}" stroke="{_INK}" stroke-width="1.5"/>{motif}'
             f'<path d="M40 176 h200" stroke="{_TEAL}" stroke-width="10" stroke-linecap="round"/><text x="140" y="196" {_T12} text-anchor="middle">press face down on a towel</text>')
    elif step == 2:
        s = (f'<circle cx="140" cy="96" r="58" fill="#e8dcc0" stroke="{_INK}" stroke-width="2"/><circle cx="140" cy="96" r="58" fill="none" stroke="{_GOLD}" stroke-width="2" stroke-dasharray="5 4" transform="translate(0 0)"/>'
             f'<path d="M140 96 h58" stroke="{_INK}" stroke-width="1.5"/><text x="168" y="90" {_T12}>r</text><text x="140" y="180" {_T12} text-anchor="middle">cut a card circle a little bigger than the design</text>')
    elif step == 3:
        s = (f'<circle cx="140" cy="96" r="76" fill="{L}" stroke="{_INK}" stroke-width="1.5"/><circle cx="140" cy="96" r="56" fill="none" stroke="{_TEAL}" stroke-width="3"/>'
             + "".join(f'<path d="M{140 + 68 * _m.cos(_m.radians(a)):.1f} {96 + 68 * _m.sin(_m.radians(a)):.1f} l{4 * _m.cos(_m.radians(a + 90)):.1f} {4 * _m.sin(_m.radians(a + 90)):.1f}" stroke="{_BERRY}" stroke-width="3"/>' for a in range(0, 360, 20))
             + f'{motif}<text x="140" y="192" {_T12} text-anchor="middle">gather the edge round card + batting</text>')
    elif step == 4:
        s = (f'<circle cx="140" cy="96" r="58" fill="{L}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M140 96 L{140 + 58 * _m.cos(_m.radians(a)):.1f} {96 + 58 * _m.sin(_m.radians(a)):.1f}" stroke="{_BERRY}" stroke-width="1.6"/>' for a in range(0, 360, 30))
             + f'<text x="140" y="180" {_T12} text-anchor="middle">pull it tight round the card (back view)</text>')
    elif step == 5:
        s = (f'<circle cx="110" cy="96" r="56" fill="{F}" stroke="{_INK}" stroke-width="2"/><circle cx="178" cy="96" r="52" fill="{L}" stroke="{_INK}" stroke-width="2"/>'
             f'<text x="110" y="100" {_T12} text-anchor="middle">felt back</text><text x="110" y="176" {_T12} text-anchor="middle">glue or whipstitch the back on</text>')
    else:
        s = (f'<path d="M140 18 v18" stroke="{_GOLD}" stroke-width="3"/><path d="M134 22 q6 -14 12 0" fill="none" stroke="{_GOLD}" stroke-width="3"/>'
             f'<circle cx="140" cy="100" r="60" fill="{L}" stroke="{_BERRY}" stroke-width="7"/>{motif}'
             f'<text x="140" y="186" {_T12} text-anchor="middle">twisted cord round the edge + a loop</text>')
    return _svg12(s, label)


# ---- Free small Christmas cross stitch ornament charts (run 46, 4 Dec: DEMAND AD2) ----
# Demand: 'free cross stitch christmas ornament pattern small beginner' (SERP 4 Dec: Cut Out + Keep retro ornament, Polka Dot Chair
# Scandinavian ornament, Gathered tree trio + mini wreath, DMC baubles, Nordic Hook tree, CraftGossip mini tree, emnellieart pudding freebie).
# Our own geometric motifs. Size = stitches / count. DMC numbers are common shade suggestions; any similar colour works.
CSX_COL = {"R": ("#c8263a", "Red", "DMC 321", "x"), "G": ("#3a9a4a", "Bright green", "DMC 700", "o"), "D": ("#1f6b35", "Dark green", "DMC 699", "/"),
           "Y": ("#e0a526", "Gold", "DMC 725", "*"), "N": ("#6b4226", "Brown", "DMC 801", "#"), "B": ("#2b56b0", "Royal blue", "DMC 797", "+"),
           "W": ("#ffffff", "White", "DMC Blanc", "-")}
CSX = [
 ("tree", "Little Christmas tree", "Three tiers, baubles and a star: the classic. Good first chart.", [
  "........Y........", ".......YYY.......", "........Y........", "........G........", ".......GGG.......", "......GGDGG......", ".....GRGGGRG.....",
  "......GGGGG......", ".....GDGGGDG.....", "....GGGGYGGGG....", "...GRGGGGGGGRG...", "....GGGGDGGGG....", "...YGGGGGGGGGY...", "..GGGGRGGGRGGGG..",
  ".GRGGGGGDGGGGGRG.", ".......NNN.......", ".......NNN.......", ".....RRRRRRR.....", ".....RRRRRRR....."]),
 ("star", "Nordic star", "A one-colour eight-point star in the Scandinavian style. Lovely in red on cream or white on red Aida.", [
  "........R........", "........R........", "..RR...RRR...RR..", "..RRR..RRR..RRR..", "...RRR.RRR.RRR...", "....RRR.R.RRR....", ".....R.RRR.R.....",
  "..RRR.RRRRR.RRR..", "RRRRRRRRRRRRRRRRR", "..RRR.RRRRR.RRR..", ".....R.RRR.R.....", "....RRR.R.RRR....", "...RRR.RRR.RRR...", "..RRR..RRR..RRR..",
  "..RR...RRR...RR..", "........R........", "........R........"]),
 ("snowflake", "Snowflake", "Blue on white, or white on navy or red Aida. Only straight lines of single stitches, so it's quick.", [
  ".....B.B.B.....", "......BBB......", "....B..B..B....", "...B.B.B.B.B...", "..B.B.BBB.B.B..", "B..B.B.B.B.B..B", ".B..B.BBB.B..B.",
  "BBBBBBBWBBBBBBB", ".B..B.BBB.B..B.", "B..B.B.B.B.B..B", "..B.B.BBB.B.B..", "...B.B.B.B.B...", "....B..B..B....", "......BBB......", ".....B.B.B....."]),
 ("bauble", "Striped bauble", "A round bauble with a gold cap and stripes. Ideal for the padded round finish.", [
  "........Y........", ".......Y.Y.......", ".......YYY.......", "......YYYYY......", "....RRRRRRRRR....", "...RRRRRRRRRRR...", "..RRRRRRRRRRRRR..",
  "..WWWWWWWWWWWWW..", ".RRYRRYRRYRRYRRR.", ".RRRRRRRRRRRRRRR.", ".WGWGWGWGWGWGWGW.", ".RRRRRRRRRRRRRRR.", ".RRYRRYRRYRRYRRR.", "..WWWWWWWWWWWWW..",
  "..RRRRRRRRRRRRR..", "...RRRRRRRRRRR...", "....RRRRRRRRR....", "......RRRRR......"]),
 ("heart", "Iced gingerbread heart", "A red heart with white zigzag icing. Works for Christmas and again for Valentine's.", [
  "..RRR.....RRR..", ".RRRRR...RRRRR.", "RRRRRRR.RRRRRRR", "RWRWRWRWRWRWRWR", "RRWRWRWRWRWRWRR", "RRRRRRRRRRRRRRR", ".RRRRRRRRRRRRR.",
  "..RWRWRWRWRWR..", "...RWRWRWRWR...", "....RRRRRRR....", ".....RRRRR.....", "......RRR......", ".......R......."]),
]
# fix bauble rows 8/12 to be symmetric
for _k, _n, _d, _g in CSX:
    if _k == "bauble":
        _g[8] = _g[12] = "." + "".join("Y" if abs(i - 8) % 3 == 0 and 0 < abs(i - 8) < 8 else "R" for i in range(1, 16)) + "."
    for _row in _g: assert len(_row) == len(_g[0]), (_k, _row)

def _csx_svg(key, name, g):
    S = 14; W, H = len(g[0]), len(g); pad = 6
    out = []
    for y, row in enumerate(g):
        for x, ch in enumerate(row):
            if ch == ".": continue
            col, _, _, sym = CSX_COL[ch]
            out.append(f'<rect x="{pad + x * S}" y="{pad + y * S}" width="{S}" height="{S}" fill="{col}"/>'
                       f'<text x="{pad + x * S + S / 2}" y="{pad + y * S + 10.5}" font-size="9" text-anchor="middle" fill="{"#222" if ch in "WY" else "#fff"}" font-family="monospace">{e(sym)}</text>')
    lines = "".join(f'<path d="M{pad + i * S} {pad} v{H * S}" stroke="#9aa3b5" stroke-width="{1.4 if i == W // 2 or i == (W + 1) // 2 and W % 2 == 0 else 0.5}"/>' for i in range(W + 1))
    lines += "".join(f'<path d="M{pad} {pad + j * S} h{W * S}" stroke="#9aa3b5" stroke-width="0.5"/>' for j in range(H + 1))
    cx, cy = pad + W * S / 2, pad + H * S / 2
    marks = (f'<path d="M{cx} {pad - 6} l-4 -0 l4 6 l4 -6 z" fill="{_BERRY}"/><path d="M{pad - 6} {cy} l0 -4 l6 4 l-6 4 z" fill="{_BERRY}"/>')
    return (f'<svg viewBox="0 0 {W * S + pad * 2} {H * S + pad * 2}" role="img" aria-label="Cross stitch chart: {e(name)}, {W} by {H} stitches" '
            f'style="width:100%;max-width:{(W * S + pad * 2) * 1.25:.0f}px;height:auto;background:#fbf8f1;border-radius:8px">'
            f'<rect x="{pad}" y="{pad}" width="{W * S}" height="{H * S}" fill="#fffdf8"/>{"".join(out)}{lines}{marks}</svg>')

def _csx_card(key, name, desc, g):
    W, H = len(g[0]), len(g)
    cnt = {}
    for row in g:
        for ch in row:
            if ch != ".": cnt[ch] = cnt.get(ch, 0) + 1
    key_html = "".join(f'<li><span class="csx-sw" style="background:{CSX_COL[c][0]}">{e(CSX_COL[c][3])}</span>{e(CSX_COL[c][1])} ({e(CSX_COL[c][2])}): {n} stitch{"" if n == 1 else "es"}</li>' for c, n in sorted(cnt.items(), key=lambda t: -t[1]))
    sizes = ", ".join(f'{W / c:.1f} x {H / c:.1f} in on {c} count' for c in (11, 14, 18))
    return (f'<figure class="csx-card" id="chart-{key}"><div class="csx-chart">{_csx_svg(key, name, g)}</div><figcaption><h3>{e(name)}</h3><p>{e(desc)}</p>'
            f'<p><strong>{W} x {H} stitches, {sum(cnt.values())} crosses.</strong> Finished design: {sizes}.</p><ul class="csx-key">{key_html}</ul>'
            f'<div class="btns"><button type="button" class="btn sm" data-csx-w="{W}" data-csx-h="{H}">Size this ornament</button>'
            f'<button type="button" class="btn ghost sm" data-csx-print="chart-{key}">Print this chart</button></div></figcaption></figure>')

csx_html = f"""<h2 id="free-charts">Free small Christmas cross stitch ornament charts</h2>
<p>Five small charts we drew for this page, all free for personal use and for ornaments you make to sell. Each one is under 20 stitches square, uses only full cross stitches (no backstitch or fractional stitches) and needs two to five colours, so they suit a first project. Stitch them, then finish them with the steps above.</p>
<ul><li><strong>Start in the middle.</strong> The berry arrows mark the centre row and column. Fold the fabric in four to find its middle and work outwards.</li>
<li><strong>Strands:</strong> 2 strands of floss on 11, 14 or 16 count Aida, or on 28 count evenweave over two threads; 1 strand on 18 count if you like a flatter look.</li>
<li><strong>Want it bigger?</strong> These come out about 1 to 1.5 in across on 14 count, which is a dainty tree ornament. For a 2.5 to 3 in ornament, work each cross over 2 x 2 squares of 14 count Aida with 4 strands, or stitch on 6 or 8 count Aida. The size helper shows the finished size for any count.</li>
<li><strong>Floss:</strong> each design uses well under one skein of each colour. The DMC numbers are suggestions; any similar red, green or gold works.</li>
<li><strong>Fabric colour:</strong> white stitches vanish on white Aida, so use cream, red or navy Aida for the star, snowflake and heart, or swap white for a pale grey.</li></ul>
<div class="csx-grid">{"".join(_csx_card(*c) for c in CSX)}</div>
<p>Charts and motifs are our own designs. You may print them, stitch them and sell the finished ornaments; please don't resell or share the charts themselves as your own pattern.</p>
"""

CSO_STEPS = [(1, "1. Wash and press", "If the fabric is marked or creased, rinse it in cool water and roll it in a towel. Press it face down on a folded towel with a warm iron, so the stitches stay plump."),
             (2, "2. Cut the card", "Cut a circle (or shape) from mat board or thin card, a little bigger than the stitched design: the helper gives the size. Cut a second one for the back, and a piece of thin batting the same size."),
             (3, "3. Trim and gather", "Centre the design over the card and trim the fabric to the cut size. Sew a running stitch round the edge of the fabric about 1/4 in in, with strong thread."),
             (4, "4. Pull it round the card", "Put the batting and card on the back of the design and pull the thread up so the fabric wraps tightly round the edge. Check the design is centred from the front, then knot it off."),
             (5, "5. Add the back", "Cover the second card with felt or cotton fabric the same way, or just cut a felt circle. Glue or whipstitch the back and front together, wrong sides facing."),
             (6, "6. Trim and hang", "Glue or stitch a twisted cord or ribbon round the edge to hide the join, tucking a loop in at the top for hanging. Add a bow or bead if you like.")]
cso_cards = "".join(f'<figure class="gq-fig"><div>{_cso_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in CSO_STEPS)

cso = top("How to finish a cross stitch ornament", "You've stitched the design: now turn it into an ornament for the tree. The classic padded finish only needs card, felt and glue, and every step is drawn below. The helper works out the finished size of your design and exactly what to cut for a padded, flat felt, pillow or mini hoop ornament. New: <a href=\"#free-charts\">five free small Christmas ornament charts</a> to stitch first.", "How to finish a cross stitch ornament") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to finish a cross stitch ornament, <strong>press it face down</strong>, cut a <strong>card circle a little bigger than the design</strong> plus a layer of batting, <strong>gather the fabric round the card</strong> with a running stitch, then <strong>glue on a felt back</strong> and finish the edge with <strong>cord and a hanging loop</strong>. A 40-stitch design on 14 count is about 2.9 in across, so it needs roughly a 3.4 in card circle and a 4.4 in fabric circle. No sewing machine needed.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Ornament finishing size helper</h3>
<div class="row2"><div class="field"><label for="cso-w">Design width (stitches)</label><input type="number" id="cso-w" value="40" min="5" max="300" step="1" inputmode="numeric"></div>
<div class="field"><label for="cso-h">Design height (stitches)</label><input type="number" id="cso-h" value="40" min="5" max="300" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="cso-c">Fabric</label><select id="cso-c"><option value="11">11 count Aida</option><option value="14" selected>14 count Aida</option><option value="16">16 count Aida</option><option value="18">18 count Aida</option><option value="25">25 count evenweave (over 2)</option><option value="28">28 count evenweave / linen (over 2)</option><option value="32">32 count linen (over 2)</option></select></div>
<div class="field"><label for="cso-m">Finish</label><select id="cso-m"><option value="pad" selected>Padded (card + felt back), round</option><option value="pads">Padded, square or rectangle</option><option value="felt">Flat, trimmed and glued to felt</option><option value="pillow">Stuffed pillow ornament (sewn)</option><option value="hoop">Mini embroidery hoop</option></select></div></div>
<div class="row2"><div class="field"><label for="cso-b">Space round the design (in)</label><select id="cso-b"><option value="0.125">Snug (1/8 in)</option><option value="0.25" selected>Standard (1/4 in)</option><option value="0.5">Roomy (1/2 in)</option></select></div>
<div class="field"><label for="cso-n">How many ornaments</label><input type="number" id="cso-n" value="1" min="1" max="60" step="1" inputmode="numeric"></div></div>
</div><div class="result" aria-live="polite" id="cso-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to finish a cross stitch ornament, step by step</h2>
<p>This is the padded round finish, the most popular because it looks neat from both sides and needs no machine.</p>
<div class="gq-figs">{cso_cards}</div>
<h2>What you need</h2>
<ul><li><strong>Card:</strong> mat board, chipboard (a cereal box works) or thin plastic canvas. Two pieces per ornament.</li>
<li><strong>Batting:</strong> one thin layer of quilt batting or felt to give a soft dome. Skip it for a flat look.</li>
<li><strong>Backing:</strong> felt or a cotton fabric scrap. Felt doesn't fray, so it can just be cut and glued.</li>
<li><strong>Glue and thread:</strong> fabric glue or a hot glue gun, strong sewing thread for the gathering, and a needle.</li>
<li><strong>Trim:</strong> twisted cord, ribbon, ric rac or a cord you twist yourself from 2 or 3 lengths of floss.</li></ul>
<h2>Other ways to finish a cross stitch ornament</h2>
<h3>Flat felt-backed ornament (the quickest)</h3>
<p>Brush the back of the stitching with a thin layer of fabric glue or iron on a fusible interfacing so the edges won't fray. Let it dry, trim close round the design (or to a shape), and glue it onto a slightly bigger piece of felt. Trim the felt with pinking shears for a pretty edge, and glue a ribbon loop between the layers.</p>
<h3>Stuffed pillow ornament</h3>
<p>Cut the stitched piece and a backing fabric the same size: the design plus a border plus 1/2 in seam allowance all round (the helper gives it). Put them right sides together with a ribbon loop tucked inside at the top, sew round the edge, leaving a 1.5 in gap, clip the corners and turn it right side out. Stuff it lightly and ladder stitch the gap closed.</p>
<h3>Mini embroidery hoop ornament</h3>
<p>Stitch the design centred in a 3, 4 or 5 in hoop, tighten the screw, and run a gathering stitch round the fabric about 1 in outside the hoop. Pull it up at the back and glue a felt circle over it. The hoop's screw becomes the hanger: tie a ribbon through it. Use the <a href="{href("embroidery-hoop-size-calculator.html")}">embroidery hoop size calculator</a> if your design is between sizes.</p>
{csx_html}
<h2 id="embroidered">Embroidered Christmas ornaments for beginners</h2>
<p>You don't need a cross stitch chart to make a stitched ornament. Free embroidery on felt or plain cotton is quicker, and a handful of basic stitches is enough. Draw or <a href="{href("how-to-transfer-embroidery-pattern.html")}">transfer</a> a simple shape, stitch it, then finish it with any of the methods above.</p>
<ul><li><strong>Felt shapes (easiest):</strong> cut two matching felt shapes, such as a star, tree, mitten, heart or bauble about 3 to 4 in tall. Stitch a name or a little motif on the front piece only, then sew the two together round the edge with blanket stitch, adding a little stuffing before you close it and a ribbon loop at the top. Felt doesn't fray, so there is no hemming.</li>
<li><strong>Mini hoop ornament:</strong> stitch a small motif in the middle of a 3 to 4 in hoop and finish the back as in the hoop method above.</li>
<li><strong>Motifs that need only basic stitches:</strong> a snowflake of six straight stitches with a French knot at each tip; holly leaves in lazy daisy stitch with three red French knot berries; a tree from fly stitches stacked down a centre line; a name or the year in backstitch; a candy cane in two colours of satin stitch. Our <a href="{href("embroidery-stitches.html")}">embroidery stitches</a> page draws each one step by step.</li>
<li><strong>Names and dates:</strong> write the name with a water-soluble pen or print it with the <a href="{href("how-to-embroider-letters.html")}">name template maker</a>, and stitch it in backstitch or split stitch with 2 or 3 strands of floss.</li></ul>
<p>Use 2 strands of floss for fine lines and 3 to 6 for bold ones, and a hoop to keep cotton fabric taut (felt can be stitched in the hand). Personalised stitched ornaments are a popular handmade gift and a good seller at Christmas fairs.</p>
<h2>Tips for a neat finish</h2>
<ul><li>Count to the middle of the design and mark it with a pin, then line it up with the middle of the card before you pull the thread tight.</li>
<li>On linen or evenweave, a layer of white felt under the fabric stops the card or the floss tails showing through.</li>
<li>For a set, cut every card from one template so they all match.</li>
<li>Write the year and your initials on the felt back with a fabric pen: ornaments become keepsakes.</li></ul>
<p>Still stitching? See <a href="{href("how-to-cross-stitch.html")}">how to cross stitch for beginners</a>, and size your fabric before you start with the <a href="{href("cross-stitch-calculator.html")}">cross stitch calculator</a>. More festive makes are in <a href="{href("christmas-crafts.html")}">Christmas crafts</a>, and stitched ornaments sell well at fairs: see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>.</p>
<p class="note">Steps, helper and drawings are our own. Finishing methods checked against Therm O Web, Gathered, Tiny Modernist, Caterpillar Cross Stitch and Fat Quarter Shop (29 Nov 2026). Finished design sizes are exact (stitches divided by count); the card, fabric, felt and cord sizes use common finishing margins and are a guide.</p>
</div></div></section>'''
cso_faq = [
    ("How do you finish a cross stitch ornament?", "Press it face down, cut a card shape a little bigger than the design and a layer of batting, gather the fabric round the card with a running stitch, then glue or stitch on a felt back and cover the join with cord, adding a loop for hanging."),
    ("What do you use to back a cross stitch ornament?", "Felt is the easiest because it doesn't fray: glue it straight on. Cotton fabric wrapped round a second piece of card gives a neater, sturdier back."),
    ("How do you finish a cross stitch ornament without sewing?", "Glue the fabric round a card circle instead of gathering it, then glue on a felt back and a cord trim. Or stiffen the edges with fabric glue, trim the design and glue it to felt."),
    ("How big should the card be for a cross stitch ornament?", "About 1/4 in bigger than the stitched design on every side, so a 3 in design needs about a 3.5 in card. The fabric is cut about 1/2 in bigger again all round to wrap to the back."),
    ("How big will my cross stitch design be?", "Divide the number of stitches by the fabric count. On 14 count Aida a 40-stitch design is 40 / 14 = 2.9 in. On 28 count linen stitched over two threads, divide by 14 too."),
    ("How do you make an embroidered Christmas ornament?", "Cut two felt shapes, embroider a motif or name on the front with simple stitches such as backstitch, lazy daisy and French knots, then blanket stitch the two pieces together with a little stuffing and a ribbon loop. Or stitch a small design in a 3 to 4 in hoop and use the hoop as the frame."),
    ("Where can I find a free small cross stitch ornament pattern?", "This page has five free beginner charts: a Christmas tree, a Nordic star, a snowflake, a striped bauble and a gingerbread heart. Each is under 20 stitches square, uses only full crosses and two to five colours, and can be printed straight from the page."),
    ("How big is a 17 stitch cross stitch design on 14 count Aida?", "About 1.2 in (3 cm) across, because 17 stitches divided by 14 stitches per inch is 1.2. On 11 count it is about 1.5 in, and stitched over two squares of 14 count it doubles to about 2.4 in."),
    ("Can you put cross stitch in a mini hoop ornament?", "Yes. Centre the design in a 3 to 5 in hoop, gather the extra fabric at the back, glue felt over it and hang it from the hoop's screw with ribbon."),
]
SHOP_FOR["how-to-finish-cross-stitch-ornament.html"] = ["christmas-gift-tags", "december-days-journal-kit", "christmas-gift-planner-budget", "small-business-pricing-inventory-spreadsheet"]
page("how-to-finish-cross-stitch-ornament.html", "How to Finish a Cross Stitch Ornament (+ 5 Free Charts)",
     "Free small Christmas cross stitch ornament charts for beginners, then how to finish them: padded card and felt back in six drawn steps and a cut size helper.",
     cso, cso_faq, "How to finish a cross stitch ornament", app_name="Cross stitch ornament finishing size helper")


# ======== HOW TO MAKE A JUNK JOURNAL FROM AN OLD BOOK ========
# Demand: AD6 'how to make a junk journal from an old book' (SERP 29 Nov: Book Riot x2, Make: x2, Crafty Chica, Art in Context, 101 Planners,
# Artsy Dee, Instructables book + junk mail, debasreedeyart salvaged book, Diary of a Journal Planner x2, Jennifer Maker, Hooked to Books, Skillshare).
# Paper thickness: typical calipers (copy 20 lb ~0.1 mm, book page ~0.09 mm, 65 lb cardstock ~0.23 mm, 110 lb ~0.3 mm); estimates.

def _jjb_svg(step, label):
    C, P = "#8a4a2b", "#f3ead6"
    if step == 1:
        s = (f'<rect x="80" y="30" width="120" height="150" rx="4" fill="{C}" stroke="{_INK}" stroke-width="2"/><rect x="80" y="30" width="14" height="150" fill="#6b3820"/>'
             f'<rect x="110" y="70" width="70" height="30" rx="3" fill="{_GOLD}" opacity=".8"/><text x="145" y="90" {_T12} text-anchor="middle">old book</text>'
             f'<text x="240" y="110" {_T12} text-anchor="middle">hardback,</text><text x="240" y="126" {_T12} text-anchor="middle">sturdy spine</text>')
    elif step == 2:
        s = (f'<path d="M40 60 L140 40 L240 60 L240 170 L140 150 L40 170 Z" fill="{C}" stroke="{_INK}" stroke-width="2"/><path d="M140 40 v110" stroke="{_INK}" stroke-width="2"/>'
             f'<rect x="100" y="56" width="80" height="84" fill="{P}" stroke="{_INK}" stroke-width="1.5" transform="rotate(-8 140 98)"/>'
             f'<path d="M128 46 l-4 112" stroke="{_BERRY}" stroke-width="3" stroke-dasharray="6 4"/><text x="140" y="190" {_T12} text-anchor="middle">cut along the inside hinges, lift out the pages</text>')
    elif step == 3:
        s = (f'<path d="M40 60 L130 46 L130 156 L40 170 Z" fill="{C}" stroke="{_INK}" stroke-width="2"/><path d="M150 46 L240 60 L240 170 L150 156 Z" fill="{C}" stroke="{_INK}" stroke-width="2"/>'
             f'<rect x="130" y="46" width="20" height="110" fill="#e8dcc0" stroke="{_INK}" stroke-width="1.5"/>'
             f'<path d="M110 50 h60 v100 h-60 z" fill="none" stroke="{_TEAL}" stroke-width="3" stroke-dasharray="5 4"/><text x="140" y="190" {_T12} text-anchor="middle">glue a cardstock spine strip across the gap</text>')
    elif step == 4:
        s = ("".join(f'<path d="M{70 + i * 6} {150 - i * 4} l70 -20 l70 20" fill="{P if i % 2 else "#e6d4b0"}" stroke="{_INK}" stroke-width="1.2"/>' for i in range(5))
             + f'<path d="M140 50 v80" stroke="{_BERRY}" stroke-width="2" stroke-dasharray="3 3"/><text x="140" y="180" {_T12} text-anchor="middle">fold mixed papers into signatures</text>')
    elif step == 5:
        s = (f'<rect x="120" y="30" width="40" height="150" fill="#e8dcc0" stroke="{_INK}" stroke-width="1.5"/>'
             + "".join(f'<circle cx="{130 + j * 20}" cy="{y}" r="3" fill="{_INK}"/>' for j in range(2) for y in (50, 105, 160))
             + f'<path d="M130 50 v110 M150 50 v110" stroke="{_BERRY}" stroke-width="2"/><text x="214" y="96" {_T12} text-anchor="middle">pierce, then</text><text x="214" y="112" {_T12} text-anchor="middle">sew each</text><text x="214" y="128" {_T12} text-anchor="middle">signature in</text>')
    else:
        s = (f'<rect x="70" y="34" width="140" height="140" rx="4" fill="{C}" stroke="{_INK}" stroke-width="2"/><rect x="200" y="40" width="10" height="128" fill="{P}"/>'
             f'<rect x="96" y="60" width="64" height="44" fill="{P}" transform="rotate(-6 128 82)"/><path d="M120 120 h60" stroke="{_GOLD}" stroke-width="6"/><circle cx="182" cy="140" r="9" fill="{_BERRY}"/>'
             f'<text x="140" y="192" {_T12} text-anchor="middle">decorate the cover, add a closure</text>')
    return _svg12(s, label)


JJB_STEPS = [(1, "1. Pick a book", "Choose a hardback with a sound spine and a cover you love: charity shops and library sales are full of them. A book about 1 in thick or more leaves room for a chunky journal."),
             (2, "2. Take out the pages", "Open the cover flat and cut down the inside hinge on both sides with a craft knife, through the endpapers, so the block of pages lifts out. Keep the pages: they're perfect journal paper and ephemera."),
             (3, "3. Strengthen the spine", "Glue a strip of cardstock (or fabric) across the inside of the spine and about 1 in onto each cover board. This is what you'll sew into. Cover the inside boards with pretty paper to hide the cut edges."),
             (4, "4. Make signatures", "Cut paper to the size the calculator gives you, a little smaller than the cover, and fold sheets in half in groups to make signatures. Mix in book pages, maps, envelopes and tea-stained paper."),
             (5, "5. Sew them in", "Mark sewing holes down the spine strip in rows, one row per signature. Pierce matching holes in the fold of each signature and sew it in with a pamphlet stitch, tying the knot inside the fold."),
             (6, "6. Decorate and close", "Add a title label, lace or ribbon to the cover, and a closure: a ribbon tie, an elastic band or a button and string. Then fill it with tags, pockets and your favourite scraps.")]
jjb_cards = "".join(f'<figure class="gq-fig"><div>{_jjb_svg(k, n + ": " + d)}<figcaption><strong>{e(n)}.</strong> {e(d)}</figcaption></div></figure>' for k, n, d in JJB_STEPS)

jjb = top("How to make a junk journal from an old book", "An old hardback makes the most beautiful junk journal cover, for the price of a charity-shop book. You keep the cover, take out the pages and sew your own signatures inside. Every step is drawn below, and the calculator tells you what size to cut your paper, how many signatures fit the spine and where to sew.", "Junk journal from an old book") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to make a junk journal from an old book, <strong>cut the pages out along the inside hinges</strong>, keeping the cover, <strong>glue a cardstock strip across the spine</strong>, then <strong>fold paper into signatures</strong> about 1/4 in smaller than the cover each way and <strong>sew each one to the spine</strong> with a pamphlet stitch. A typical 6 x 9 in hardback with a 1 in spine holds about 4 to 6 signatures of mixed paper once you leave room for tags and pockets.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Old book junk journal calculator</h3>
<p class="sub" style="margin-top:0">Measure the closed cover, and the spine across its width.</p>
<div class="row2"><div class="field"><label for="jjb-h">Cover height (in)</label><input type="number" id="jjb-h" value="9" min="3" max="16" step="0.125" inputmode="decimal"></div>
<div class="field"><label for="jjb-w">Cover width, spine to edge (in)</label><input type="number" id="jjb-w" value="6" min="2.5" max="12" step="0.125" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="jjb-s">Spine width (in)</label><input type="number" id="jjb-s" value="1" min="0.25" max="4" step="0.125" inputmode="decimal"></div>
<div class="field"><label for="jjb-p">Paper inside</label><select id="jjb-p"><option value="book">Old book pages and light paper</option><option value="mix" selected>Mixed: copy paper, book pages, some card</option><option value="card">Mostly cardstock and heavy paper</option></select></div></div>
<div class="row2"><div class="field"><label for="jjb-k">Sheets per signature</label><select id="jjb-k"><option value="3">3 (12 page sides, thin)</option><option value="4">4 (16 page sides)</option><option value="5" selected>5 (20 page sides)</option><option value="6">6 (24 page sides)</option><option value="8">8 (32 page sides)</option></select></div>
<div class="field"><label for="jjb-f">How chunky will it get?</label><select id="jjb-f"><option value="0.8">Flat: writing and light collage</option><option value="0.55" selected>Some tags, pockets and tucks</option><option value="0.35">Very chunky: stuffed with ephemera</option></select></div></div>
</div><div class="result" aria-live="polite" id="jjb-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to turn an old book into a junk journal, step by step</h2>
<div class="gq-figs">{jjb_cards}</div>
<h2>What you need</h2>
<ul><li><strong>An old hardback book</strong> with a firm spine. Cloth-covered and gold-stamped covers look wonderful; avoid books with a loose or cracked spine.</li>
<li><strong>A craft knife and ruler</strong>, plus a cutting mat.</li>
<li><strong>Cardstock or fabric</strong> for the spine strip, and decorative paper to line the inside covers.</li>
<li><strong>Paper for the signatures:</strong> the book's own pages, copy paper, scrapbook paper, envelopes, maps. See the <a href="{href("junk-journal-supply-checklist.html")}">junk journal supply checklist</a> for what's free at home.</li>
<li><strong>Waxed thread or embroidery floss</strong>, a large needle and an awl or push pin for the holes.</li>
<li><strong>Glue:</strong> PVA or a glue stick for the papers.</li></ul>
<h2>Can I keep the book's pages instead?</h2>
<p>Yes, and it's quicker. Leave the text block in, then tear or cut out about every third page close to the spine to make room for bulk. Glue the remaining pages together in pairs or threes to make thicker, sturdier pages, and collage straight onto them. The spine won't close if you add too much, so remove more pages the more you plan to stuff in. The cut-out pages become ephemera: try <a href="{href("how-to-tea-stain-paper.html")}">tea staining them</a> or using them for <a href="{href("junk-journal-tags.html")}">tags</a>.</p>
<h2>How many signatures fit in a book cover?</h2>
<p>It depends on the spine width and on how much you'll add. Flat signatures of mixed paper with 5 folded sheets are each about 1/10 in thick, but a junk journal grows a lot once it's full of tags, pockets and tucks, so plan for only half to a third of the spine to be filled with paper at the start. The calculator does this for you. If you want more pages than the spine allows, make each signature thinner rather than adding more.</p>
<h2>Sewing signatures into a book spine</h2>
<p>Use a pamphlet stitch for each signature: three holes for books up to about 8 in tall, five for taller ones. Sew from the inside of the fold, out through the spine strip, and back, then tie off inside the fold so the knot doesn't show. Space the rows evenly across the spine so the signatures don't crowd. Want a thicker, more flexible spine? Our <a href="{href("bookbinding.html")}">bookbinding guide</a> covers the long stitch, and the <a href="{href("junk-journal-signature-calculator.html")}">signature calculator</a> plans pages and thread. Making the cover from scratch instead? See <a href="{href("how-to-make-a-junk-journal-cover.html")}">how to make a junk journal cover</a>.</p>
<h2>Ideas for filling it</h2>
<p>Pages, pockets and tags turn a bound book into a junk journal. Browse <a href="{href("junk-journal-page-ideas.html")}">junk journal page ideas</a>, <a href="{href("junk-journal-pockets.html")}">six easy pockets</a> and <a href="{href("junk-journal-ephemera-ideas.html")}">62 ephemera ideas</a>. New to it all? Start with <a href="{href("junk-journal-beginners.html")}">junk journaling for beginners</a>.</p>
<p class="note">Steps, calculator and drawings are our own. Method checked against Make:, Instructables, Book Riot, 101 Planners and Diary of a Journal Planner (29 Nov 2026). Paper sizes follow the usual 1/8 in cover overhang; signature thickness uses typical paper thicknesses, so signature counts are estimates.</p>
</div></div></section>'''
jjb_faq = [
    ("How do you make a junk journal from an old book?", "Cut the pages out along the inside hinges, keeping the cover. Glue a cardstock strip across the spine, fold paper into signatures a little smaller than the cover, and sew each signature to the spine with a pamphlet stitch. Then decorate and fill it."),
    ("What size paper do I need for a junk journal from a book?", "About 1/4 in smaller than the cover in both height and width (a 1/8 in overhang at the top, bottom and outer edge, plus a little room at the hinge), so a 6 x 9 in cover takes folded pages about 5.75 x 8.75 in, cut from sheets 11.5 x 8.75 in."),
    ("How many signatures can I put in a book junk journal?", "For a 1 in spine with mixed paper and 5 sheets per signature, about 4 to 6 if you'll add tags and pockets, or up to 8 for a flat journal, by our estimates. Thicker spines hold more."),
    ("Can you make a junk journal without removing the pages?", "Yes. Tear out about every third page near the spine to make room, glue the remaining pages together in pairs for strength, and collage straight onto them."),
    ("What kind of book is best for a junk journal?", "A hardback with a firm, uncracked spine and a cover you like, about 1 in thick or more. Old cloth-covered books, atlases and children's books are favourites."),
    ("How do you attach signatures to a book cover?", "Sew them to a cardstock or fabric strip glued inside the spine, with a pamphlet stitch through three or five holes per signature, one row of holes for each signature."),
]
SHOP_FOR["how-to-make-a-junk-journal-from-a-book.html"] = ["junk-journal-mega-bundle", "vintage-ephemera-pack", "tea-room-junk-journal-kit", "journaling-cards-3x4"]
page("how-to-make-a-junk-journal-from-a-book.html", "How to Make a Junk Journal From an Old Book (Step by Step)",
     "How to make a junk journal from an old book: six drawn steps to keep the cover and sew in your own signatures, plus a paper size and signature calculator.",
     jjb, jjb_faq, "Junk journal from an old book", app_name="Old book junk journal calculator")
