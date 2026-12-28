# 28 Dec 2026 RECOVERY run 61: improve /how-to-read-knitting-patterns (exec'd from plan44.py just before its SHOP_FOR/page() call).
# Patches rkp (page body) and rk_faq in place. Drawing, tables, planner and wording are ours.
# Sources (read 28 Dec 2026): Lion Brand support "How much ease do I need for my garment?" (very close chest + 0 in, close +1-2,
# standard +2-4, loose +4-6, oversized +6 and up; measure a favourite sweater and check the schematic); Berroco blog
# "Understanding ease in knitting and crochet patterns" (2017, mod. 2019: 0-2 in fitted, 2-6 in roomier, 6 in+ oversized; patterns
# should give finished measurements); Make & Do Crew "How to read knitting patterns" (18 Jan 2024: a schematic is a line drawing
# of the garment's dimensions and shape); KnittingHelp forum "Pattern question, alt rows" (decrease row counts as row 1 of each
# 4-row cycle, 3 plain rows between; alt row = every other row).
_N1, _B1, _T1, _G1, _M1 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"


def _t1(x, y, t, s=12, a="middle", f=_N1, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _dim1(x1, y1, x2, y2, lab, lx, ly, a="middle"):
    # dimension line with end ticks and a letter label
    s = f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{_B1}" stroke-width="1.6"/>'
    if y1 == y2:
        s += f'<path d="M{x1} {y1 - 5} v10 M{x2} {y2 - 5} v10" stroke="{_B1}" stroke-width="1.6"/>'
    else:
        s += f'<path d="M{x1 - 5} {y1} h10 M{x2 - 5} {y2} h10" stroke="{_B1}" stroke-width="1.6"/>'
    return s + f'<circle cx="{lx}" cy="{ly - 4}" r="9" fill="{_B1}"/>' + _t1(lx, ly, lab, 11, f="#fff", w="700")


def _schem61_svg():
    s = '<rect width="600" height="300" fill="#fff"/>'
    s += _t1(300, 22, "A sweater schematic (our own example)", 13, w="700")
    # body piece: front, set-in sleeve armhole and neck scoop
    s += (f'<path d="M60 250 V120 Q78 116 82 96 V60 H130 Q150 86 170 86 Q190 86 210 60 H258 V96 Q262 116 280 120 V250 Z" '
          f'fill="#eaf4f3" stroke="{_T1}" stroke-width="2.5" stroke-linejoin="round"/>')
    s += _t1(170, 190, "Back / front", 12, w="700") + _t1(170, 206, "(one piece shown)", 10, f=_M1)
    s += _dim1(60, 268, 280, 268, "A", 170, 290)            # chest width
    s += _dim1(30, 60, 30, 250, "B", 16, 159)               # length
    s += _dim1(298, 120, 298, 60, "C", 314, 94)             # armhole depth
    s += _dim1(130, 46, 210, 46, "D", 170, 40)              # neck width
    # sleeve
    s += (f'<path d="M370 250 L388 96 Q420 60 450 60 Q480 60 512 96 L530 250 Z" fill="#fdf3e1" stroke="{_G1}" stroke-width="2.5" stroke-linejoin="round"/>')
    s += _t1(450, 170, "Sleeve", 12, w="700")
    s += _dim1(370, 268, 530, 268, "E", 450, 290)           # cuff... wide part
    s += _dim1(552, 60, 552, 250, "F", 568, 159)
    s += _t1(450, 196, "E = cuff width", 10, f=_M1) + _t1(450, 210, "F = sleeve length", 10, f=_M1)
    s += _t1(170, 226, "A chest width, B length", 10, f=_M1) + _t1(170, 240, "C armhole, D neck", 10, f=_M1)
    return ('<figure class="co-fig"><svg viewBox="0 0 600 300" role="img" aria-label="A simple sweater schematic: the body piece with '
            'lettered measurement lines for chest width (A), length (B), armhole depth (C) and neck width (D), and a sleeve with cuff '
            'width (E) and sleeve length (F). Each letter matches a row of measurements in every size.">' + s +
            '</svg><figcaption class="note">Our own drawing. A real schematic prints the measurement for every size beside each line, '
            'for example "A: 19 (21, 23) in".</figcaption></figure>')


_rk61_schem = f'''<h2 id="schematic">How to pick your size: finished measurements, ease and the schematic</h2>
<p><strong>Short answer:</strong> measure your chest, add the ease you like (about 2 to 4 in for an ordinary everyday fit), then choose the size whose <strong>finished chest</strong> is closest to that number. Check the length on the <strong>schematic</strong> before you cast on.</p>
<p>The sizes on a pattern ("S (M, L, XL)" or "34 (38, 42, 46) in") are the size of the finished sweater, not the body it fits. The gap between the two is the <strong>ease</strong>. A pattern photo shows how much ease the designer chose; the notes often say "shown with 4 in of positive ease".</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Fit</th><th scope="col">Finished chest</th><th scope="col">Feels like</th></tr></thead><tbody>
<tr><td><strong>Very close</strong></td><td>Your chest, or a little less</td><td>Hugs the body; stretchy rib or fitted tops</td></tr>
<tr><td><strong>Close</strong></td><td>Chest + 1 to 2 in (3 to 5 cm)</td><td>Neat and fitted, room to move</td></tr>
<tr><td><strong>Standard</strong></td><td>Chest + 2 to 4 in (5 to 10 cm)</td><td>An everyday sweater, the usual choice</td></tr>
<tr><td><strong>Loose</strong></td><td>Chest + 4 to 6 in (10 to 15 cm)</td><td>Relaxed, easy over a shirt</td></tr>
<tr><td><strong>Oversized</strong></td><td>Chest + 6 in (15 cm) or more</td><td>Roomy and slouchy, dropped shoulders</td></tr>
</tbody></table></div>
<p><strong>Worked example:</strong> your chest is 36 in and you like a standard fit, so you want a finished chest of 38 to 40 in. The pattern says "finished chest 34 (38, 42, 46) in", so knit the <strong>second size, 38 in</strong>. Between two sizes? Lay a sweater you love flat, measure across the chest and double it, and pick the size nearest that. Our <a href="{href("sweater-size-calculator.html")}">sweater size calculator</a> does this sum for you.</p>
{_schem61_svg()}
<p><strong>Reading the schematic:</strong> each letter or line on the drawing is a measurement of the flat, blocked piece, listed in the same size order as the rest of the pattern. Chest width on a schematic is usually <em>half</em> the chest (one piece), so 19 in across the front means a 38 in sweater. Compare body length (B) and sleeve length (F) with a sweater that fits: if you need it longer, add rows in the plain section before the armhole shaping and buy extra yarn.</p>
'''


_rk61_shaping = '''<h2 id="shaping">"Decrease every 4th row 6 times": counting shaping rows</h2>
<p><strong>Short answer:</strong> the shaping row counts as row 1. "Dec 1 st at each end of next and every foll 4th row" means: shape on the next row, work 3 rows plain, shape on the 4th row, and so on. "Every alt row" (every other row) is shape, 1 plain row, shape.</p>
<p>So 6 decreases every 4th row starting on the next row land on rows 1, 5, 9, 13, 17 and 21: 21 rows in all. Each end loses 6 stitches, 12 in total. When the pattern ends the section with a count, such as "(68 sts)", check yours there. The planner below lists every shaping row so you can tick them off.</p>
'''

_rk61_tool = '''</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Shaping row planner</h3>
<div class="row2"><div class="field"><label for="rks-s">Stitches now</label><input type="number" id="rks-s" value="80" min="2" max="600" step="1" inputmode="numeric"></div>
<div class="field"><label for="rks-t">I need to</label><select id="rks-t"><option value="-1" selected>decrease</option><option value="1">increase</option></select></div></div>
<div class="row2"><div class="field"><label for="rks-c">Stitches each shaping row</label><select id="rks-c"><option value="1">1 (one end only)</option><option value="2" selected>2 (1 at each end)</option><option value="4">4 (e.g. raglan, 2 each side)</option><option value="8">8 (raglan, 4 seams)</option></select></div>
<div class="field"><label for="rks-n">Every</label><select id="rks-n"><option value="1">row</option><option value="2">alt row (every 2nd)</option><option value="3">3rd row</option><option value="4" selected>4th row</option><option value="6">6th row</option><option value="8">8th row</option><option value="10">10th row</option><option value="12">12th row</option></select></div></div>
<div class="row2"><div class="field"><label for="rks-x">How many times</label><input type="number" id="rks-x" value="6" min="1" max="60" step="1" inputmode="numeric"></div>
<div class="field"><label for="rks-f">First shaping row is</label><select id="rks-f"><option value="0" selected>the next row ("next and every foll")</option><option value="1">after the gap ("every 4th row")</option></select></div></div>
<div class="field"><label for="rks-g">Row gauge (rows per 4 in / 10 cm, optional)</label><input type="number" id="rks-g" value="28" min="0" max="80" step="1" inputmode="numeric"></div>
<p class="sub">Row 1 is the next row you knit. Nothing leaves your device.</p>
</div><div class="result" aria-live="polite" id="rks-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
'''

_rk61_stuck = f'''<h2 id="stuck">When a line in a knitting pattern doesn't make sense</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What happens</th><th scope="col">Likely cause</th><th scope="col">What to do</th></tr></thead><tbody>
<tr><td><strong>Stitches left over at the end of a "rep from *" row</strong></td><td>The cast on isn't the right multiple, or a stitch was added or lost earlier</td><td>Check the multiple (for example 4 + 2) and count the previous row</td></tr>
<tr><td><strong>Stitch count doesn't match the one in brackets</strong></td><td>A missed yarn over or decrease, or the wrong size's number</td><td>Put a marker after every repeat and count each section; check you used your size's number</td></tr>
<tr><td><strong>The pattern says RS row but you're on the back</strong></td><td>One row too many or too few since the last count</td><td>Pin a marker to the right side; on most flat patterns odd rows are RS</td></tr>
<tr><td><strong>An abbreviation isn't in the key, or seems wrong</strong></td><td>A UK pattern, or a designer's own stitch</td><td>Look it up in the <a href="{href("knitting-abbreviations.html")}">knitting abbreviations list</a> and the special stitches section</td></tr>
<tr><td><strong>The piece is wider or narrower than the schematic</strong></td><td>Your gauge is off</td><td>Measure over 4 in; more stitches = go up a needle size, fewer = go down (see the <a href="{href("gauge-converter.html")}">gauge converter</a>)</td></tr>
<tr><td><strong>You reach the neck and the armhole isn't done</strong></td><td>An "at the same time" instruction</td><td>Read the whole section first and write both shapings on one row list</td></tr>
<tr><td><strong>A row truly can't be worked as written</strong></td><td>A mistake in the pattern</td><td>Search the pattern name with "errata" or check the designer's page before you rip back</td></tr>
</tbody></table></div>
'''

_h_tips = '<h2 id="tips">Tips for your first knitting pattern</h2>'
_i = rkp.index(_h_tips)
rkp = rkp[:_i] + _rk61_shaping + _rk61_tool + _rk61_stuck + _h_tips + rkp[_i + len(_h_tips):]
_j = rkp.index('<h2 id="repeats">')
rkp = rkp[:_j] + _rk61_schem + rkp[_j:]
_n0 = rkp.index('<p class="note">How patterns are laid out')
_n1 = rkp.index('</p>', _n0) + 4
rkp = rkp[:_n0] + ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> pattern layout, skill levels and chart symbols follow the Craft Yarn Council standards; '
                   'the reading advice was checked against beginner guides from Yarnspirations, LoveCrafts, Purl Soho, Gathered, Make and Do Crew, AllFreeKnitting and Sheep and Stitch. '
                   'Ease ranges from Lion Brand "How much ease do I need for my garment?", with Berroco "Understanding ease" giving similar ranges; schematics from Make and Do Crew; '
                   'how shaping rows are counted from knitters\' answers on the KnittingHelp forum, checked with our own sums. Fit is personal, so treat ease as a guide. '
                   'The chart, schematic drawing, tables, line reader and shaping planner are our own. Last checked 28 December 2026.</div>') + rkp[_n1:]
_q1 = rkp.index('</div>', rkp.index('<div class="quick">')) + 6
rkp = rkp[:_q1] + ('\n<p class="sub" style="margin-top:10px">Updated 28 December 2026. Also on this page: <a href="#schematic">how to pick your size</a>, '
                   '<a href="#shaping">a shaping row planner</a>, <a href="#charts">how to read a chart</a> and <a href="#stuck">what to do when a line makes no sense</a>.</p>') + rkp[_q1:]
assert all(x in rkp for x in ('id="schematic"', 'id="shaping"', 'id="rks-out"', 'id="stuck"', "Updated 28 December 2026", "Last checked 28 December 2026"))
rk_faq += [
    ("How do I know which size to knit?", "Measure your chest, add the ease you like (about 2 to 4 in for a standard fit) and pick the size whose finished chest is closest. For a 36 in chest and a standard fit, choose a finished chest of about 38 to 40 in."),
    ("What does 'decrease every 4th row' mean in knitting?", "Work the decrease on one row, knit 3 rows without shaping, then decrease again on the next row, so decreases fall on rows 1, 5, 9 and so on. 'Every alt row' means every other row."),
    ("What is a schematic in a knitting pattern?", "A line drawing of each finished piece with its measurements for every size, such as chest width, length, armhole depth and sleeve length. Use it to check the fit before you start."),
    ("What is ease in knitting?", "The difference between the finished garment and your body. Positive ease makes it roomier, negative ease makes it stretch to fit. A standard sweater has about 2 to 4 in of positive ease at the chest."),
]
