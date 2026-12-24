# 24 Dec 2026 RECOVERY run 29: new blocks for /hook-needle-sizes (HN29_*) and /knitting-abbreviations (KA29_*).
# Executed from build.py just before the hook and needle page (KA29 blocks need KA, built later, so ka29() is called on the abbreviations page).
# All drawings are our own SVG. Sources (read 23-24 Dec 2026):
# Japanese knitting needles 0-15 = 2.1 to 6.6 mm in 0.3 mm steps: Sarah Maker "Knitting needle sizes" and Sheep and Stitch
#   "Knitting needle sizes conversion chart" (both tables agree).
# Japanese crochet hooks 1/0 to 10/0 and jumbo mm sizes: Ronique "Size comparison" table; Tulip hook listings (Artbeads) agree for 7/0 = 4 mm and 8/0 = 5 mm.
# Beginner sizes: Craft Yarn Council worsted ranges (needles 4.5-5.5 mm, hook 5.5-6.5 mm), as in this page's weight table.
# Pattern phrases: Knit Picks glossary ("work even" = keep the established pattern with no increases or decreases),
#   This is Knit "At the same time" (two sets of shaping worked together; write the rows out and tick them off). Other phrase wording is ours.


def _hn_near(mm, col):
    """Nearest US size (col 1 = needle, 3 = hook) in D['sizes'] for a mm size."""
    best = None
    for s in D["sizes"]:
        v = float(s[0][:-3]); us = s[col]
        if us == "—":
            continue
        d = abs(v - mm)
        if best is None or d < best[0]:
            best = (d, us, v)
    d, us, v = best
    lab = ("US " + us) if col == 1 else (("US " + us) if us[0].isdigit() else us)
    if mm < v - 0.3:
        return f'smaller than {lab} <span class="muted">({("%g" % v)} mm)</span>'
    if d < 0.01:
        return f"<strong>{lab}</strong>"
    return f'close to {lab} <span class="muted">({("%g" % v)} mm)</span>'


_JPN = [(n, round(2.1 + 0.3 * n, 1)) for n in range(16)]
_JPH = [("1/0", 1.8), ("2/0", 2.0), ("3/0", 2.3), ("4/0", 2.5), ("5/0", 3.0), ("6/0", 3.5), ("7/0", 4.0), ("7.5/0", 4.5), ("8/0", 5.0), ("9/0", 5.5), ("10/0", 6.0),
        ("Jumbo 7 mm", 7.0), ("Jumbo 8 mm", 8.0), ("Jumbo 10 mm", 10.0), ("Jumbo 12 mm", 12.0), ("Jumbo 15 mm", 15.0)]
_jpn_rows = "".join(f'<tr><td><strong>Japanese {n}</strong></td><td>{mm:g} mm</td><td>{_hn_near(mm, 1)}</td></tr>' for n, mm in _JPN)
_jph_rows = "".join(f'<tr><td><strong>{n}</strong></td><td>{mm:g} mm</td><td>{_hn_near(mm, 3) if mm < 12 else ("P/Q" if mm == 15 else "—")}</td></tr>' for n, mm in _JPH)

HN29_JP = f'''<h2 id="japanese">Japanese knitting needle and crochet hook sizes</h2>
<p>Japanese needle numbers go up in 0.3 mm steps from <strong>size 0 = 2.1 mm</strong> to <strong>size 15 = 6.6 mm</strong>, so a Japanese 8 is 4.5 mm (US 7). Japanese crochet hooks are written as "number/0": <strong>7/0 is 4 mm</strong> (a G-6) and <strong>8/0 is 5 mm</strong> (an H-8). Above 10/0 (6 mm) Japanese hooks are simply sold as jumbo hooks in mm.</p>
</div><div class="narrow"><div class="row2 hn-jp"><div class="tbl-wrap"><table><caption>Knitting needles</caption><thead><tr><th scope="col">Japan</th><th scope="col">Metric</th><th scope="col">US needle</th></tr></thead><tbody>{_jpn_rows}</tbody></table></div>
<div class="tbl-wrap"><table><caption>Crochet hooks</caption><thead><tr><th scope="col">Japan</th><th scope="col">Metric</th><th scope="col">US hook</th></tr></thead><tbody>{_jph_rows}</tbody></table></div></div>
<p class="note" style="margin-top:12px">Needle sizes from Sarah Maker's and Sheep and Stitch's needle charts (they agree). Hook sizes from Ronique's Japanese size table; Tulip's hook listings agree for 7/0 and 8/0. Many Japanese sizes fall between US sizes, so follow the mm size and swatch: a 0.1 to 0.2 mm difference rarely matters, but check your gauge on a garment.</p></div>
<div class="narrow prose"><p><strong>Following a Japanese pattern?</strong> The hook or needle is usually given as both the number and the mm size, for example "7/0 (4.0 mm)". Use the mm size with any brand, and use our <a href="@@YW@@">yarn weight chart</a> to match the yarn: Japanese patterns often give the yarn as grams and metres per ball rather than a weight name.</p>'''

HN29_BEG = '''<h2 id="beginners">What size hook or needles should a beginner start with?</h2>
<p>Start with <strong>worsted (weight 4) yarn in a light, plain colour</strong> and a <strong>5.5 mm (I-9) crochet hook</strong> or <strong>5 mm (US 8) knitting needles</strong>. Those sizes sit inside the Craft Yarn Council's ranges for worsted, the stitches are big enough to see, and almost every beginner pattern is written for them.</p>
<ul><li><strong>First crochet hooks:</strong> a 5 mm (H-8) and a 5.5 mm (I-9) cover most worsted patterns; add a 4 mm (G-6) for amigurumi and DK yarn. An aluminium or ergonomic hook is a good first buy.</li>
<li><strong>First knitting needles:</strong> 5 mm (US 8) bamboo or wooden straights, 10 in (25 cm) long, for scarves and dishcloths; the grip stops stitches sliding off. A 16 in (40 cm) circular in the same size is the next buy, for hats.</li>
<li><strong>Avoid at first:</strong> very thin needles (under 3.5 mm), slippery or fuzzy yarn, and very dark yarn, because the stitches are hard to see.</li>
<li><strong>Buying a set?</strong> A set that runs 2.25 to 6 mm (B-1 to J-10) covers nearly every yarn from fingering to worsted. You only need jumbo sizes for chunky blankets.</li></ul>'''

_GAUGE = [2, 2.25, 2.5, 2.75, 3, 3.25, 3.5, 3.75, 4, 4.5, 5, 5.5, 6, 6.5, 7, 8, 9, 10]


def _hn_gauge_svg():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 136" width="180mm" height="136mm" role="img" aria-label="Printable needle and hook size gauge: 18 bars drawn at actual width from 2 mm to 10 mm, labelled with metric and US sizes, and a 10 centimetre check line.">',
         '<rect x="0.3" y="0.3" width="179.4" height="135.4" rx="4" fill="#fff" stroke="#1f2a44" stroke-width="0.4"/>',
         '<text x="90" y="7" text-anchor="middle" font-size="3.6" font-weight="700" fill="#1f2a44">Purl &amp; Paper hook and needle gauge</text>']
    lk = {float(r[0][:-3]): r for r in D["sizes"]}
    for row, sizes in enumerate((_GAUGE[:9], _GAUGE[9:])):
        gap = 10.5 if row == 0 else 8.4
        total = sum(sizes) + gap * (len(sizes) - 1)
        x = (180 - total) / 2
        y0 = 18 + row * 56
        for mm in sizes:
            r = lk.get(mm)
            cx = x + mm / 2
            s.append(f'<rect x="{x:.2f}" y="{y0}" width="{mm}" height="34" fill="#1f2a44"/>')
            s.append(f'<text x="{cx:.2f}" y="{y0 - 2.5}" text-anchor="middle" font-size="3" font-weight="700" fill="#b8326a">{mm:g}</text>')
            if r:
                s.append(f'<text x="{cx:.2f}" y="{y0 + 39}" text-anchor="middle" font-size="2.5" fill="#1f2a44">{"US " + r[1] if r[1] != "—" else ""}</text>')
                s.append(f'<text x="{cx:.2f}" y="{y0 + 43}" text-anchor="middle" font-size="2.5" fill="#2f8f8a">{r[3] if r[3] != "—" else ""}</text>')
            x += mm + gap
    s.append('<text x="6" y="50" font-size="2.6" fill="#1f2a44" transform="rotate(-90 6 50)">mm</text>')
    s.append('<path d="M40 126h100" stroke="#1f2a44" stroke-width="0.5"/>' + "".join(f'<path d="M{40 + i * 10} {123 if i % 5 else 121.5}v5" stroke="#1f2a44" stroke-width="0.4"/>' for i in range(11)))
    s.append('<text x="90" y="133" text-anchor="middle" font-size="2.8" fill="#1f2a44">This line must measure exactly 10 cm. Top: mm. Then US needle, then US hook (teal).</text>')
    s.append('</svg>')
    return "".join(s)


HN29_GAUGE = f'''<h2 id="gauge">Printable needle and hook size gauge</h2>
<p>No needle gauge to hand? Print this one at <strong>actual size</strong> and lay the shaft of your hook or needle on the black bars: the right size is the bar that your shaft just covers, with no black showing at either side. It tells sizes about 0.25 mm apart, which is enough to sort a tin of unmarked hooks.</p>
</div><div class="narrow"><figure class="ts-fig hn-gauge" id="hng-fig">{_hn_gauge_svg()}<figcaption class="note">Our drawing, at actual size when printed at 100%.</figcaption></figure>
<p style="margin-top:12px"><button type="button" class="btn" id="hng-print">Print the size gauge</button></p>
<p class="note">In the print box choose <strong>Actual size</strong> or <strong>100%</strong>, not "Fit to page", then check the 10 cm line with a ruler. If it is off, the bars are off by the same amount. Card stock lasts longer; a metal gauge or calipers are more exact for the half sizes.</p></div>
<div class="narrow prose">'''

HN29_FAQ = [
    ("What is a Japanese size 8 knitting needle in mm?", "A Japanese size 8 needle is 4.5 mm, the same as a US 7. Japanese needle sizes go up 0.3 mm a step, from size 0 (2.1 mm) to size 15 (6.6 mm)."),
    ("What is a 7/0 crochet hook?", "7/0 is a Japanese hook size: 4 mm, the same as a US G-6. An 8/0 is 5 mm (H-8) and a 10/0 is 6 mm (J-10)."),
    ("What size crochet hook should a beginner use?", "A 5.5 mm (I-9) or 5 mm (H-8) hook with smooth worsted (weight 4) yarn in a light colour. The stitches are easy to see and most beginner patterns use that yarn."),
]


# ---------------- KNITTING ABBREVIATIONS ----------------
_KA_BEG = {"k", "p", "st(s)", "St st", "g st", "rib", "CO", "BO", "k2tog", "ssk", "M1 / M1L", "kfb", "yo", "sl", "pm", "sm", "RS / WS", "rep", "rnd(s)", "*", "[ ] or ( )", "beg", "rem", "tog", "wyib / wyif", "dpn(s)"}


def ka29():
    global KA29_CS, KA29_JS, KA29_PH, KA29_FAQ
    rows = [[a, s, 1 if a in _KA_BEG else 0] for a, _, s, l, g, uk in KA]
    nb = sum(r[2] for r in rows)
    KA29_JS = json.dumps(rows, ensure_ascii=False)
    beg = ", ".join(f"<strong>{e(a)}</strong>" for a, *_ in KA if a in _KA_BEG)
    KA29_CS = f'''<section style="padding-top:0" id="cheat-sheet"><div class="narrow prose"><h2>Printable knitting abbreviations cheat sheet</h2>
<p>Beginner patterns mostly use the same {nb} abbreviations: {beg}. Print them on one page to keep in your project bag, or print the full list, or only the ones in the line you pasted into the decoder above.</p></div>
<div class="narrow"><div class="tool"><div class="sheet">
<div class="field"><span class="label" id="kcs-m-l">What to print</span><div class="seg" role="group" aria-labelledby="kcs-m-l" id="kcs-m"><button type="button" data-v="beg" aria-pressed="true">Beginner {nb}</button><button type="button" data-v="all" aria-pressed="false">All {len(rows)}</button><button type="button" data-v="pat" aria-pressed="false">Only my pattern line</button></div></div>
<div class="field"><span class="label" id="kcs-p-l">Paper</span><div class="seg" role="group" aria-labelledby="kcs-p-l" id="kcs-p"><button type="button" data-v="letter" aria-pressed="true">US letter</button><button type="button" data-v="a4" aria-pressed="false">A4</button></div></div>
<p><button type="button" class="btn" id="kcs-print">Print the cheat sheet</button></p>
</div><div class="result" aria-live="polite"><h3 id="kcs-h">Preview</h3><ul class="kcs-list" id="kcs-out"></ul></div></div>
<p class="note" style="margin-top:12px">Meanings are the same as in the list above. A pattern's own abbreviation key always wins.</p></div></section>'''
    KA29_PH = '''<h2 id="phrases">What do "work even", "as established" and "at the same time" mean?</h2>
<p>These pattern phrases trip up more knitters than any abbreviation. In short: <strong>work even</strong> means carry on with no increases or decreases, <strong>as established</strong> means keep repeating the pattern you have already set up, and <strong>at the same time</strong> means two sets of instructions run together.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">The pattern says</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td><strong>Work even</strong> (WE)</td><td>Keep working the stitch pattern you are in, with no increases or decreases, until the piece is the length given.</td></tr>
<tr><td><strong>As established</strong>, <strong>keeping patt correct</strong></td><td>Carry on the stitch pattern from the earlier rows. After shaping, line the stitches up with the ones below so the pattern still flows.</td></tr>
<tr><td><strong>Knit the knits and purl the purls</strong>, <strong>work sts as they appear</strong></td><td>Knit the stitches that look like a V and purl the ones with a bump. It keeps rib or seed-type patterns going without counting.</td></tr>
<tr><td><strong>At the same time</strong></td><td>Two shapings happen together, such as a neckline and an armhole. Read the whole section first, then write out the rows and mark what happens on each one.</td></tr>
<tr><td><strong>Reverse shaping</strong></td><td>Make the second piece as a mirror of the first: shape at the opposite edge, swap k2tog and ssk, and do bind offs on the other side's rows.</td></tr>
<tr><td><strong>Ending with a WS row</strong></td><td>Stop after a wrong-side row, so the next row you work is a right-side row.</td></tr>
<tr><td><strong>Every other row</strong>, <strong>alt rows</strong>, <strong>EOR</strong></td><td>Do it on one row, work the next row plain, then do it again: on rows 1, 3, 5 and so on.</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">"Work even" follows the Knit Picks glossary; the "at the same time" tip follows This is Knit's guide to it. The other explanations are our own wording of common pattern usage.</p></div>
<div class="narrow prose">'''
    KA29_FAQ = [
        ("What does work even mean in knitting?", "Keep working the stitch pattern you are already in, with no increases or decreases, until the piece reaches the length the pattern gives."),
        ("What does at the same time mean in a knitting pattern?", "Two sets of shaping happen together, for example a neckline and an armhole. Read the whole section first, then write out the rows and mark what happens on each one so you don't miss either."),
        ("Is there a printable knitting abbreviations cheat sheet?", "Yes. Our cheat sheet prints the beginner abbreviations, the full list, or only the ones in a line you paste into the decoder, on US letter or A4."),
    ]
