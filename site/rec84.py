# 31 Dec 2026 RECOVERY run 84: improve /how-to-crochet-a-heart (exec'd from plan26.py just before its SHOP_FOR/page() call).
# Patches cht (page body) and cht_faq in place. Stitch map drawing, tables and wording are ours.
# Sources (read 31 Dec 2026): Hooked on Homemade Happiness "Crochet heart motifs (in 3 sizes)" (mod. 10 Sep 2026: US terms, worsted,
# 5 mm hook; one-round magic ring hearts: ch 3/3 tr/3 dc/ch 1/tr/ch 1 ... about 2.5 in; ch 2/3 dc/3 hdc/ch 1/dc ... about 2 in;
# ch 1/3 hdc/3 sc/ch 1/hdc ... about 1.5 in; ch 4 ring can replace the magic ring); Sarah Maker "Crochet heart pattern" (upd. 31 Jan
# 2025: US terms, magic ring round 1 is the mini heart, more rounds make it bigger; puffy heart = two hearts sewn round polyfill;
# ch 4 ring leaves a small hole; hook a size or two smaller for firmer fabric); B.Hooked "Amigurumi heart" (upd. 13 Jan 2025: two
# humps 6-12-18 sc then plain rounds, joined to 36, decreased 6 every other round, stuffed near the end, about 30 yd worsted, 3.5 mm);
# Crochet 365 Knit Too "Amigurumi heart" (upd. 16 Dec 2024: same hump-join-decrease build in super bulky, 5 x 5 in, gap between humps
# sewn with a tail). Sizes, yarn, time and the problems table are our estimates/guidance, labelled.
_N84, _B84, _T84, _G84 = "#1f2a44", "#b8326a", "#2f8f8a", "#9a6c00"


def _tx84(x, y, t, s=17, a="middle", f=_N84, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _map84_svg():
    """Symbol stitch map of the one-round magic ring heart (US terms), stitches radiating from the ring."""
    cx, cy, r0 = 250, 215, 34
    seq = [("ch3", 108), ("tr", 125), ("tr", 145), ("tr", 165), ("dc", 190), ("dc", 210), ("dc", 230), ("ch1", 250), ("TR", 270),
           ("ch1", 290), ("dc", 310), ("dc", 330), ("dc", 350), ("tr", 375), ("tr", 395), ("tr", 415), ("ch3", 432)]
    s = '<rect width="640" height="440" fill="#fff"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r0}" fill="none" stroke="{_N84}" stroke-width="3"/>'
    for kind, a in seq:
        c, sn = _m.cos(_m.radians(a)), -_m.sin(_m.radians(a))
        x0, y0 = cx + r0 * c, cy + r0 * sn
        if kind.startswith("ch"):
            n = 3 if kind == "ch3" else 1
            for i in range(n):
                rr = r0 + 14 + i * 22
                s += (f'<ellipse cx="{cx + rr * c:.1f}" cy="{cy + rr * sn:.1f}" rx="10" ry="6" fill="none" stroke="{_G84}" stroke-width="3" '
                      f'transform="rotate({-a:.1f} {cx + rr * c:.1f} {cy + rr * sn:.1f})"/>')
            continue
        L = 150 if kind == "TR" else (128 if kind == "tr" else 92)
        col = _B84 if kind in ("tr", "TR") else _T84
        x1, y1 = cx + (r0 + L) * c, cy + (r0 + L) * sn
        s += f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="{6 if kind == "TR" else 4}" stroke-linecap="round"/>'
        bars = 2 if kind in ("tr", "TR") else 1
        for b in range(bars):
            d = r0 + L * (0.45 + 0.17 * b)
            mx, my = cx + d * c, cy + d * sn
            px, py = -sn * 9, c * 9
            s += f'<line x1="{mx - px:.1f}" y1="{my - py:.1f}" x2="{mx + px:.1f}" y2="{my + py:.1f}" stroke="{col}" stroke-width="3"/>'
    # slip stitch at the top of the ring
    s += f'<circle cx="{cx}" cy="{cy - r0}" r="7" fill="{_N84}"/>'
    # labels
    s += _tx84(cx, 428, "point: ch 1, 1 tr, ch 1", 24, "middle", _B84)
    s += _tx84(300, 32, "start + end at the top: ch 3 ... ch 3, sl st", 23, "middle", _G84)
    # legend
    lx = 470
    s += f'<rect x="{lx - 14}" y="120" width="190" height="210" rx="10" fill="#faf6ee" stroke="#e5dccb"/>'
    s += f'<ellipse cx="{lx + 10}" cy="150" rx="10" ry="6" fill="none" stroke="{_G84}" stroke-width="3"/>' + _tx84(lx + 34, 156, "chain", 21, "start")
    s += f'<line x1="{lx + 10}" y1="176" x2="{lx + 10}" y2="214" stroke="{_T84}" stroke-width="4"/><line x1="{lx + 1}" y1="195" x2="{lx + 19}" y2="195" stroke="{_T84}" stroke-width="3"/>' + _tx84(lx + 34, 201, "double (dc)", 21, "start")
    s += (f'<line x1="{lx + 10}" y1="230" x2="{lx + 10}" y2="276" stroke="{_B84}" stroke-width="4"/><line x1="{lx + 1}" y1="246" x2="{lx + 19}" y2="246" stroke="{_B84}" stroke-width="3"/>'
          f'<line x1="{lx + 1}" y1="258" x2="{lx + 19}" y2="258" stroke="{_B84}" stroke-width="3"/>') + _tx84(lx + 34, 258, "treble (tr)", 21, "start")
    s += f'<circle cx="{lx + 10}" cy="300" r="6" fill="{_N84}"/>' + _tx84(lx + 34, 306, "slip stitch", 21, "start")
    s += _tx84(lx + 76, 350, "US terms", 20, "middle", "#4a5470", "500")
    return ('<figure class="ts-fig" style="margin:16px 0"><svg viewBox="0 0 640 440" role="img" aria-label="Stitch map of the magic ring heart: '
            'all stitches go into one ring. Going round from the top: chain 3, 3 trebles, 3 doubles, chain 1, one treble for the point at the bottom, '
            'chain 1, 3 doubles, 3 trebles, chain 3 and a slip stitch at the top">' + s +
            '</svg><figcaption class="note">Our stitch map: every stitch goes into the one ring. Tall stitches make the bumps, '
            'shorter ones slope to the point, and pulling the tail folds the top in.</figcaption></figure>')


_ch84_map = '''<h2 id="stitch-map">Mini heart stitch map (and US vs UK terms)</h2>
<p><strong>Short answer:</strong> the mini heart on this page is written in <strong>US terms</strong>. In UK terms, read every <em>treble</em> as a <strong>double treble (dtr)</strong> and every <em>double</em> as a <strong>treble (tr)</strong>. The pattern writer above switches the terms for you.</p>
''' + _map84_svg() + '''
<p>Count it like this: 3 tall stitches, 3 shorter ones, then the point, then the same again in reverse. That's 13 stitches and 4 chain spaces in one ring. If your heart is lopsided, it's almost always a miscount on one side.</p>
<h3 id="mini-sizes">Three mini hearts from the same ring</h3>
<p>Swap every stitch for the next shorter one and the same one-round heart comes out smaller. Hooked on Homemade Happiness gives all three in worsted yarn with a 5 mm hook:</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Mini heart</th><th scope="col">Into the ring (US terms)</th><th scope="col">About</th></tr></thead><tbody>
<tr><td>Large</td><td>ch 3, 3 tr, 3 dc, ch 1, tr, ch 1, 3 dc, 3 tr, ch 3, sl st</td><td>2.5 in (6.5 cm)</td></tr>
<tr><td>Medium</td><td>ch 2, 3 dc, 3 hdc, ch 1, dc, ch 1, 3 hdc, 3 dc, ch 2, sl st</td><td>2 in (5 cm)</td></tr>
<tr><td>Small</td><td>ch 1, 3 hdc, 3 sc, ch 1, hdc, ch 1, 3 sc, 3 hdc, ch 1, sl st</td><td>1.5 in (4 cm)</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">A smaller hook makes each one about a fifth smaller (the writer above assumes a 4 mm hook in worsted). Thinner yarn gives a smaller heart, thicker yarn a bigger one.</p>
'''

_ch84_compare = '''<h2 id="which-heart">Which crochet heart should I make?</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Heart</th><th scope="col">How it's made</th><th scope="col">Size</th><th scope="col">Skill</th><th scope="col">Best for</th></tr></thead><tbody>
<tr><td>Mini heart</td><td>One round into a magic ring</td><td>Set by the yarn (1.5 to 3.5 in)</td><td>Beginner</td><td>Cards, garlands, class valentines</td></tr>
<tr><td>Bigger round heart</td><td>The mini heart plus 1 or 2 rounds around it</td><td>About 3 to 4 in in worsted</td><td>Advanced beginner</td><td>Appliques, bookmarks</td></tr>
<tr><td>Flat heart in rows</td><td>Rows from the point up, split for the bumps (our writer)</td><td>Any size</td><td>Beginner who knows increases</td><td>Coasters, cushion fronts, exact sizes</td></tr>
<tr><td>Puffy heart</td><td>Two flat hearts joined round a little stuffing</td><td>Any size</td><td>Beginner</td><td>Ornaments, keyrings</td></tr>
<tr><td>Amigurumi heart</td><td>Two bumps in the round, joined and decreased to a point</td><td>About 2 to 5 in</td><td>Knows amigurumi</td><td>Plush gifts, stress balls</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Our comparison. Sizes are estimates in worsted unless stated.</p>
<h2 id="puffy">How to make a puffy or amigurumi heart</h2>
<p><strong>Short answer:</strong> the easy way is two flat hearts the same size, laid wrong sides together and joined with single crochet round the edge, adding a little stuffing before you close the last inch. The amigurumi way makes the two bumps as small balls, joins them and decreases to a point.</p>
<p>The amigurumi build, as used by B.Hooked and Crochet 365 Knit Too (US terms, single crochet in a spiral):</p>
<ol><li><strong>Two bumps:</strong> magic ring with 6 sc; 2 sc in each (12); (sc, 2 sc) around (18); then 3 or 4 plain rounds of 18. Fasten off the first bump; keep the second on the hook.</li>
<li><strong>Join:</strong> lay the bumps side by side and sc round the first bump, then round the second: 36 stitches in one round.</li>
<li><strong>Shape the point:</strong> lose 6 stitches every other round (30, 24, 18, 12), sewing the little gap between the bumps closed with a tail.</li>
<li><strong>Stuff and close:</strong> stuff firmly at 12 stitches, sc2tog round to 6, cinch the hole shut and weave the end inside.</li></ol>
<p>In worsted cotton with a 3.5 mm hook that's about 30 yards and under an hour (B.Hooked); in super bulky chenille it grows to about 5 in (Crochet 365 Knit Too). Use a hook small enough that the stuffing doesn't show through. For toys for babies, see our <a href="@@SAFE@@">safety eyes guide</a> and embroider any face instead.</p>
'''

_ch84_proj = '''<h2 id="valentines">Valentine's heart projects: how many, how much yarn</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Project</th><th scope="col">Hearts</th><th scope="col">Worsted yarn</th><th scope="col">Time</th></tr></thead><tbody>
<tr><td>Card topper or gift tag</td><td>1 mini</td><td>about 3 yd</td><td>5 to 10 min</td></tr>
<tr><td>Class valentines for 25 children</td><td>25 minis</td><td>about 75 to 90 yd (half a 100 g skein)</td><td>2 to 3 hours</td></tr>
<tr><td>6 ft garland, hearts 2 in apart</td><td>about 17 minis</td><td>about 55 yd, plus twine or a chain cord</td><td>1.5 to 2 hours</td></tr>
<tr><td>Heart coaster set of 4</td><td>4 flat hearts, 4.5 in, cotton</td><td>about 60 to 80 yd</td><td>1.5 to 2.5 hours</td></tr>
<tr><td>Puffy keyring heart</td><td>2 flat 3 in hearts, or 1 amigurumi heart</td><td>about 20 to 30 yd</td><td>30 to 60 min</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Our estimates for a steady beginner. For your own yarn, size and number, use the writer at the top of the page.</p>
<p>To fix a heart to a card, a dot of craft glue or two stitches with the tail is enough. For a keyring, chain 8 from the top dip, slip stitch back to make a loop, and thread it onto a split ring.</p>
'''

_ch84_fix = '''<h2 id="problems">Why doesn't my crochet heart look like a heart?</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>The top won't dip</td><td>Ring not pulled tight, or stitches not worked over the tail</td><td>Pull the short end firmly before you fasten off</td></tr>
<tr><td>A hole in the middle</td><td>A chain-4 ring instead of a magic ring</td><td>Fine for a garland; use a <a href="@@MR@@">magic ring</a> for a closed centre</td></tr>
<tr><td>Round or blunt point</td><td>The point stitch isn't between two chain 1s, or too short</td><td>Check the ch 1, tr, ch 1; in the edging, put 3 sc in the point</td></tr>
<tr><td>Lopsided</td><td>One side has an extra or missing stitch</td><td>Count 3 tall + 3 short each side (mini); rows grow by exactly 2 (flat)</td></tr>
<tr><td>Flat heart curls or cups</td><td>Tight tension or too small a hook</td><td>Go up a hook size, or <a href="@@BL@@">block it</a> flat</td></tr>
<tr><td>Edging ruffles</td><td>Too many stitches round the curves</td><td>Skip a stitch now and then round the bumps</td></tr>
<tr><td>Edging pulls in</td><td>Too few stitches round the curves</td><td>Work 2 sc into some stitches on the bumps</td></tr>
<tr><td>The heart comes undone</td><td>Tail not secured (slippery acrylic or cotton)</td><td>Weave the starting tail in two directions after pulling it tight</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Our own guidance, drawn from the sources in the box below.</p>
'''

_ch84_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> the mini heart and its smaller versions were checked against '
             'Hooked on Homemade Happiness and Sarah Maker (both US terms), and earlier against EasyCrochet, Treasurie, Red Ted Art and Mary Maxim. The amigurumi '
             'build was checked against B.Hooked and Crochet 365 Knit Too. Gauge for the writer comes from the Craft Yarn Council single crochet ranges. Sizes, yarn, '
             'times, the comparison and the problems table are our own estimates and guidance. The stitch map, tables and writer are ours. Last checked 31 December 2026.</div>\n')

# 0. size estimate for the mini heart in worsted: 1.75 in -> about 2 in (sources: 2.5 in with a 5 mm hook)
cht = cht.replace("a heart about 1.75 in (4.5 cm) wide in worsted yarn, by our estimates.",
                  "a heart about 2 in (5 cm) wide in worsted yarn with a 4 mm hook, or about 2.5 in with a 5 mm hook. These are US terms.")
cht = cht.replace("<td>1.25 to 2.5 in</td>", "<td>1.5 to 3.5 in</td>")
# 1. updated line + jump links after the quick answer
_q = cht.index('</div>', cht.index('<div class="quick">')) + 6
cht = cht[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 31 December 2026. Also on this page: '
                  '<a href="#stitch-map">stitch map and US/UK terms</a>, <a href="#which-heart">which heart to make</a>, '
                  '<a href="#puffy">puffy and amigurumi hearts</a>, <a href="#valentines">Valentine\'s projects</a> and '
                  '<a href="#problems">problems and fixes</a>.</p>') + cht[_q:]
# 2. stitch map after the steps, before "What you need"
_i = cht.index('<h2>What you need</h2>')
cht = cht[:_i] + _ch84_map + cht[_i:]
# 3. comparison + puffy after the sizes paragraph (replace the old one-line puffy remark)
_old = cht[cht.index('<p>Mini heart sizes are our estimates'):cht.index('<h2>Why doesn')]
cht = cht.replace(_old, '<p class="note">Our estimates with the hook one size down from the yarn label.</p>\n' + _ch84_compare.replace("@@SAFE@@", href("safety-eyes-size-chart.html")))
# 4. problems table replaces the old list
_a = cht.index('<h2>Why doesn')
_b = cht.index('<h2>Valentine')
cht = cht[:_a] + _ch84_fix.replace("@@MR@@", href("how-to-crochet-magic-ring.html")).replace("@@BL@@", href("how-to-block-knitting-crochet.html")) + _ch84_proj + cht[_b:]
cht = cht.replace("<h2>Valentine's crochet heart ideas</h2>", "<h2>More Valentine's heart ideas</h2>")
# 5. how-we-checked box replaces the old note
_a = cht.index('<p class="note">Steps, writer and drawings are our own.')
_b = cht.index('</p>', _a) + 4
cht = cht[:_a] + _ch84_box + cht[_b:]
assert all(x in cht for x in ('id="stitch-map"', 'id="which-heart"', 'id="puffy"', 'id="valentines"', 'id="problems"', "Updated 31 December 2026", "Last checked 31 December 2026", "These are US terms"))
assert "@@" not in cht and "1.75 in" not in cht

cht_faq[:] = [(q, a.replace("About 1.75 in (4.5 cm) wide in worsted yarn with a 4 mm hook, about 1.25 in in DK and about 2.5 in in chunky, by our estimates.",
                            "About 2 in (5 cm) wide in worsted yarn with a 4 mm hook and about 2.5 in with a 5 mm hook; about 1.5 in in DK and 2.75 in in chunky, by our estimates."))
              for q, a in cht_faq]
cht_faq += [
    ("Is the crochet heart pattern in US or UK terms?", "US terms. In UK terms the mini heart is: magic ring, ch 3, 3 dtr, 3 tr, ch 1, 1 dtr, ch 1, 3 tr, 3 dtr, ch 3, slip stitch into the ring. The writer on this page can show every pattern in UK terms."),
    ("How do you make a puffy crochet heart?", "Make two flat hearts the same size, put them wrong sides together and single crochet through both layers round the edge, adding a little stuffing before you close the last inch. For an amigurumi heart, crochet two small balls for the bumps, join them in one round of 36 and decrease to a point, stuffing as you go."),
    ("How many crochet hearts can you make from one skein?", "A mini heart takes about 3 yards of worsted, so a 100 g skein of about 200 yards makes around 60, by our estimates. A 4 in flat heart takes roughly 10 to 15 yards, so about 13 to 20 per skein."),
    ("How do you crochet a smaller heart?", "Use the same one-round recipe with shorter stitches: ch 2, 3 dc, 3 hdc, ch 1, dc, ch 1, 3 hdc, 3 dc, ch 2 for a medium heart, or ch 1, 3 hdc, 3 sc, ch 1, hdc, ch 1, 3 sc, 3 hdc, ch 1 for a small one. Thinner yarn and a smaller hook make it smaller still."),
]
