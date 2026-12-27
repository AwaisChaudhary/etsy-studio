# 27 Dec 2026 RECOVERY run 53: improve /how-to-knit-a-hat (exec'd from plan16.py just before its SHOP_FOR/page() call).
# Patches khp (page body) and kh_faq in place. Drawings and tables are ours, wording our own.
# Sources (read 27 Dec 2026): Handy Little Me "How to knit a hat on straight needles" (modified 3 Dec 2026: flat hat, cast-on is the
# full width, rib brim, decreases then thread the tail through, mattress stitch from the top with right side facing);
# Sheep and Stitch "How to knit a hat on straight needles" (updated 3 Apr 2025: stocking stitch flat, crown decreases on right-side
# rows with purl rows between, seam yarn about 3x the seam length, mattress stitch); Gina Michele "How to knit a hat on straight
# needles" (updated 29 Apr 2026: k2, p2 flat, gather and mattress stitch); Dummies "How to make circular-knit hats for adults"
# (updated 14 Apr 2017: 0.5-1.5 in negative ease, hemmed brims less stretchy, rolled brim a needle size smaller, needle options:
# DPNs, long circular magic loop, two circulars, 16 in circular + DPNs for the crown) and "Laddering: a potential problem in circular
# knitting" (2016: ladders only at needle joins; snug first two stitches; shift stitches; 5 DPNs not 4); KnitPro "How to prevent
# ladders when knitting in the round" (4 Jan 2024: tighten the 2nd stitch, slip stitches along, tug or darn existing ladders);
# Purl Soho "How to knit the right hat size" (modified 17 Mar 2026: about 13% negative ease, ribbing needs more and thick yarn less,
# gradual decreases give a pointy top, decrease every round once 2-4 sts are left between decreases); AllFreeKnitting "Knit hat too
# loose" (elastic thread in the brim, lining, darts, fold the brim, blocking only lasts until worn).
_N3, _B3, _T3, _G3, _M3 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"
def _t3(x, y, t, s=12, a="middle", f=_N3, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _flat53_svg():
    s = '<rect width="560" height="260" fill="#fff"/>'
    s += _t3(280, 22, "A hat on straight needles: knit it flat, seam it, close the top", 13, w="700")
    heads = ["1. Knit a flat piece", "2. Fold and mattress stitch", "3. Gather the top"]
    for p, h in enumerate(heads):
        ox = 8 + p * 184
        s += f'<rect x="{ox}" y="34" width="176" height="216" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t3(ox + 88, 56, h, 11.5, w="700")
    # panel 1: rib band at bottom, stocking body, tapering crown with decrease lines
    L, R = 34, 170
    s += f'<path d="M{L} 196 V112 L{L + 18} 78 H{R - 18} L{R} 112 V196 Z" fill="#f6dbe6" stroke="{_B3}" stroke-width="3"/>'
    s += f'<rect x="{L}" y="170" width="{R - L}" height="26" fill="#d8efec" stroke="{_T3}" stroke-width="3"/>'
    for x in range(L + 6, R - 2, 8):
        s += f'<path d="M{x} 173 V193" stroke="{_T3}" stroke-width="3" opacity=".55"/>'
    for k in range(5):
        x = L + 14 + k * 27
        s += f'<path d="M{x} 102 L{x + 3} 84" stroke="{_B3}" stroke-width="2" stroke-dasharray="3 3"/>'
    s += _t3(102, 145, "knit on the right side,", 10, f=_M3) + _t3(102, 158, "purl on the wrong side", 10, f=_M3)
    s += _t3(102, 120, "k2tog on right-side rows", 9.5, f=_B3, w="700")
    s += _t3(102, 216, "rib brim at the bottom", 10.5, f=_T3, w="700")
    s += _t3(102, 232, "same cast-on as in the round", 10.5, f=_M3)
    # panel 2: tube with zigzag mattress stitch seam
    cx = 8 + 184 + 88
    s += f'<path d="M{cx - 48} 84 V188 M{cx + 48} 84 V188" stroke="{_B3}" stroke-width="3"/>'
    s += f'<ellipse cx="{cx}" cy="84" rx="48" ry="11" fill="#f6dbe6" stroke="{_B3}" stroke-width="3"/>'
    s += f'<path d="M{cx - 48} 188 A48 11 0 0 0 {cx + 48} 188" fill="none" stroke="{_T3}" stroke-width="3"/>'
    s += f'<path d="M{cx - 8} 96 V190 M{cx + 8} 96 V190" stroke="{_N3}" stroke-width="1.5" opacity=".45"/>'
    z = " ".join(f"L{cx + (8 if i % 2 else -8)} {100 + i * 9}" for i in range(1, 10))
    s += f'<path d="M{cx - 8} 100 {z}" fill="none" stroke="{_G3}" stroke-width="2.5"/>'
    s += _t3(cx, 214, "pick up the bar between the", 10.5, f=_B3, w="700") + _t3(cx, 229, "edge stitches, side to side", 10.5, f=_B3, w="700")
    # panel 3: finished hat with gathered top
    cx = 8 + 368 + 88
    s += f'<path d="M{cx - 52} 190 C{cx - 52} 124 {cx - 14} 96 {cx} 92 C{cx + 14} 96 {cx + 52} 124 {cx + 52} 190 Z" fill="#f6dbe6" stroke="{_B3}" stroke-width="3"/>'
    for k in (-34, -17, 17, 34):
        s += f'<path d="M{cx} 96 Q{cx + k * 0.7} 140 {cx + k * 1.35} 172" fill="none" stroke="{_B3}" stroke-width="2" opacity=".45"/>'
    s += f'<rect x="{cx - 56}" y="168" width="112" height="24" rx="6" fill="#d8efec" stroke="{_T3}" stroke-width="2.5"/>'
    s += f'<circle cx="{cx}" cy="92" r="7" fill="{_G3}" stroke="{_N3}" stroke-width="1.5"/>'
    s += _t3(cx, 214, "thread the tail through", 10.5, f=_B3, w="700") + _t3(cx, 229, "the last stitches, pull tight", 10.5, f=_B3, w="700")
    return ('<figure class="co-fig"><svg viewBox="0 0 560 260" role="img" aria-label="Three steps of a hat knit on straight needles. A flat piece with a ribbed band '
            'at the bottom, plain stocking stitch above and a tapered top where the decreases are worked; the piece folded into a tube and joined with mattress '
            'stitch zigzagging between the two edges; the finished hat with the top drawn closed.">' + s + '</svg><figcaption class="note">Our own drawing.</figcaption></figure>')


KH53_FIX = [
    ("First rounds spiral round the needle", "The cast-on twisted when you joined", "No fix but starting again. Next time lay the needle flat with every stitch's bump facing in before the first stitch"),
    ("Loose columns (ladders) where needles meet", "Slack yarn at each change of double-pointed needle or magic loop", "Pull the second stitch on each needle snug, or move a few stitches along every few rounds. Tug an old ladder closed stitch by stitch with a needle tip"),
    ("Cast-on edge won't stretch over the head", "Tight cast-on", "Cast on over a needle one or two sizes larger, or use the long-tail cast on with a little space between stitches"),
    ("Brim flares out", "The brim is as loose as the body", "Work the brim on a needle one or two sizes smaller than the body, or use k1, p1 rib, which pulls in more"),
    ("Edge rolls up", "Plain stocking stitch always rolls", "That's a rolled brim. If you don't want it, start with 1.5 to 2 in of rib or garter"),
    ("Hat is too big", "Looser gauge than planned", "Measure gauge in the body. Quick saves: elastic thread run through the inside of the brim, a deeper folded brim, or a fleece lining. A full fix means knitting again with fewer stitches"),
    ("Hat is too short, ears show", "Crown started too early", "Pull back the crown, knit more plain rounds and decrease again. Measure from the cast-on edge, not the top of the rib"),
    ("Crown is pointy", "Too many plain rounds between decreases", "Decrease every round once 2 to 4 stitches are left in each section. Thick, stiff yarn stands up more"),
    ("Hole at the very top", "The tail wasn't pulled tight", "Thread the tail through the last stitches twice, pull hard and sew a stitch across before weaving in"),
    ("Small gap at the round join", "The first and last stitches are a bit loose", "Use the cast-on tail to sew the gap closed when you weave in the ends"),
]
KH53_F = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in KH53_FIX)

KH53_NEEDLES = [
    ("16 in (40 cm) circular + double-pointed needles", "Adult and child hats", "Easiest for the body; switch to double-pointed needles when the crown stops reaching round the cable"),
    ("Magic loop on one 32 to 40 in circular", "Any size, baby to adult", "One needle for the whole hat, no switching. Ladders can show where the loops are"),
    ("Double-pointed needles only (4 or 5)", "Baby hats, crowns", "Short and cheap. Five needles give fewer ladders than four"),
    ("Two 16 in circulars", "Any size", "Half the stitches on each. Keep the resting stitches on the cable"),
    ("Straight needles", "Any size, if you don't mind a seam", "Knit it flat and sew it up: see below"),
]
KH53_N = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in KH53_NEEDLES)

_kh53_needles = f'''<h2 id="needles">Which needles: circular, double-pointed or magic loop?</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Needles</th><th scope="col">Good for</th><th scope="col">Worth knowing</th></tr></thead><tbody>{KH53_N}</tbody></table></div>
<p>All of these give the same hat. If you only want to buy one needle, a long circular for the magic loop does every size. Use the needle size your yarn label suggests for the body; a size or two smaller for the brim keeps it snug.</p>
'''

_kh53_flat = f'''<h2 id="flat">How to knit a hat on straight needles</h2>
<p>No circular needle? Knit the same hat flat and sew one seam. Use the writer's numbers: the cast-on, brim depth, length and crown decreases stay the same; only the way you work the rows changes.</p>
{_flat53_svg()}
<ol><li><strong>Cast on</strong> the writer's number on straight needles. Leave a tail about three times the hat's height: you'll sew the seam with it.</li>
<li><strong>Rib the brim flat.</strong> With a multiple of 4 stitches, work <strong>k2, p2</strong> to the end on every row; with k1, p1 and an even number, work <strong>k1, p1</strong> on every row. The ribs line up on both sides.</li>
<li><strong>Knit the body</strong> in stocking stitch: knit the right-side rows, purl the wrong-side rows, until it reaches the writer's crown start.</li>
<li><strong>Shape the crown on right-side rows only.</strong> Work the writer's decrease round as a right-side row (for 88 stitches: k9, k2tog to the end), purl the next row, and keep going. Where the writer says "every round" near the top, decrease on right-side rows and purl back, or decrease on wrong-side rows too with p2tog.</li>
<li><strong>Close the top.</strong> Cut the yarn, thread it through the last stitches, pull tight and knot on the inside.</li>
<li><strong>Seam it.</strong> With the right side facing, sew from the top down with <strong>mattress stitch</strong>: pick up the bar between the edge stitch and the next one on one side, then the matching bar on the other side, and pull every few stitches so the seam closes flat. Turn the brim seam if you plan to fold it up, so it hides on the inside.</li></ol>
<p>The seam takes up a little width and sits at the back. Flat knitting suits a first hat if you already knit scarves: there's no joining, no twisting and no switching needles.</p>
'''

_kh53_fit = f'''<h2 id="fit">How tight should a knitted hat be?</h2>
<p>A hat should be <strong>smaller than the head</strong> so it stays on: our writer makes it 10 to 12% smaller (about 19.5 in for a 22 in head). Published guides range from about half an inch to nearly 3 in less, so there's room for taste. Stretchy ribbed hats can go smaller; thick chunky yarn and hemmed brims stretch less, so make those a little bigger. Measure the head round the forehead, just above the ears and round the back, then knit a swatch and measure your stitches per inch: a quarter of a stitch per inch out changes an adult hat by more than an inch.</p>
'''

_kh53_fix = f'''<h2 id="problems">Knit hat problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Cause</th><th scope="col">Fix</th></tr></thead><tbody>{KH53_F}</tbody></table></div>
<p>Try the hat on, still on its circular needle, when the body is an inch or two long: if it's clearly too big or tight, pull back then. Dropped a stitch? Catch it with a crochet hook: <a href="{href("how-to-fix-a-dropped-stitch.html")}">how to fix a dropped stitch</a>. Joining in the round is drawn step by step in <a href="{href("how-to-knit-in-the-round.html")}">how to knit in the round</a>.</p>
'''

_k0 = khp.index('<h2>Knit hat problems and fixes</h2>')
_k1 = khp.index('<h2>Gifting or selling hats</h2>')
khp = khp[:_k0] + _kh53_fix + _kh53_flat + khp[_k1:]
_k2 = khp.index('<h2>How many stitches to cast on for a hat?</h2>')
khp = khp[:_k2] + _kh53_needles + khp[_k2:]
_k3 = khp.index('<h2>How long should a knitted hat be before decreasing?</h2>')
khp = khp[:_k3] + _kh53_fit + khp[_k3:]
_n0 = khp.index('<p class="note">Hat sizes follow the Craft Yarn Council')
_n1 = khp.index('</p>', _n0) + 4
khp = khp[:_n0] + ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> hat sizes follow the Craft Yarn Council head ranges (as on our hat size chart) and gauges the CYC knit ranges; '
                   'the 8-section crown, ease and brim advice were checked against Dummies, Purl Soho and Knit Picks; the flat hat against Handy Little Me, Sheep and Stitch and Gina Michele; '
                   'ladders against Dummies and KnitPro; fixes for a loose hat against AllFreeKnitting. Row gauge and yarn amounts are our estimates, so measure as you go. '
                   'Tables, drawings, wording and the writer are our own. Last checked 27 December 2026.</div>') + khp[_n1:]
_q1 = khp.index('</div>', khp.index('<div class="quick">')) + 6
khp = khp[:_q1] + ('\n<p class="sub" style="margin-top:10px">Updated 27 December 2026. Also on this page: <a href="#needles">which needles to use</a>, '
                   '<a href="#fit">how tight a hat should be</a>, <a href="#problems">10 hat problems and fixes</a> and <a href="#flat">a hat on straight needles</a>.</p>') + khp[_q1:]
assert all(x in khp for x in ('id="needles"', 'id="fit"', 'id="problems"', 'id="flat"', "Updated 27 December 2026", "Last checked 27 December 2026"))
kh_faq[:] = [q for q in kh_faq if q[0] != "Can you knit a hat with straight needles?"]
kh_faq += [
    ("Can you knit a hat with straight needles?", "Yes. Cast on the same number of stitches, work the rib and body back and forth (knit right-side rows, purl wrong-side rows), do the crown decreases on right-side rows, gather the top and sew the side with mattress stitch."),
    ("How do I stop ladders when knitting a hat on double-pointed needles?", "Pull the second stitch on each needle snug, or move a few stitches onto the next needle every few rounds so the join keeps moving. Five double-pointed needles ladder less than four."),
    ("Why is my knitted hat brim flaring?", "The brim is as loose as the body. Knit the brim on a needle one or two sizes smaller, or use k1, p1 rib, which pulls in more than k2, p2."),
    ("How do I fix a knitted hat that is too big?", "The real fix is knitting it again with fewer stitches after checking your gauge. Quick saves: run elastic thread through the inside of the brim, fold the brim deeper, or add a fleece lining."),
    ("How much smaller than my head should a knitted hat be?", "About 10 to 13% smaller, so roughly 19 to 20 in for a 22 in head. Stretchy ribbed hats can be smaller; chunky or hemmed hats need a little less negative ease."),
]
