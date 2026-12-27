# 27 Dec 2026 RECOVERY run 51: /yarn-weights (YW51_*): which weight for which project, two strands held together,
# wraps-per-inch drawing, "how we checked" box, 4 FAQs. Executed from build.py right after yw_faq is defined.
# All drawings are our own SVG. Sources (read 27 Dec 2026):
#   Lion Brand support "Can I combine two strands of one weight to equal a larger weight?": 2 fingering ~ sport, 2 sport ~ worsted,
#     2 worsted ~ chunky to super bulky (lighter worsteds nearer chunky, heavier nearer super bulky); approximate, check gauge.
#   AllFreeCrochet "How to crochet with multiple strands of yarn": 2 lace = fingering or sport, 2 fingering = sport or DK,
#     2 sport = light worsted, 2 DK = worsted or heavy worsted, 2 worsted = bulky or super bulky, 2 bulky = super bulky,
#     3 worsted = super bulky; pull from inside and outside of one ball; fold strands through a hook gauge to pick a hook; swatch.
#   Elizabeth Smith Knits "Double stranding 101" (31 Jul 2020): double the pattern yardage; light vs heavy worsted differ; swatch.
#   Handy Little Me "Yarn weights beginner's guide" (modified 22 Oct 2026): medium (4) easiest to start, sometimes DK (3);
#     socks fingering/sport; hats worsted to super bulky; sweaters DK to bulky; blankets worsted to super bulky; dishcloths DK/worsted cotton.
#   The Woobles "Best yarn for amigurumi" (6 Feb 2023): light (3), medium (4) most common, bulky (5) for bigger, less detailed toys.
#   Craft Yarn Council Standard Yarn Weight System for the gauge/hook/needle ranges already on the page.
_N51, _B51, _T51, _G51, _C51 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#fbf8f1"


def _yw51_wpi_svg():
    # a pencil with yarn wrapped round it, a 1 inch bracket over 10 wraps
    s = f'<rect x="0" y="0" width="560" height="200" rx="12" fill="{_C51}"/>'
    s += f'<text x="280" y="28" font-size="15" text-anchor="middle" fill="{_N51}" font-weight="700" font-family="Inter,sans-serif">Count the wraps in one inch</text>'
    # pencil
    s += f'<rect x="70" y="96" width="400" height="26" rx="4" fill="#f6d77a" stroke="{_N51}" stroke-width="2"/>'
    s += f'<path d="M470 96 L512 109 L470 122 Z" fill="#f3e2c4" stroke="{_N51}" stroke-width="2" stroke-linejoin="round"/>'
    s += f'<path d="M500 105.5 L512 109 L500 112.5 Z" fill="{_N51}"/>'
    s += f'<rect x="50" y="96" width="22" height="26" rx="4" fill="#e7a3b9" stroke="{_N51}" stroke-width="2"/>'
    # wraps: 10 touching wraps from x=170 to x=330 (16 px each)
    for i in range(10):
        x = 170 + i * 16
        s += f'<rect x="{x}" y="90" width="15" height="38" rx="7" fill="{_B51}" stroke="#7a1f48" stroke-width="1.4"/>'
        s += f'<path d="M{x+3} 96 q4 13 0 26" stroke="#e98bb2" stroke-width="1.6" fill="none"/>'
    # loose tail
    s += f'<path d="M330 110 C350 140 380 150 410 168" stroke="{_B51}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    # bracket
    s += f'<path d="M170 76 V64 H330 V76" stroke="{_T51}" stroke-width="2.4" fill="none"/>'
    s += f'<text x="250" y="56" font-size="14" text-anchor="middle" fill="{_T51}" font-weight="700" font-family="Inter,sans-serif">1 inch (2.5 cm)</text>'
    for i in range(10):
        s += f'<text x="{177.5 + i*16}" y="146" font-size="10.5" text-anchor="middle" fill="{_N51}" font-family="Inter,sans-serif">{i+1}</text>'
    s += f'<text x="60" y="176" font-size="13" fill="{_N51}" font-family="Inter,sans-serif">10 wraps = worsted (4). Wraps touch, no gaps, no overlaps, not stretched.</text>'
    return ('<figure class="co-fig"><svg viewBox="0 0 560 200" role="img" aria-label="Yarn wrapped ten times round a pencil, the wraps touching side by side, '
            'with a bracket showing that the ten wraps fill one inch. Ten wraps per inch is worsted weight.">' + s +
            '</svg><figcaption class="note">Our drawing. Count over 2 in and halve it for a truer number.</figcaption></figure>')


def _yw51_strand_svg():
    # cross-sections: two thin circles side by side vs one bigger circle of the same total area
    rows = [("2 strands of DK (3)", "about worsted or aran (4)", 13, 18.4), ("2 strands of worsted (4)", "about bulky to super bulky (5 to 6)", 16, 22.6)]
    s = f'<rect x="0" y="0" width="560" height="270" rx="12" fill="{_C51}"/>'
    s += f'<text x="280" y="28" font-size="15" text-anchor="middle" fill="{_N51}" font-weight="700" font-family="Inter,sans-serif">Two strands together, seen end on</text>'
    for k, (a, b, r1, r2) in enumerate(rows):
        y = 75 + k * 78
        s += f'<circle cx="{130}" cy="{y}" r="{r1}" fill="{_T51}" stroke="{_N51}" stroke-width="1.6"/>'
        s += f'<circle cx="{130 + 2*r1}" cy="{y}" r="{r1}" fill="{_T51}" stroke="{_N51}" stroke-width="1.6"/>'
        s += f'<text x="{130 + r1}" y="{y + r1 + 20}" font-size="12" text-anchor="middle" fill="{_N51}" font-family="Inter,sans-serif">{a}</text>'
        s += f'<text x="260" y="{y + 6}" font-size="22" text-anchor="middle" fill="{_N51}" font-family="Inter,sans-serif">≈</text>'
        s += f'<circle cx="370" cy="{y}" r="{r2}" fill="{_G51}" stroke="{_N51}" stroke-width="1.6"/>'
        s += f'<text x="370" y="{y + r2 + 18}" font-size="12" text-anchor="middle" fill="{_N51}" font-family="Inter,sans-serif">{b}</text>'
    s += f'<text x="280" y="232" font-size="13" text-anchor="middle" fill="{_N51}" font-family="Inter,sans-serif">Held together, yarn gets about <tspan font-weight="700">1.4 times</tspan> as thick, not 2 times,</text>'
    s += f'<text x="280" y="251" font-size="13" text-anchor="middle" fill="{_N51}" font-family="Inter,sans-serif">so it usually jumps one weight, sometimes two.</text>'
    return ('<figure class="co-fig"><svg viewBox="0 0 560 270" role="img" aria-label="End-on view of yarn. Two small circles for two strands of DK roughly equal one '
            'larger circle for worsted or aran; two strands of worsted roughly equal one bulky to super bulky strand. Held together, the yarn is about 1.4 times as thick.">' + s +
            '</svg><figcaption class="note">Our drawing, roughly to scale by area. Real yarns squash and fluff up, so swatch.</figcaption></figure>')


YW51_PROJ = [
    ("Your first project", "Worsted (4), or DK (3)", "A smooth, light-coloured worsted with a 5 to 5.5 mm hook or 5 mm needles", None, None),
    ("Blanket or throw", "Worsted (4) to super bulky (6)", "Worsted for a classic blanket; bulky or super bulky to finish fast", "blanket-size-calculator.html", "blanket size calculator"),
    ("Hat", "Worsted (4) to super bulky (6)", "Worsted, or bulky for a quick chunky beanie", "hat-size-chart.html", "hat size chart"),
    ("Scarf or cowl", "DK (3) to super bulky (6)", "Worsted or bulky", "scarf-size-chart.html", "scarf size chart"),
    ("Socks", "Fingering (1) or sport (2)", "Fingering (sock yarn) with some nylon for wear", "sock-size-chart.html", "sock size chart"),
    ("Sweater or cardigan", "DK (3) to bulky (5)", "DK or worsted; thinner drapes better", "sweater-size-calculator.html", "sweater size calculator"),
    ("Dishcloth", "Cotton DK (3) or worsted (4)", "Worsted cotton: it soaks up water and doesn't melt", "how-to-crochet-a-dishcloth.html", "how to crochet a dishcloth"),
    ("Amigurumi toy", "DK (3), worsted (4) or bulky (5)", "Worsted with a hook 1 or 2 sizes smaller than the label, so stuffing can't show", "amigurumi.html", "amigurumi guide"),
    ("Baby clothes", "Fine (2) or DK (3)", "Soft, machine-washable DK", None, None),
    ("Shawl or lace wrap", "Lace (0) to DK (3)", "Fingering, worked on bigger needles than the label says", None, None),
]
_yw51_rows = "".join(
    f'<tr><td><strong>{e(p)}</strong></td><td>{e(w)}</td><td>{e(g)}{(" (" + f"<a href=\"{href(f)}\">{e(n)}</a>" + ")") if f else ""}</td></tr>'
    for p, w, g, f, n in YW51_PROJ)

YW51_STR = [
    ("2 strands of lace (0)", "Fingering (1) or sport (2)"),
    ("2 strands of fingering (1)", "Sport (2) or DK (3)"),
    ("2 strands of sport (2)", "Light worsted to worsted (3 to 4)"),
    ("2 strands of DK (3)", "Worsted or aran (4)"),
    ("2 strands of worsted (4)", "Bulky (5) to super bulky (6)"),
    ("2 strands of bulky (5)", "Super bulky (6)"),
    ("3 strands of worsted (4)", "Super bulky (6)"),
]
_yw51_srows = "".join(f'<tr><td><strong>{e(a)}</strong></td><td>{e(b)}</td></tr>' for a, b in YW51_STR)

YW51_PROJECTS = f'''<h2 id="projects">Which yarn weight should I use for my project?</h2>
<p>Start with the weight the pattern asks for. With no pattern, these are the usual ranges and a safe first pick:</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Making</th><th scope="col">Usual weights</th><th scope="col">Good first pick</th></tr></thead><tbody>{_yw51_rows}</tbody></table></div>
<p><strong>Best weight for beginners:</strong> worsted (4). It's thick enough to see every stitch, thin enough to hold comfortably, and almost every beginner pattern uses it. Pick a smooth yarn in a light, solid colour: dark, fluffy, bouclé and very chunky yarns hide the stitches, which makes counting and fixing mistakes harder. DK (3) is a fine second choice if you like a lighter fabric.</p>
<p>How much you'll need depends on the weight as well as the size: a beanie takes about 200 yd of worsted but far fewer yards of super bulky. The <a href="{href("yarn-calculator.html")}">yarn calculator</a> works it out for each weight.</p>
'''

YW51_STRANDS = f'''<h2 id="strands">What do two strands of yarn held together make?</h2>
<p>Holding two strands together as if they were one makes a thicker yarn, roughly one weight up. These are rules of thumb, not exact matches:</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Held together</th><th scope="col">Works roughly like</th></tr></thead><tbody>{_yw51_srows}</tbody></table></div>
{_yw51_strand_svg()}
<p>Why the ranges? Inside each weight there are thinner and thicker yarns (a light worsted and a heavy worsted can both be a 4), and how much a yarn squashes changes the result. Two strands of a lighter worsted come out nearer bulky; two of a heavy worsted nearer super bulky.</p>
<ul>
<li><strong>Buy double the yardage.</strong> Each stitch uses both strands, so two strands of DK need twice the DK length the single-strand pattern would.</li>
<li><strong>Use one ball or two.</strong> Pull one end from the centre and one from the outside of a centre-pull ball, or work from two balls side by side. Don't wind the two strands into one ball: they twist.</li>
<li><strong>Choose the hook or needle.</strong> Fold the two strands in half and push them through the holes of a needle gauge: the hole they pass through without squashing is a good starting size. Then check the table above for the weight you're aiming at.</li>
<li><strong>Swatch first,</strong> and treat both strands as one stitch. If a stitch catches only one strand, pull it back.</li>
</ul>
<p>DROPS patterns use their own strand rules (two group A yarns make group C, and so on): see the <a href="{href("yarn-substitution-calculator.html")}#names">DROPS groups table</a>. The <a href="{href("yarn-substitution-calculator.html")}">yarn substitution calculator</a> also works out how many balls to buy when you hold yarn double.</p>
'''

YW51_CHECKED = ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> weights, gauges, needle and hook ranges from the Craft Yarn Council\'s '
                'Standard Yarn Weight System; wraps per inch and length per 100 g from Yarn.com (WEBS); UK and Australian names from Yarn.com, LoveCrafts and Wikipedia; '
                'two-strand rules from Lion Brand and AllFreeCrochet, with tips from Elizabeth Smith Knits; project weights from Handy Little Me and The Woobles (amigurumi). '
                'Where sources give different ranges we show both ends. Tables, drawings and wording are our own. Last checked 27 December 2026.</div>')

# 1) updated line + jump links under the quick answer
_q = yw.index('</div>', yw.index('<div class="quick">')) + 6
yw = yw[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 27 December 2026. Also on this page: <a href="#finder">what weight is my yarn?</a>, '
                '<a href="#projects">which weight for which project</a>, <a href="#strands">what two strands held together make</a> and '
                '<a href="#names">UK and Australian names</a>.</p>') + yw[_q:]
# 2) anchors on existing headings
yw = yw.replace('<h2 style="font-size:1.25rem;margin-bottom:10px">What weight is my yarn?</h2>',
                '<h2 id="finder" style="font-size:1.25rem;margin-bottom:10px">What weight is my yarn?</h2>', 1)
yw = yw.replace('<h2>What are the UK and Australian names for yarn weights?</h2>', '<h2 id="names">What are the UK and Australian names for yarn weights?</h2>', 1)
# 3) WPI drawing after the WPI paragraph
_w = yw.index('</p>', yw.index('<h2>How do I tell a yarn\'s weight without a label?</h2>')) + 4
yw = yw[:_w] + _yw51_wpi_svg() + yw[_w:]
# 4) projects + strands before "Can I swap"
_h_swap = '<h2>Can I swap one yarn for another?</h2>'
_i = yw.index(_h_swap)
yw = yw[:_i] + YW51_PROJECTS + YW51_STRANDS + '<h2 id="swap">Can I swap one yarn for another?</h2>' + yw[_i + len(_h_swap):]
# 5) checked box after the "What next?" paragraph
_n = yw.index('</p>', yw.index('<p>What next? Check the hook or needle')) + 4
yw = yw[:_n] + YW51_CHECKED + yw[_n:]
assert all(x in yw for x in ('id="projects"', 'id="strands"', 'id="finder"', 'id="names"', 'Last checked 27 December 2026', 'Updated 27 December 2026'))

yw_faq += [
    ("What yarn weight is best for beginners?", "Worsted (weight 4) in a smooth, light-coloured yarn. It shows every stitch clearly and most beginner patterns use it. DK (3) is a good second choice."),
    ("What weight yarn is best for a blanket?", "Worsted (4) is the classic choice. Bulky (5) and super bulky (6) make a blanket much faster, but the blanket is heavier and the fabric chunkier."),
    ("What do two strands of worsted make?", "Roughly bulky to super bulky (5 to 6). A lighter worsted held double comes out nearer bulky, a heavy worsted nearer super bulky. Swatch to check gauge."),
    ("What yarn weight is used for amigurumi?", "Usually worsted (4), sometimes DK (3) or bulky (5) for bigger toys, with a hook 1 or 2 sizes smaller than the label so the stitches are tight and the stuffing doesn't show."),
]
