# 27 Dec 2026 RECOVERY run 52: improve /how-to-crochet-a-hat (exec'd from plan16.py just before its SHOP_FOR/page() call).
# Patches chp (page body) and ch_faq in place. Drawings and tables are ours, wording our own.
# Sources (read 27 Dec 2026): Marching North "Beginner ribbed crochet hat pattern" (modified 24 Sep 2024: sc BLO rows worked
# sideways; rectangle length = head minus 3 in negative ease; chain = hat height + about 3 in for a folded brim; fold, sl st seam,
# running stitch round the top, pull tight); Make and Do Crew "1 hour crochet hat for beginners" (updated 5 Jul 2026: dc BLO
# rectangle folded and seamed, adult sizes 2-3 in negative ease, whip stitch round the top row ends and pull tight);
# Crochet 365 Knit Too "Ribbed Wonder easy crochet hat" (updated 7 Dec 2026: hdc BLO rectangle, adult about 20 in around for a
# 21-23 in head, gather the open end, close the hole with a few stitches); AllFreeCrochet "Crochet hat too big: 6 ways"
# (pull string or elastic in the brim, take out rounds, redo); Mama in a Stitch "How to crochet a perfect hat" (modified
# 23 Jan 2024: stop increasing when the crown reaches the width, try on as you go, crown widths newborn 3.5 to man 7 in).
_N2, _B2, _T2, _G2, _M2 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"
def _t2(x, y, t, s=12, a="middle", f=_N2, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _rect52_svg():
    s = '<rect width="560" height="250" fill="#fff"/>'
    s += _t2(280, 22, "The no-increase hat: crochet a rectangle, seam it, gather the top", 13, w="700")
    heads = ["1. Rows of back-loop stitches", "2. Fold and seam", "3. Gather the top"]
    for p, h in enumerate(heads):
        ox = 8 + p * 184
        s += f'<rect x="{ox}" y="34" width="176" height="206" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t2(ox + 88, 56, h, 11.5, w="700")
    # panel 1: rectangle with vertical ribs (rows), chain arrow
    L, T, W, H = 30, 78, 136, 104
    s += f'<rect x="{L}" y="{T}" width="{W}" height="{H}" rx="4" fill="#d8efec" stroke="{_T2}" stroke-width="3"/>'
    for k in range(1, 17):
        x = L + k * W / 17
        s += f'<path d="M{x:.1f} {T + 4} V{T + H - 4}" stroke="{_T2}" stroke-width="2" opacity=".55"/>'
    s += f'<path d="M{L - 10} {T} V{T + H}" stroke="{_B2}" stroke-width="2"/>'
    s += _t2(L + W / 2, T + H + 18, "chain = hat height", 10.5, f=_B2, w="700")
    s += _t2(L + W / 2, T + H + 34, "rows = the way round the head", 10.5, f=_M2)
    # panel 2: tube
    cx = 8 + 184 + 88
    s += f'<path d="M{cx - 50} 86 V180 M{cx + 50} 86 V180" stroke="{_T2}" stroke-width="3"/>'
    s += f'<ellipse cx="{cx}" cy="86" rx="50" ry="12" fill="#d8efec" stroke="{_T2}" stroke-width="3"/>'
    s += f'<path d="M{cx - 50} 180 A50 12 0 0 0 {cx + 50} 180" fill="none" stroke="{_T2}" stroke-width="3"/>'
    for k in range(-40, 50, 10):
        s += f'<path d="M{cx + k} {98 if abs(k) < 30 else 94} V{190 if abs(k) < 30 else 186}" stroke="{_T2}" stroke-width="2" opacity=".45"/>'
    s += f'<path d="M{cx} 98 V192" stroke="{_B2}" stroke-width="3" stroke-dasharray="5 4"/>'
    s += _t2(cx, 212, "slip stitch the first row", 10.5, f=_B2, w="700") + _t2(cx, 227, "to the last row", 10.5, f=_B2, w="700")
    # panel 3: gathered hat
    cx = 8 + 368 + 88
    s += f'<path d="M{cx - 52} 184 C{cx - 52} 120 {cx - 14} 92 {cx} 88 C{cx + 14} 92 {cx + 52} 120 {cx + 52} 184 Z" fill="#d8efec" stroke="{_T2}" stroke-width="3"/>'
    for k in (-34, -18, 0, 18, 34):
        s += f'<path d="M{cx} 92 Q{cx + k * 0.7} 140 {cx + k * 1.35} 182" fill="none" stroke="{_T2}" stroke-width="2" opacity=".5"/>'
    s += f'<rect x="{cx - 56}" y="166" width="112" height="20" rx="6" fill="#bfe3de" stroke="{_T2}" stroke-width="2.5"/>'
    s += f'<circle cx="{cx}" cy="88" r="7" fill="{_G2}" stroke="{_N2}" stroke-width="1.5"/>'
    s += f'<path d="M{cx + 12} 84 q20 -18 34 -4" fill="none" stroke="{_B2}" stroke-width="2"/>'
    s += _t2(cx, 212, "running stitch round the top,", 10.5, f=_B2, w="700") + _t2(cx, 227, "pull tight, fold up the brim", 10.5, f=_B2, w="700")
    return ('<figure class="co-fig"><svg viewBox="0 0 560 250" role="img" aria-label="Three steps of the rectangle hat. A flat rectangle of rows worked in the back loop, '
            'so the rows look like ribs; the rectangle folded into a tube with the first and last rows seamed together; the top gathered closed with a running stitch '
            'and the bottom folded up as a brim.">' + s + '</svg><figcaption class="note">Our own drawing.</figcaption></figure>')


# head, rectangle around (rows direction), height incl. 2.5-3 in fold, height for no fold
CH52_SIZES = [
    ("Baby 3-12 months", "17 in", "15 in (38 cm)", "8.5 in (22 cm)", "6.5 in (17 cm)"),
    ("Toddler 1-3 years", "18.5 in", "16.5 in (42 cm)", "9.5 in (24 cm)", "7 in (18 cm)"),
    ("Child 3-10 years", "20 in", "17.5 in (44 cm)", "10.5 in (27 cm)", "8 in (20 cm)"),
    ("Teen / small adult", "21 in", "18.5 in (47 cm)", "11.5 in (29 cm)", "9 in (23 cm)"),
    ("Adult average", "22 in", "19.5 in (50 cm)", "12 in (30 cm)", "9.5 in (24 cm)"),
    ("Adult large", "23.5 in", "20.5 in (52 cm)", "12.5 in (32 cm)", "10 in (25 cm)"),
]
CH52_S = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{f}</td></tr>" for a, b, c, d, f in CH52_SIZES)

CH52_FIX = [
    ("Flat top ruffles or waves", "Too many increases, or the hook is too big", "Pull back to the ruffle; check you add only the start number each round, or go down a hook size"),
    ("Top cups into a bowl too soon", "Too few increases, or very tight stitches", "Check you add the full start number every round; go up a hook size"),
    ("Hat looks like a mushroom", "The flat top is too wide for the head", "Take out the last increase round and work even from there"),
    ("Crown is pointy or hexagonal", "Increases stacked in the same place each round", "Move the first increase along by a stitch or two each round"),
    ("Hole at the very top", "The magic ring wasn't pulled tight", "Pull the tail hard, then sew a stitch across the hole as you weave in"),
    ("Seam slants or wanders", "Normal in joined rounds", "Keep it at the back, or turn after each round to keep it straighter"),
    ("Too tight once worn", "Tight tension or too few stitches round", "Go up a hook size, or add one more increase round before working even"),
    ("Too big once finished", "Loose tension, or the top was too wide", "Pull back and redo; for a quick save, thread elastic or a drawstring through the brim"),
    ("Brim flares or waves", "Brim stitches looser than the hat", "Work the brim a hook size smaller, or sc2tog every 10th stitch in the first brim round"),
    ("Lost count of stitches", "Missed the first or last stitch of a round", "Count after every increase round: always a multiple of the start number; mark the first stitch"),
]
CH52_F = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in CH52_FIX)

_ch52_rect = f'''<h2 id="rectangle">The easiest crochet hat: a ribbed rectangle with no increases</h2>
<p>If a circle feels like too much counting, make the hat flat. You crochet a rectangle in rows, working into the <strong>back loop only</strong> so the rows look like ribbing, fold it in half, seam it and gather the top closed. There's no shaping at all, so it's a good first hat (and a good hat for a crocheter who only knows one stitch).</p>
{_rect52_svg()}
<ol><li><strong>Chain the hat's height.</strong> Swatch first, then chain enough for the height in the table plus one turning chain. The chain runs up and down the head.</li>
<li><strong>Work rows in the back loop.</strong> Single crochet (firmest), half double or double crochet (quickest), always into the back loop only. Turn and repeat until the piece measures the "around" number from the first row to the last.</li>
<li><strong>Seam.</strong> Fold the rectangle so the first row meets the last row and slip stitch them together on the wrong side. Turn it right side out.</li>
<li><strong>Gather the top.</strong> Thread a long tail (about 20 in) on a tapestry needle, run it in and out of the row ends round one open edge, pull tight and knot. If a hole is left, sew a few stitches across it.</li>
<li><strong>Fold up the brim</strong> and add a <a href="{href("how-to-make-a-pom-pom.html")}">pom pom</a> if you like.</li></ol>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Size</th><th scope="col">Head</th><th scope="col">Rectangle: around (rows)</th><th scope="col">Height with fold-up brim (chain)</th><th scope="col">Height, no fold</th></tr></thead><tbody>{CH52_S}</tbody></table></div>
<p>The "around" length is 2 to 3 in less than the head because back-loop ribbing stretches a lot; the fold-up brim adds about 2.5 to 3 in to the height. These are our estimates from the hat size chart and published rectangle hats; very stretchy yarn can lose another inch. Try the tube round your head before you seam: it should feel snug but slip on easily.</p>
'''

_ch52_fix = f'''<h2 id="problems">Crochet hat problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Cause</th><th scope="col">Fix</th></tr></thead><tbody>{CH52_F}</tbody></table></div>
<p>The best fix is checking early: once the flat top is done, measure it across against the writer's number, and try the hat on every few rounds after that. Pulling back two rounds is quicker than a hat that never fits. Acrylic won't shrink to fit, and hot-washing wool is too unpredictable to rely on.</p>
'''

_h_fix0 = chp.index('<h2>Crochet hat problems and fixes</h2>')
_h_fix1 = chp.index('<h2>Ribbed brim with post stitches</h2>')
chp = chp[:_h_fix0] + _ch52_fix + '<h2 id="rib">Ribbed brim with post stitches</h2>' + chp[_h_fix1 + len('<h2>Ribbed brim with post stitches</h2>'):]
_h_gift = '<h2>Gifting or selling hats</h2>'
_i = chp.index(_h_gift)
chp = chp[:_i] + _ch52_rect + chp[_i:]
_n0 = chp.index('<p class="note">Hat sizes follow the Craft Yarn Council')
_n1 = chp.index('</p>', _n0) + 4
chp = chp[:_n0] + ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> hat sizes follow the Craft Yarn Council head ranges (as on our hat size chart); '
                   'start numbers and the circle method are standard crochet technique, checked against LoveCrafts, AllFreeCrochet, Marly Bird and Mama in a Stitch top-down hat tutorials; '
                   'the rectangle hat against Marching North, Make and Do Crew and Crochet 365 Knit Too; fixes for a hat that\'s too big against AllFreeCrochet. '
                   'Round heights, rectangle sizes and yarn amounts are our estimates, so try the hat on as you go. Tables, drawings, wording and the writer are our own. Last checked 27 December 2026.</div>') + chp[_n1:]
_q1 = chp.index('</div>', chp.index('<div class="quick">')) + 6
chp = chp[:_q1] + ('\n<p class="sub" style="margin-top:10px">Updated 27 December 2026. Also on this page: <a href="#problems">10 hat problems and their fixes</a>, '
                   '<a href="#rib">a ribbed post stitch brim</a> and <a href="#rectangle">the easiest hat of all: a rectangle with no increases</a>.</p>') + chp[_q1:]
assert 'id="rectangle"' in chp and 'id="problems"' in chp and 'id="rib"' in chp and "Updated 27 December 2026" in chp and "Last checked 27 December 2026" in chp
ch_faq += [
    ("What is the easiest crochet hat for a beginner?", "A rectangle hat: crochet a flat rectangle in the back loop only, fold it in half, slip stitch the first row to the last, and gather the top closed with a running stitch. There are no increases to count."),
    ("How big should a rectangle be for a crochet hat?", "For an average 22 in adult head, about 19.5 in long (the way round the head) by 12 in tall with a fold-up brim, or 9.5 in without. The length is 2 to 3 in less than the head because back-loop ribbing stretches (our estimates)."),
    ("Why does my crochet hat look like a mushroom?", "The flat top is too wide. Take out the last increase round and work even from there, so the top is about the hat's width around divided by 3.14 (around 6.2 in across for an adult)."),
    ("How do I fix a crochet hat that is too big?", "Pull back to the top and redo it with fewer stitches or a smaller hook. For a quick save, thread elastic or a drawstring through the brim, or take out a few rounds if it's only too long."),
]
