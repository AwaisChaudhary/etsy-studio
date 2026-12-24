# 24 Dec 2026 RECOVERY run 30: new blocks for /crochet-terms (CT30_*). Executed from build.py just before the crochet terms page.
# Sources (read 24 Dec 2026):
# US special stitch names and what they are made of: The Crochet Crowd "Crochet abbreviations guide" (rsc = reverse single crochet =
#   crab stitch; foundation sc / foundation dc; extended sc; spike sc; puff stitch "commonly used half double crochet"; N-dc popcorn;
#   V-stitch dc, ch, dc; shells; picot ch 3, sl st; linked dc). UK names apply the one-step rule given by Easy Crochet's
#   "UK to US crochet terms" table and Simply Crochet's (gathered.how) abbreviations page.
# Old UK hook numbers: Easy Crochet's hook table (G-6 4 mm = 8, H-8 5 mm = 6, J-10 6 mm = 4), which matches this site's size chart.
# UK yarn names: this site's yarn weight chart (Craft Yarn Council categories: DK = 3 light, aran with worsted = 4 medium,
#   chunky = 5 bulky, super chunky = 6 super bulky). 4 ply is a fine yarn usually swapped for US fingering or sport.

_CT30_SP = [
    ("Crab stitch, reverse single crochet (rsc, rev sc)", "Crab stitch, reverse double crochet (rev dc)", "Single crochet worked from left to right, for a corded edge"),
    ("Foundation single crochet (fsc)", "Foundation double crochet (fdc)", "Makes the chain and the first row at once"),
    ("Foundation double crochet (fdc)", "Foundation treble (ftr)", "The taller version: watch out, \"fdc\" means different stitches"),
    ("Extended single crochet (esc)", "Extended double crochet (edc)", "A single crochet with an extra chain step, a little taller"),
    ("Spike single crochet (spike sc)", "Spike double crochet, long dc", "Worked into a stitch one or more rows below"),
    ("Linked double crochet (ldc)", "Linked treble (ltr)", "Each stitch hooks through the one before, so there are no gaps"),
    ("5-dc popcorn (pc)", "5-tr popcorn", "Name changes with the stitch it is made of"),
    ("dc3tog cluster or bobble (cl, bo)", "tr3tog cluster or bobble", "Several part-made stitches finished together"),
    ("Puff stitch (puff, ps)", "Puff stitch", "Loops pulled up to about hdc (UK htr) height; the name stays the same"),
    ("V-stitch: dc, ch 1, dc in same st", "V-stitch: tr, ch 1, tr in same st", "Same shape, stitch names shift"),
    ("Shell: 5 dc in same st", "Shell: 5 tr in same st", "Same shape, stitch names shift"),
    ("Picot: ch 3, sl st in first ch", "Picot: ch 3, ss in first ch", "Same in both, only the slip stitch abbreviation differs"),
]
_sp_rows = "".join(f'<tr><td><strong>{e(a)}</strong></td><td><strong>{e(b)}</strong></td><td class="muted">{e(c)}</td></tr>' for a, b, c in _CT30_SP)

CT30_SPECIAL = f'''<div class="narrow prose"><h2 id="special">Special stitches in US and UK terms: crab stitch, popcorn, puff and more</h2>
<p>Special stitches follow the same one-step rule, because each is named after the stitch it is made from. A US <strong>reverse single crochet (crab stitch)</strong> is a UK <strong>reverse double crochet</strong>, and a US <strong>foundation single crochet (fsc)</strong> is a UK <strong>foundation double crochet (fdc)</strong>. Names that don't include a basic stitch, like puff stitch and picot, are the same in both.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">US terms</th><th scope="col">UK terms</th><th scope="col">Note</th></tr></thead><tbody>{_sp_rows}</tbody></table></div>
<p class="note" style="margin-top:12px">US names and what each stitch is made of follow The Crochet Crowd's abbreviation guide; the UK names apply the standard one-step shift (Easy Crochet's and Simply Crochet's US/UK tables). Popcorns, bobbles and clusters vary between designers, so always read the pattern's special stitch notes: they say exactly how many stitches and which kind.</p></div>
<div class="narrow prose"><h2 id="uk-words">UK yarn, hook and pattern words in US English</h2>
<p>A UK pattern also names yarn and hooks differently. <strong>DK</strong> is the same in both (US weight 3, light), <strong>aran</strong> sits with worsted in weight 4, and <strong>chunky</strong> means bulky. Older UK patterns may give hook numbers instead of millimetres.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">UK pattern says</th><th scope="col">US equivalent</th></tr></thead><tbody>
<tr><td><strong>4 ply</strong></td><td>A fine yarn, usually swapped for fingering or sport (weight 1 or 2): check the metres per 100 g</td></tr>
<tr><td><strong>DK</strong> (double knitting)</td><td>DK or light worsted (weight 3)</td></tr>
<tr><td><strong>Aran</strong></td><td>Worsted or aran (weight 4); aran is the thicker end, so swatch</td></tr>
<tr><td><strong>Chunky</strong> / <strong>super chunky</strong></td><td>Bulky (weight 5) / super bulky (weight 6)</td></tr>
<tr><td><strong>Old UK hook 8 / 6 / 4</strong></td><td>4 mm (G-6) / 5 mm (H-8) / 6 mm (J-10); see the <a href="@@HN@@">hook size chart</a> for the rest</td></tr>
<tr><td><strong>Tension</strong></td><td>Gauge</td></tr>
<tr><td><strong>Miss</strong></td><td>Skip</td></tr>
<tr><td><strong>Yarn round hook (yrh)</strong></td><td>Yarn over (yo)</td></tr>
<tr><td><strong>Make up</strong></td><td>Sew the pieces together and finish</td></tr>
<tr><td><strong>Work straight</strong></td><td>Work even: carry on with no increases or decreases</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Yarn weights follow the Craft Yarn Council categories on our <a href="@@YW@@">yarn weight chart</a>; old UK hook numbers follow Easy Crochet's hook table and our size chart. If a pattern gives the yarn's metres per ball, the <a href="@@YS@@">yarn substitution calculator</a> finds a match.</p></div>'''.replace("@@HN@@", href("hook-needle-sizes.html")).replace("@@YW@@", href("yarn-weights.html")).replace("@@YS@@", href("yarn-substitution-calculator.html"))

_CT30_ROWS = [[t[0] + (f" ({t[1]})" if t[1] else ""), t[2] + (f" ({t[3]})" if t[3] and t[3] != "—" else ""), 0] for t in D["terms"]]
_CT30_ROWS += [["Front post dc (FPdc)", "Front post treble (FPtr, rtrf)", 0], ["Back post dc (BPdc)", "Back post treble (BPtr, rtrb)", 0],
               ["sc2tog", "dc2tog", 0], ["hdc2tog", "htr2tog", 0], ["dc2tog", "tr2tog", 0]]
_CT30_ROWS += [[a, b, 1] for a, b, _ in _CT30_SP]
CT30_JS = json.dumps(_CT30_ROWS, ensure_ascii=False)

CT30_PRINT = '''<section style="padding-top:0" id="print"><div class="narrow prose"><h2>Printable US and UK crochet conversion chart</h2>
<p>Print the conversion on one page to keep with your hooks. Choose which column comes first (the terms your pattern uses), and whether to add the special stitches.</p></div>
<div class="narrow"><div class="tool"><div class="sheet">
<div class="field"><span class="label" id="ctp-d-l">My pattern uses</span><div class="seg" role="group" aria-labelledby="ctp-d-l" id="ctp-d"><button type="button" data-v="uk" aria-pressed="true">UK terms</button><button type="button" data-v="us" aria-pressed="false">US terms</button></div></div>
<div class="field"><span class="label" id="ctp-s-l">Include</span><div class="seg" role="group" aria-labelledby="ctp-s-l" id="ctp-s"><button type="button" data-v="basic" aria-pressed="false">Basic stitches</button><button type="button" data-v="all" aria-pressed="true">Basic + special stitches</button></div></div>
<div class="field"><span class="label" id="ctp-p-l">Paper</span><div class="seg" role="group" aria-labelledby="ctp-p-l" id="ctp-p"><button type="button" data-v="letter" aria-pressed="true">US letter</button><button type="button" data-v="a4" aria-pressed="false">A4</button></div></div>
<p><button type="button" class="btn" id="ctp-print">Print the chart</button></p>
</div><div class="result" aria-live="polite"><h3 id="ctp-h">Preview</h3><p class="sub" id="ctp-c1">UK pattern says = work this in US terms</p><ul class="kcs-list ctp-list" id="ctp-out"></ul></div></div>
<p class="note" style="margin-top:12px">The chart prints on its own, without the rest of this page. A pattern's own stitch key always wins.</p></div></section>'''

CT30_FAQ = [
    ("What is crab stitch in UK terms?", "Crab stitch is a US reverse single crochet (rsc), which is a UK reverse double crochet. It's worked from left to right (for right-handers) and makes a corded edge."),
    ("What is foundation single crochet in UK terms?", "A US foundation single crochet (fsc) is a UK foundation double crochet (fdc). Be careful: a US pattern's fdc is a foundation double crochet, which is a UK foundation treble."),
    ("Is aran yarn the same as worsted?", "They share Craft Yarn Council weight 4 (medium), so they often swap, but aran is the thicker end of the range. Check the metres per 100 g and make a gauge swatch."),
]
