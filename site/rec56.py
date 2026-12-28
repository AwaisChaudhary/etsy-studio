# 28 Dec 2026 RECOVERY run 56: /yarn-calculator "Which stitches use the most yarn?" (#stitches) + "Dense" stitch setting in the calculator.
# Executed from build.py just before the yarn calculator page() call; edits the finished `yc` string and extends yc_faq.
# Sources (read 28 Dec 2026):
#  Interweave "Yarn usage: knitting vs crochet experiment": 20 x 20 st swatches, same chunky yarn, US 10 needles / J-10 hook;
#    stockinette 3.03 sq in per g, double crochet 2.39, single crochet 1.89; stockinette uses about 2/3 the yarn of garter.
#    -> per area, with stockinette = 100: dc ~127, garter ~150, sc ~160 (our arithmetic from their figures).
#  Nicki's Homemade Crafts "Which crochet stitch uses the least yarn? 4 basic stitches tested" (4 x 4 in swatches, worsted, 5 mm):
#    treble least, then double, then half double, single crochet most.
#  FaveCrafts "Does crochet use more yarn than knitting?": stockinette uses less than garter in pretty much every case; garter ~ single crochet.
#  Dummies "Estimating how much yarn to buy": ribbed or cabled patterns take more yarn than stockinette.
#  Tin Can Knits "Yarn for cables" (2024, modified 2025): cables pull in and need more stitches, so more yarn; the more cables, the bigger the difference.
# The calculator's "Dense" factor (x1.25) is our cautious allowance from these: crochet x1.27 x1.25 ~ 1.59 matches the measured sc/stockinette ratio.

_st_rows = [
    ("Stockinette (knit)", 100, "#2f8f8a", "measured"),
    ("Double crochet", 127, "#f4a823", "measured"),
    ("Garter stitch (knit)", 150, "#1f2a44", "measured"),
    ("Single crochet", 160, "#b8326a", "measured"),
]
def _st_svg():
    s = ('<figure class="ts-fig"><svg viewBox="0 0 360 210" role="img" aria-label="Bar chart: yarn needed to cover the same area. Stockinette 100, double crochet about 127, garter stitch about 150, single crochet about 160">'
         '<text x="180" y="20" text-anchor="middle" font-size="12.5" font-weight="700" fill="#1f2a44">Yarn for the same area (stockinette = 100)</text>')
    for i, (name, v, c, _) in enumerate(_st_rows):
        y = 40 + i * 40
        w = round(v * 1.2)
        s += (f'<text x="8" y="{y + 15}" font-size="11.5" fill="#1f2a44">{name}</text>'
              f'<rect x="128" y="{y + 2}" width="{w}" height="20" rx="4" fill="{c}"/>'
              f'<text x="{128 + w + 6}" y="{y + 17}" font-size="12" font-weight="700" fill="#1f2a44">{v}</text>')
    s += ('<path d="M128 34V196" stroke="#1f2a44" stroke-width="1.2"/>'
          '<text x="180" y="204" text-anchor="middle" font-size="10.5" fill="#5a6275">same chunky yarn, needle and hook; one test, so treat as a guide</text>'
          '</svg><figcaption><strong>Which basic stitch eats the most yarn?</strong> Our own chart, drawn from the swatch test Interweave published '
          '(square inches covered per gram). Single crochet needs about 60% more yarn than stockinette for the same area.</figcaption></figure>')
    return s

YC56_BLOCK = f'''<section style="padding-top:0" id="stitches"><div class="narrow prose"><h2>Which stitches use the most yarn?</h2>
<p><strong>Short answer:</strong> stockinette uses the least of the basic stitches. Double crochet takes about a quarter more for the same area, garter stitch about half as much again, and single crochet about 60% more. Cables, ribbing and bobbles add more on top, while lace and taller crochet stitches use less.</p>
{_st_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch or technique</th><th scope="col">Yarn for the same area</th><th scope="col">Why</th><th scope="col">Calculator setting</th></tr></thead><tbody>
<tr><th scope="row">Stockinette (stocking stitch)</th><td>Least of the basic stitches (our baseline)</td><td>Flat V stitches, one layer, little overlap</td><td>Knitting, Plain</td></tr>
<tr><th scope="row">Garter stitch</th><td>About 1.5 times stockinette in one test</td><td>Every row is knit, so the bumps squash rows together: more rows per inch</td><td>Knitting, Dense</td></tr>
<tr><th scope="row">Ribbing (1x1, 2x2)</th><td>More than stockinette</td><td>Pulls in sideways, so more stitches fill the same width</td><td>Knitting, Textured</td></tr>
<tr><th scope="row">Seed or moss stitch</th><td>More than stockinette (no reliable figure)</td><td>Bumpy, compact fabric, like garter</td><td>Knitting, Dense</td></tr>
<tr><th scope="row">Cables</th><td>More, and much more with many cables</td><td>Each cross pulls the fabric in, so you need extra stitches for the width</td><td>Textured; Dense for an all-over cabled jumper</td></tr>
<tr><th scope="row">Double crochet</th><td>About 1.27 times stockinette</td><td>Tall stitches cover height quickly</td><td>Crochet, Plain</td></tr>
<tr><th scope="row">Half double crochet</th><td>Between double and single crochet</td><td>Medium height, a little denser</td><td>Crochet, Plain or Dense</td></tr>
<tr><th scope="row">Single crochet</th><td>About 1.6 times stockinette, the most of the basics</td><td>Short, tight stitches: many rows per inch</td><td>Crochet, Dense</td></tr>
<tr><th scope="row">Treble crochet, granny, mesh</th><td>Least of the crochet stitches</td><td>Tall stitches and gaps</td><td>Crochet, Lacy</td></tr>
<tr><th scope="row">Puff, bobble, waffle, alpine</th><td>Usually more than plain stitches</td><td>Several loops or layers in one stitch</td><td>Crochet, Dense, and weigh a swatch</td></tr>
<tr><th scope="row">Stranded colourwork</th><td>More than plain, spread across the colours</td><td>Two yarns run through every colourwork round; the unused one floats behind</td><td>Use the pattern's amounts per colour</td></tr>
</tbody></table></div>
<p class="note">The 1.27, 1.5 and 1.6 figures come from one published swatch test in chunky yarn (Interweave), so read them as a guide. Rows without a number are from craft publishers who agree on the direction but not an amount. The calculator's Dense setting adds 25%, a cautious middle: garter in the test used even more, so buy a spare ball.</p>
<h3>How to make your yarn go further</h3>
<ul><li><strong>Pick a taller stitch.</strong> The same blanket in double crochet takes noticeably less yarn than in single crochet, and treble less again.</li>
<li><strong>Knit stockinette with a border</strong> instead of all-over garter or moss, then add a few garter or rib stitches at the edges so it doesn't curl.</li>
<li><strong>Go up a needle or hook size</strong> if the fabric is stiff: looser stitches cover more area per gram. Check the drape with a swatch first.</li>
<li><strong>Weigh a swatch in your real stitch</strong> for anything textured, cabled or colourwork. The <a href="#swatch">swatch calculator below</a> turns its weight into balls for your size.</li>
<li><strong>Swapping a pattern's stitch?</strong> If a pattern is written in double crochet and you switch to single crochet, buy about a quarter more yarn.</li></ul>
</div></section>
'''

YC56_FAQ = [
    ("Which crochet stitch uses the least yarn?", "Of the basic stitches, treble crochet uses the least for the same area, then double crochet and half double crochet. Single crochet uses the most, roughly a quarter more than double crochet in a published swatch test. Open stitches like granny clusters and mesh use less again."),
    ("Does garter stitch use more yarn than stockinette?", "Yes. Garter rows squash together, so you work more rows for the same length. In one published swatch test garter took about 1.5 times the yarn of stockinette. A garter scarf or blanket needs a spare ball or two compared with a stockinette one of the same size."),
    ("Do cables use more yarn?", "Yes. Each cable cross pulls the fabric in, so a cabled piece needs more stitches, and more yarn, for the same width. One or two cables add a little; an all-over cabled sweater adds a lot. Set the calculator to Textured, or Dense for all-over cables, and weigh a swatch to be sure."),
    ("Does single crochet use more yarn than knitting?", "Yes, usually. Single crochet is short and dense, and in a published test it needed about 60% more yarn than stockinette for the same area. Double crochet was much closer, about 27% more."),
]

_yc_old = '<button type="button" data-v="1" aria-pressed="true">Plain</button><button type="button" data-v="1.15" aria-pressed="false">Textured or cables</button><button type="button" data-v="0.85" aria-pressed="false">Lacy or open</button></div></div>'
assert _yc_old in yc
yc = yc.replace(_yc_old, '<button type="button" data-v="1" aria-pressed="true">Plain</button><button type="button" data-v="1.25" aria-pressed="false">Dense</button><button type="button" data-v="1.15" aria-pressed="false">Textured or cables</button><button type="button" data-v="0.85" aria-pressed="false">Lacy or open</button></div><p class="note" style="margin-top:4px">Plain is stockinette in knitting and double crochet in crochet; Dense is garter, seed stitch or single crochet. <a href="#stitches">Which stitches use more yarn?</a></p></div>')
_sw = '<section style="padding-top:0" id="swatch">'
assert yc.count(_sw) == 1
yc = yc.replace(_sw, YC56_BLOCK + _sw)
assert "Updated 21 December 2026." in yc
yc = yc.replace("Updated 21 December 2026. Also on this page: ", 'Updated 28 December 2026. Also on this page: <a href="#stitches">which stitches use the most yarn</a>, ')
_note_old = "Plain stitch patterns; add 10 to 15% for cables or texture."
assert _note_old in yc
yc = yc.replace(_note_old, 'Plain stitch patterns; add 10 to 15% for cables or texture and about 25% for garter or single crochet (<a href="#stitches">see why</a>).')
# how we checked box, just before the FAQ heading is added by page(); put it at the end of the "How many skeins" section
_hm = "estimates the yarn.</p></div></section>"
assert yc.count(_hm) == 1
yc = yc.replace(_hm, 'estimates the yarn.</p>\n<div class="note" style="margin:6px 0 18px"><strong>How we checked this page:</strong> project amounts are our own model, built from typical published patterns and the Craft Yarn Council weight system, and labelled as estimates; skein lengths from Yarn.com (WEBS) and the CYC; yarn held double from gather here and Lion Brand support; stitch comparisons from Interweave\'s knitting vs crochet swatch test, Nicki\'s Homemade Crafts\' four-stitch test, FaveCrafts, Dummies and Tin Can Knits; weighing a row from Elizabeth Smith Knits. Tables, drawings, calculators and wording are our own. Last checked 28 December 2026.</div></div></section>')
yc_faq.extend(YC56_FAQ)
assert 'id="stitches"' in yc and "Updated 28 December 2026" in yc and "Last checked 28 December 2026" in yc
