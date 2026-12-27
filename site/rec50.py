# 27 Dec 2026 RECOVERY run 50: improve /how-to-crochet-a-blanket (exec'd from plan17.py just before its SHOP_FOR/page() call).
# Patches cbk (page body) and cbk_faq in place. Drawings and tables are ours, wording our own.
# Sources (read 27 Dec 2026): ChristaCo Design "How to add a single crochet border to a blanket edge" (updated 16 Jan 2026:
# 1 sc per sc row end, 2 sc per dc row end, hdc usually 1, sometimes 2 or alternating; wavy = too many, curving in = too few or
# too tight; corners sc, ch 1, sc); Daisy Farm Crafts / Betsy Desmond "How to calculate an even crochet blanket border"
# (modified 12 Mar 2026: stitches per inch across the top x side length / rows, spread decimals e.g. 4 sts every 3 rows,
# 3 sts standard for corners, curling corner +1, fanning corner -1); Jessie At Home "How to crochet along an edge"
# (modified 23 Aug 2026: measure stitches over 4 in, multiply by edge length, split evenly between markers); Sarah Maker
# "How to crochet moss stitch" (updated 20 Apr 2024: even chain, sc in 4th ch from hook, *ch 1, sk 1, sc*, rows ch 2 and
# sc in ch-1 spaces; drapey, lies flat, same both sides) and "Crochet stitches for blankets" (updated 9 Jun 2024: granny stripe
# less warm, waffle thick and squishy, dc quick and solid); Easy Crochet "Sand stitch" (updated 4 Sep 2024: even chain, ch 2 turn)
# and "6 easy beginner stitches for your first crochet blanket" (updated 19 Feb 2024).
_N0, _B0, _T0, _G0, _M0 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"
def _t0(x, y, t, s=12, a="middle", f=_N0, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _moss50_svg():
    s = '<rect width="560" height="250" fill="#fff"/>'
    s += _t0(280, 22, "Moss stitch: each single crochet sits in the chain space below", 13, w="700")
    x0, gap = 84, 32
    for r in range(5):
        y = 210 - r * 34
        off = 0 if r % 2 == 0 else 1
        for i in range(11):
            x = x0 + i * gap
            if (i + off) % 2 == 0:  # single crochet
                hl = (r == 3 and i == 5)
                col = _B0 if hl else _T0
                s += f'<path d="M{x} {y} V{y - 22} M{x - 8} {y - 22} h16" stroke="{col}" stroke-width="{4 if hl else 3}" stroke-linecap="round"/>'
            else:  # chain 1
                hl = (r == 2 and i == 5)
                s += f'<ellipse cx="{x}" cy="{y - 11}" rx="9" ry="5" fill="{"#fde9c4" if hl else "none"}" stroke="{_G0 if hl else "#b9b2a4"}" stroke-width="2.4"/>'
        s += _t0(40, y - 6, f"Row {r + 1}", 10, f=_M0)
    hx = x0 + 5 * gap
    s += f'<path d="M438 108 L{hx + 24} 114 L{hx + 12} 126" fill="none" stroke="{_N0}" stroke-width="1.6"/>'
    s += _t0(444, 100, "sc goes into", 11, a="start", w="700") + _t0(444, 114, "the ch-1 space", 11, a="start", w="700")
    s += _t0(280, 240, "teal = single crochet, grey loop = chain 1 (skip the sc under it)", 11, f=_M0)
    return ('<figure class="co-fig"><svg viewBox="0 0 560 250" role="img" aria-label="Five rows of moss stitch drawn as a brick pattern: '
            'single crochets alternate with chain 1 spaces, and each row shifts by one so every single crochet sits in the chain space of the row below.">'
            + s + '</svg><figcaption class="note">Our own drawing.</figcaption></figure>')


def _border50_svg():
    s = '<rect width="560" height="230" fill="#fff"/>'
    s += _t0(280, 22, "Check the side edge after a few inches of border", 13, w="700")
    panels = [("Too many stitches", "edge ripples: skip one now and then", "wavy"),
              ("Too few or too tight", "edge pulls in, corners cup", "cup"),
              ("Just right", "lies flat, corners square", "flat")]
    for p, (h, sub, kind) in enumerate(panels):
        ox = 8 + p * 184
        s += f'<rect x="{ox}" y="34" width="176" height="188" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t0(ox + 88, 56, h, 12, w="700") + _t0(ox + 88, 72, sub, 10, f=_M0)
        L, T, R, B = ox + 34, 92, ox + 142, 206
        if kind == "wavy":
            d = f"M{L} {T} H{R} " + " ".join(f"Q{R + (9 if k % 2 == 0 else -5)} {T + 9.5 + k * 19} {R} {T + 19 + k * 19}" for k in range(6)) + f" H{L} Z"
            col = _B0
        elif kind == "cup":
            d = f"M{L + 6} {T} H{R - 6} Q{R - 22} {(T + B) / 2} {R - 6} {B} H{L + 6} Q{L + 22} {(T + B) / 2} {L + 6} {T} Z"
            col = _G0
        else:
            d = f"M{L} {T} H{R} V{B} H{L} Z"
            col = _T0
        s += f'<path d="{d}" fill="#f2e6cf" stroke="{col}" stroke-width="4" stroke-linejoin="round"/>'
        for k in range(1, 6):  # row lines
            yy = T + k * 19
            s += f'<path d="M{L + 10} {yy} H{R - 10}" stroke="#d9c9a8" stroke-width="1.5"/>'
    return ('<figure class="co-fig"><svg viewBox="0 0 560 230" role="img" aria-label="Three small blankets. Left: the side edge ripples because too many border stitches were worked. '
            'Middle: the sides pull in and the corners cup because there are too few stitches or they are too tight. Right: the edges are straight and the blanket lies flat.">'
            + s + '</svg><figcaption class="note">Our own drawing.</figcaption></figure>')


CBK50_STITCHES = [
    ("Single crochet", "Dense, firm, warm", "Slowest", "Any number", "Very easy to count; a stiffer blanket"),
    ("Half double crochet", "Solid with a little drape", "Medium", "Any number", "The best all-round first blanket"),
    ("Double crochet", "Drapey, small gaps", "Quickest of the basics", "Any number", "Fast throws; a little less warm"),
    ("Moss (linen, granite) stitch", "Flat, woven look, same both sides", "Medium", "An even number", "Modern blankets and stripes; doesn't curl"),
    ("Granny stripe", "Open clusters", "Quick", "Follow the pattern", "Scrap and colour blankets; less warm (holes)"),
    ("Waffle stitch", "Thick and squishy", "Slow", "Follow the pattern", "Cosy throws; heavy and yarn hungry (post stitches)"),
]
CBK50_S = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in CBK50_STITCHES)

CBK50_SIDES = [
    ("Single crochet", "1 sc in each row end", "about 1 per row"),
    ("Half double crochet", "1 sc in each row end; if it pulls in, 3 sc every 2 rows", "about 1 to 1.5 per row"),
    ("Double crochet", "2 sc in each row end (around the post or turning chain)", "about 2 per row"),
    ("Moss stitch", "1 sc in each row end", "about 1 per row"),
]
CBK50_SD = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in CBK50_SIDES)

_cbk50_stitch = f'''<h2 id="stitches">Easy crochet blanket stitches compared</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch</th><th scope="col">Fabric</th><th scope="col">Speed</th><th scope="col">Starting chain</th><th scope="col">Good for</th></tr></thead><tbody>{CBK50_S}</tbody></table></div>
<p>Taller stitches grow a blanket faster but leave more air between them, so a double crochet blanket is lighter and a little less warm than a single crochet one of the same size. Textured stitches like waffle stack stitches on top of each other, so they're slower and need more yarn; buy at least one extra skein. Speed is for comparison only; your own tension matters more.</p>
<h2 id="moss">How to crochet a moss stitch blanket</h2>
<p>Moss stitch (also called linen, granite or woven stitch) is the next step after rows of half double crochet. It uses only chains and single crochet, lies flat, looks the same on both sides and drapes better than plain single crochet.</p>
{_moss50_svg()}
<ol><li><strong>Chain an even number.</strong> Use the writer above for the width, then round to the nearest even number.</li>
<li><strong>Row 1:</strong> single crochet in the 4th chain from the hook, then *chain 1, skip 1 chain, single crochet in the next chain* to the end.</li>
<li><strong>Row 2:</strong> chain 2 and turn (it counts as the first chain space). Single crochet in the first chain-1 space, then *chain 1, skip the single crochet, single crochet in the next chain-1 space* across. The last single crochet goes into the space under the old turning chain.</li>
<li><strong>Repeat row 2</strong> until the blanket is long enough, then add a single crochet border.</li></ol>
<p>The rule to remember: <strong>single crochet always goes into a chain space, never into a single crochet</strong>. If you see two single crochets side by side, you've slipped. Moss stitch is perfect for stripes: change colour every 2 rows and carry the yarn loosely up the side (see <a href="{href("how-to-change-colors-in-crochet.html")}">changing colours in crochet</a>).</p>
'''

_cbk50_border = f'''<h2 id="border-sides">How many stitches along the sides of a blanket?</h2>
<p>The top and bottom are easy: one border stitch in each stitch. The sides are row ends, and the number per row depends on how tall the stitch is:</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Blanket rows</th><th scope="col">Starting point for a sc border</th><th scope="col">Per row</th></tr></thead><tbody>{CBK50_SD}</tbody></table></div>
<p>These are rules of thumb. For a more exact number, count the stitches in 4 in across the top, divide by 4 for stitches per inch, multiply by the side length, and divide by the number of rows. If you get a decimal such as 1.33, spread it out: 4 stitches over every 3 rows. Put a stitch marker every 10 in or so and give each section the same count. Work <strong>3 sc (or sc, ch 1, sc) in each corner</strong>.</p>
{_border50_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td><strong>Wavy or ruffled sides</strong></td><td>Too many stitches along the row ends</td><td>Pull back and skip a row end every 4 or 5 stitches until it lies flat</td></tr>
<tr><td><strong>Sides pull in, blanket bows</strong></td><td>Too few stitches, or a tight border</td><td>Add a stitch every few rows, or go up one hook size for the border</td></tr>
<tr><td><strong>One end cups up</strong></td><td>The last row is looser than the foundation chain</td><td>Work that edge a little tighter, or sc2tog now and then along it</td></tr>
<tr><td><strong>Corner curls in</strong></td><td>Not enough stitches in the corner</td><td>Add one stitch to that corner</td></tr>
<tr><td><strong>Corner fans out</strong></td><td>Too many corner stitches</td><td>Take one away</td></tr>
</tbody></table></div>
<p>Do one side and lay the blanket flat before you go on: pulling back a few inches is quicker than a wavy finished border. For fancy borders (shells, picots, crab stitch) the <a href="{href("crochet-blanket-border.html")}">border writer</a> does the counting.</p>
'''

_h_time = '<h2>How long does it take to crochet a blanket?</h2>'
_h_fin = '<h2>Finishing your blanket</h2>'
_i = cbk.index(_h_time)
cbk = cbk[:_i] + _cbk50_stitch + '<h2 id="time">How long does it take to crochet a blanket?</h2>' + cbk[_i + len(_h_time):]
_i = cbk.index(_h_fin)
cbk = cbk[:_i] + _cbk50_border + '<h2 id="finishing">Finishing your blanket</h2>' + cbk[_i + len(_h_fin):]
_n0 = cbk.index('<p class="note">Method is standard crochet technique')
_n1 = cbk.index('</p>', _n0) + 4
cbk = cbk[:_n0] + ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> method checked against LoveCrafts, EasyCrochet and Jo to the World beginner blanket guides; '
                   'gauges from the Craft Yarn Council standard ranges for each yarn weight; moss stitch from Sarah Maker and Easy Crochet; blanket stitches from Sarah Maker and Easy Crochet; '
                   'border stitches along the sides from ChristaCo Design, Daisy Farm Crafts (Betsy Desmond) and Jessie At Home. Chain counts, rows, yardage and hours are our estimates, '
                   'so make a swatch and buy a spare skein. Tables, drawings and wording are our own. Last checked 27 December 2026.</div>') + cbk[_n1:]
_q1 = cbk.index('</div>', cbk.index('<div class="quick">')) + 6
cbk = cbk[:_q1] + ('\n<p class="sub" style="margin-top:10px">Updated 27 December 2026. Also on this page: <a href="#stitches">easy blanket stitches compared</a>, '
                   '<a href="#moss">a moss stitch blanket</a> and <a href="#border-sides">how many border stitches along the sides</a> (and fixes for a wavy border).</p>') + cbk[_q1:]
assert 'id="moss"' in cbk and 'id="border-sides"' in cbk and "Updated 27 December 2026" in cbk and "Last checked 27 December 2026" in cbk
cbk_faq += [
    ("How many chains for a moss stitch blanket?", "An even number. Work out the width as usual (width x stitches per inch), round to the nearest even number, and start the first single crochet in the 4th chain from the hook."),
    ("How many single crochet do you put on the side of a double crochet blanket?", "About 2 single crochet in each double crochet row end, and 1 in each single crochet row end. Half double rows usually take 1, or 3 every 2 rows if the edge pulls in. Lay it flat to check."),
    ("Why is my crochet blanket border wavy?", "There are too many stitches along that edge. Pull back to the start of the side and skip a row end every 4 or 5 stitches until the border lies flat."),
    ("Why does my crochet blanket border pull in?", "Too few stitches or a tight border. Add a stitch every few rows or use a hook one size bigger for the border, and put 3 stitches in each corner."),
]
