# 27 Dec 2026 RECOVERY run 54: improve /how-to-knit-a-blanket (exec'd from plan18.py just before its SHOP_FOR/page() call).
# Patches kbk (page body) and kbk_faq in place. Drawings and tables are ours, wording our own.
# Sources (read 27 Dec 2026): Purl Soho "Picking up stitches" (modified 27 Feb 2026: stockinette side 2 for every 3 rows or
# 3 for every 4 rows depending on gauge; garter side 1 per ridge = 2 rows; cast-on/bind-off edge 1 per stitch);
# The Knit Wit / Margaret Holzmann "How to pick up and knit on garter stitch" (24 Aug 2019: 1 stitch per ridge, because one
# garter ridge is as long as one stitch is wide; pick up through the edge bump); eHow / Ramona French "How to knit a mitered
# edge on a blanket" (pick up around, marker at each corner, increase before and after each corner marker);
# Dummies "Go-to stitches: garter, stockinette and seed" (updated 8 Aug 2023: garter reversible, lies flat, about twice as
# many rows as stitches per inch, hanging gauge stretches lengthwise; stockinette curls, 3-4 edge sts in garter or seed;
# seed lies flat, same both sides, wider stitch gauge); Studio Knit "Reversible knit stitch patterns" (updated 3 Jun 2026:
# garter, seed, 1x1 rib, double moss reversible); Knitting Help forum "One side of blanket is longer than the beginning"
# (Jan 2019: tension loosens as you relax, match cast-on and bind-off, measure the width as you go).
_N4, _B4, _T4, _G4, _M4 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"
def _t4(x, y, t, s=12, a="middle", f=_N4, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _pick54_svg():
    s = '<rect width="560" height="270" fill="#fff"/>'
    s += _t4(280, 22, "Where to pick up border stitches", 13, w="700")
    # panel 1: garter side edge, one per ridge
    s += '<rect x="8" y="34" width="176" height="228" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
    s += _t4(96, 56, "Garter side edge", 12, w="700") + _t4(96, 72, "1 stitch per ridge", 10, f=_M4)
    for k in range(8):
        y = 92 + k * 18
        s += f'<path d="M40 {y + 6} q7 -8 14 0 q7 -8 14 0 q7 -8 14 0 q7 -8 14 0 q7 -8 14 0" fill="none" stroke="{_T4}" stroke-width="3.4" stroke-linecap="round"/>'
        s += f'<circle cx="122" cy="{y + 3}" r="4.5" fill="{_B4}"/>'
    s += _t4(96, 252, "8 ridges = 8 stitches", 10, f=_M4)
    # panel 2: stockinette side edge, 3 of every 4 rows
    s += '<rect x="192" y="34" width="176" height="228" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
    s += _t4(280, 56, "Stockinette side edge", 12, w="700") + _t4(280, 72, "3 stitches for every 4 rows", 10, f=_M4)
    for k in range(12):
        y = 86 + k * 13
        s += "".join(f'<path d="M{222 + i * 16} {y} l7 10 l7 -10" fill="none" stroke="{_T4}" stroke-width="2.6" stroke-linecap="round"/>' for i in range(5))
        if k % 4 != 3:
            s += f'<circle cx="310" cy="{y + 5}" r="4" fill="{_B4}"/>'
        else:
            s += f'<path d="M305 {y + 5} h10" stroke="#b9b2a4" stroke-width="2.4" stroke-linecap="round"/>'
    s += _t4(280, 252, "pick up, pick up, pick up, skip", 10, f=_M4)
    # panel 3: mitered corner
    s += '<rect x="376" y="34" width="176" height="228" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
    s += _t4(464, 56, "Mitred corner", 12, w="700") + _t4(464, 72, "increase each side of the corner", 10, f=_M4)
    s += f'<path d="M446 236 V150 H500" fill="none" stroke="{_T4}" stroke-width="5" stroke-linejoin="round"/>'
    for r in range(1, 5):
        d = r * 13
        col = _G4 if r % 2 else "#f0c46a"
        s += f'<path d="M{446 - d} 236 V{150 - d} H500" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="miter" opacity=".9"/>'
    s += f'<path d="M446 150 L{446 - 58} {150 - 58}" stroke="{_B4}" stroke-width="2" stroke-dasharray="4 3"/>'
    s += f'<circle cx="446" cy="150" r="5" fill="{_B4}"/>'
    s += _t4(476, 200, "blanket", 11, f=_M4) + _t4(504, 128, "border", 10, a="start", f=_M4)
    s += _t4(464, 252, "the corner stitch sits on the diagonal", 10, f=_M4)
    return ('<figure class="co-fig"><svg viewBox="0 0 560 270" role="img" aria-label="Three panels. Left: a garter stitch side edge with one picked-up stitch at each ridge. '
            'Middle: a stockinette side edge with stitches picked up in three rows, then one row skipped. Right: border rounds turning a corner, with increases on each side of a corner stitch that sits on the diagonal.">'
            + s + '</svg><figcaption class="note">Our own drawing.</figcaption></figure>')


KBK54_STITCHES = [
    ("Garter stitch", "Knit every row", "Yes", "Yes", "Any number", "First blankets; squishy and warm, grows slowly in length"),
    ("Seed stitch", "K1, p1; knit the purls and purl the knits", "Yes", "Yes", "An odd number", "Pebbly texture; a little wider than stockinette at the same stitch count"),
    ("Double moss (UK moss)", "Seed stitch, but each pattern row is worked twice", "Yes", "Yes", "Multiple of 2, or 4 for neat blocks", "Bigger texture that's easier to read than seed"),
    ("2x2 rib", "K2, p2; knit the knits and purl the purls", "Doesn't curl, but pulls in sideways", "Yes", "Multiple of 4 plus 2", "Stretchy, thick, uses more yarn; cast on about 20% wider"),
    ("Basketweave", "Blocks of knit and purl that swap every few rows", "Mostly, with a garter border", "Yes", "Follow the pattern", "Woven look for a second or third blanket"),
    ("Stockinette", "Knit a row, purl a row", "No: curls at every edge", "No", "Any number + border", "Smooth Vs, fastest growth; needs a garter or seed border"),
]
KBK54_S = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e_}</td><td>{f}</td></tr>" for a, b, c, d, e_, f in KBK54_STITCHES)

_kbk54_stitch = f'''<h2 id="stitches">Knit blanket stitches compared</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch</th><th scope="col">How</th><th scope="col">Lies flat?</th><th scope="col">Same both sides?</th><th scope="col">Cast on</th><th scope="col">Good for</th></tr></thead><tbody>{KBK54_S}</tbody></table></div>
<p>Stitches that mix knits and purls in a balanced way (garter, seed, moss, rib, basketweave) lie flat because the pulls cancel out; stockinette has all its knits on one side, so it rolls. Ribbing doesn't roll but pulls in like a cuff, so it makes a narrower, thicker blanket for the same stitch count. Whatever you pick, put 4 or 5 garter or seed stitches at each side and 6 to 8 rows at each end unless the stitch already lies flat on its own. Our writer above covers garter, seed and stockinette with a border.</p>
'''

_kbk54_problems = '''<h2 id="problems">Knit blanket problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td><strong>Blanket gets wider row by row</strong></td><td>Extra stitches: the yarn went over the needle at the start of a row, or you knit into the bar between stitches</td><td>Count stitches every 10 rows; knit 2 together in an inconspicuous spot, or rip back to the row where the count changed</td></tr>
<tr><td><strong>Blanket gets narrower</strong></td><td>A dropped stitch, or two stitches knit together by accident</td><td>Find the loose loop and ladder it back up (see the dropped stitch guide), or add a stitch with a make 1</td></tr>
<tr><td><strong>Top is wider than the bottom, same count</strong></td><td>Your tension loosened as you relaxed into the project</td><td>Measure the width every few inches; if it's growing, go down a needle size for the rest</td></tr>
<tr><td><strong>Cast-on edge pulls in</strong></td><td>A tight cast on</td><td>Cast on over a needle 1 or 2 sizes bigger, or hold two needles together</td></tr>
<tr><td><strong>Bound-off edge pulls in</strong></td><td>A tight bind off</td><td>Bind off with a needle 1 or 2 sizes bigger, or use a stretchy bind off</td></tr>
<tr><td><strong>Edges roll</strong></td><td>Stockinette at the edge</td><td>Add a garter or seed border of 4 or more stitches, or pick up a border at the end (below)</td></tr>
<tr><td><strong>Loose, loopy side edges</strong></td><td>The first stitch of each row is slack</td><td>Tug the yarn snug after the first two stitches, or slip the first stitch for a chain edge</td></tr>
<tr><td><strong>Garter blanket grew longer after use</strong></td><td>Garter stitch stretches lengthwise when it hangs under its own weight</td><td>Measure it lying flat, dry it flat after washing, and stop a little short if it will hang over a sofa</td></tr>
</tbody></table></div>
<p>Most of these show up early, so lay the blanket flat and measure it every evening for the first week: a ruler tells you more than looking at it on the needle.</p>
'''

_kbk54_border = f'''<h2 id="border">How to add a border to a knitted blanket</h2>
<p>A picked-up border hides wobbly edges and stops stockinette rolling. You pick up stitches all the way round onto a long circular needle, put a marker at each corner, and knit outwards in rounds.</p>
{_pick54_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Edge</th><th scope="col">Pick up</th><th scope="col">Why</th></tr></thead><tbody>
<tr><td><strong>Garter stitch side</strong></td><td>1 stitch in each ridge (every 2 rows)</td><td>One garter ridge is about as long as one stitch is wide</td></tr>
<tr><td><strong>Stockinette, seed or rib side</strong></td><td>3 stitches for every 4 rows (or 2 for every 3)</td><td>These rows are shorter than a stitch is wide; skip one row in four</td></tr>
<tr><td><strong>Cast-on or bound-off edge</strong></td><td>1 in each stitch</td><td>Stitches match stitches</td></tr>
</tbody></table></div>
<ol><li><strong>Pick up</strong> on the right side, one stitch in from the edge, using the ratios above. Put a marker on the stitch at each corner.</li>
<li><strong>Garter border in the round:</strong> knit one round, purl one round. A flat-knit garter edge becomes knit and purl rounds when you work in a circle.</li>
<li><strong>Mitre the corners:</strong> on every knit round, make 1 stitch before and after each corner stitch (8 new stitches a round). That's every other round, which suits garter because its rows are half as tall as a stitch is wide. For a seed or stockinette border, most patterns increase every round.</li>
<li><strong>Check after 4 rounds:</strong> corners that cup need increases more often; corners that ruffle need them less often. Sides that ripple have too many picked-up stitches; sides that pull in have too few.</li>
<li><strong>Bind off loosely</strong> once the border is 1 to 2 in wide, in pattern, with a bigger needle.</li></ol>
<p>Picking up a whole blanket's worth of stitches is the slowest part, so do one side at a time and count. More on the technique: <a href="{href("how-to-pick-up-stitches-knitting.html")}">how to pick up stitches</a> (with a calculator for how many and how to space them).</p>
'''

_h_edges = '<h2>How to keep the edges neat</h2>'
_h_time = '<h2>How long does it take to knit a blanket?</h2>'
_h_fin = '<h2>Finishing your knitted blanket</h2>'
_i = kbk.index(_h_edges)
kbk = kbk[:_i] + _kbk54_stitch + '<h2 id="edges">How to keep the edges neat</h2>' + kbk[_i + len(_h_edges):]
_i = kbk.index(_h_time)
kbk = kbk[:_i] + _kbk54_problems + '<h2 id="time">How long does it take to knit a blanket?</h2>' + kbk[_i + len(_h_time):]
_i = kbk.index(_h_fin)
kbk = kbk[:_i] + '<h2 id="finishing">Finishing your knitted blanket</h2>' + kbk[_i + len(_h_fin):]
_j = kbk.index('</p>', kbk.index('id="finishing"')) + 4
kbk = kbk[:_j] + _kbk54_border + kbk[_j:]
_n0 = kbk.index('<p class="note">Method is standard knitting technique')
_n1 = kbk.index('</p>', _n0) + 4
kbk = kbk[:_n0] + ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> method checked against Gathered, Make and Do Crew and B.Hooked beginner blanket guides; '
                   'gauges from the Craft Yarn Council standard ranges for each yarn weight; stitch behaviour (garter and seed lie flat and are reversible, stockinette curls, garter stretches lengthwise) from Dummies and Studio Knit; '
                   'pick-up ratios from Purl Soho and The Knit Wit (Margaret Holzmann); mitred border corners from eHow; tension changes from the Knitting Help forum. '
                   'Stitch counts, rows, yardage and hours are our estimates, so knit a swatch and buy a spare ball. Tables, drawings and wording are our own. Last checked 27 December 2026.</div>') + kbk[_n1:]
_q1 = kbk.index('</div>', kbk.index('<div class="quick">')) + 6
kbk = kbk[:_q1] + ('\n<p class="sub" style="margin-top:10px">Updated 27 December 2026. Also on this page: <a href="#stitches">knit blanket stitches compared</a>, '
                   '<a href="#problems">problems and fixes</a> (getting wider, curling, tight edges) and <a href="#border">how to add a border</a> with mitred corners.</p>') + kbk[_q1:]
assert 'id="stitches"' in kbk and 'id="problems"' in kbk and 'id="border"' in kbk and "Updated 27 December 2026" in kbk and "Last checked 27 December 2026" in kbk
kbk_faq += [
    ("Why is my knitted blanket getting wider?", "You're gaining stitches, usually from the yarn going over the needle at the start of a row or knitting into the bar between stitches. Count every 10 rows. If the count is right, your tension has loosened: go down a needle size."),
    ("How many stitches do you pick up for a knitted blanket border?", "One in each garter ridge along garter sides, 3 for every 4 rows along stockinette or seed sides, and one in each stitch along the cast-on and bound-off edges."),
    ("How do you make corners on a knitted blanket border?", "Put a marker on each corner stitch and make 1 stitch before and after it. For a garter border knit in the round, do this every other round; for seed or stockinette, every round."),
    ("What knitting stitches don't curl for a blanket?", "Garter, seed, moss, ribbing and basketweave all lie flat because they mix knits and purls. Stockinette curls, so give it a garter or seed border."),
]
