# 25 Dec 2026 RECOVERY run 37: improve /how-to-cast-on-knitting (exec'd from build.py just before its page() call).
# Patches cn (page body) and cn_faq in place. Drawings and tables are ours.
# Sources (read 25 Dec 2026): Nimble Needles "How to do the knitted cast-on" (slip knot on left needle, knit into it, keep the
# loop, slip it back past the taper or stitches tighten; moderately stretchy, looser than long-tail, cable cast on almost the same
# but less stretchy); Studio Knit "Knitted cast on" (same motion as a knit stitch, new loop placed knitwise on the left needle,
# short tail only); LoveCrafts "Cable cast on" (needle between the last two stitches; straight, sturdy edge, not for stretchy
# edges); Sarah Maker "Long tail cast on" (slip knot counts as a stitch; purl bumps on the other side; start on a WS row to hide
# them, your call; two needles or 1-2 sizes up if tight; overestimate the tail); Elizabeth Smith Knits "First row after cast on:
# RS or WS?" (depends; garter row 1 RS, ribbing row 1 WS; subjective); Handy Little Me "How to fix common knitting mistakes"
# (tight = pulling too hard / size up, loose = size down; count stitches regularly).
_N7, _B7, _T7, _G7, _S7 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#5b6b94"
def _t7(x, y, t, s=12, a="middle", f=_N7, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

def _kco_panel(ox, step):
    s = f'<rect x="{ox+4}" y="34" width="176" height="176" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
    # left needle (horizontal, tip to the right) with stitches
    s += f'<line x1="{ox+14}" y1="150" x2="{ox+108}" y2="150" stroke="{_S7}" stroke-width="6" stroke-linecap="round"/>'
    s += f'<path d="M{ox+108} 147 L{ox+118} 150 L{ox+108} 153 Z" fill="{_S7}"/>'
    n = 2 if step < 3 else 3
    for i in range(n):
        x = ox + 40 + i * 22
        s += f'<ellipse cx="{x}" cy="150" rx="8" ry="15" fill="none" stroke="{_N7}" stroke-width="3"/>'
    lx = ox + 40 + (n - 1) * 22  # first stitch on the left needle (nearest the tip)
    if step == 1:
        # right needle into the front stitch, front to back, yarn wrapped
        s += f'<line x1="{ox+170}" y1="70" x2="{lx+4}" y2="146" stroke="{_T7}" stroke-width="6" stroke-linecap="round"/>'
        s += f'<path d="M{lx+30} 122 q-14 -10 -2 -22 q10 -6 14 6" fill="none" stroke="{_B7}" stroke-width="3"/>'
        s += f'<path d="M{lx+42} 106 L{ox+170} 186" stroke="{_B7}" stroke-width="3" fill="none"/>'
        s += _t7(ox+92, 58, "1. Knit into the", 12, w="700") + _t7(ox+92, 74, "first stitch, wrap", 12, w="700")
    elif step == 2:
        # loop pulled through and stretched out, still on the left needle
        s += f'<line x1="{ox+170}" y1="112" x2="{lx+40}" y2="112" stroke="{_T7}" stroke-width="6" stroke-linecap="round"/>'
        s += f'<ellipse cx="{lx+28}" cy="128" rx="14" ry="22" fill="none" stroke="{_B7}" stroke-width="3"/>'
        s += f'<path d="M{lx+42} 128 L{ox+170} 190" stroke="{_B7}" stroke-width="3" fill="none"/>'
        s += _t7(ox+92, 58, "2. Pull a loop through;", 12, w="700") + _t7(ox+92, 74, "don't drop the old one", 12, w="700")
    else:
        # new loop now on the left needle (berry), past the taper
        s += f'<ellipse cx="{lx}" cy="150" rx="8" ry="15" fill="none" stroke="{_B7}" stroke-width="3.5"/>'
        s += f'<path d="M{lx+2} 166 Q{lx+40} 190 {ox+170} 194" stroke="{_B7}" stroke-width="3" fill="none"/>'
        s += f'<path d="M{lx+36} 112 L{lx+8} 128" stroke="{_G7}" stroke-width="3" marker-end="url(#ar37)"/>'
        s += _t7(ox+92, 58, "3. Put the loop on the left", 12, w="700") + _t7(ox+92, 74, "needle, past the taper", 12, w="700")
        s += _t7(lx+2, 200, "new stitch", 11, f=_B7, w="700")
    return s

def _kco_svg():
    s = '<defs><marker id="ar37" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M1 1 L9 5 L1 9" fill="none" stroke="#1f2a44" stroke-width="2"/></marker></defs>'
    s += '<rect width="560" height="250" fill="#fff"/>'
    s += _t7(280, 22, "Knitted cast on: the knit stitch, but the new loop goes back on the left needle", 13, w="700")
    for i in range(3):
        s += _kco_panel(4 + i * 184, i + 1)
    s += _t7(280, 236, "Grey: left needle. Teal: right needle. Berry: working yarn and the new stitch. Our own drawing, not to scale.", 11, f=_S7)
    return ('<svg viewBox="0 0 560 250" role="img" aria-label="Knitted cast on in three steps: knit into the first stitch on the left needle and wrap the yarn, pull a loop through without dropping the old stitch, then put the new loop on the left needle past the taper. Repeat.">' + s + '</svg>')

CN37_PROBS = [
    ("Edge won't stretch, puckers or pulls in", "Stitches cast on too tight, often from yanking the yarn after each one", "Cast on with a needle 1 or 2 sizes bigger, or over two needles held together, then knit row 1 on the pattern needle"),
    ("Edge is loopy and flares out", "Too much space left between stitches, or a needle far too big", "Snug each stitch so it touches its neighbour but still slides; use the pattern needle or one size up only"),
    ("Some stitches big, some small", "Tension changes as you go, or stitches bunched at the tip", "Push finished stitches down the needle as you go and snug every one the same way; it evens out after a few rows"),
    ("Ran out of tail near the end", "Tail guessed too short", "Pull out and redo with the tail from our table, or add the last few stitches with the knitted cast on"),
    ("Can't get the needle into stitches on row 1", "Knitted or cable stitches left on the needle's taper, so they tightened", "Slide each new stitch right onto the full width of the needle before making the next"),
    ("Wrong number of stitches", "Lost count, or forgot the slip knot counts", "Count in tens, and put a marker after every 20; in long-tail and knitted cast ons the slip knot is stitch 1"),
    ("Purl bumps on the front of a stockinette piece", "Row 1 was worked as a right-side row after a long-tail cast on", "Your choice: many knitters treat row 1 as a wrong-side row to hide them; follow the pattern if it says"),
    ("A twist in a hat or sock after joining", "Cast on edge spiralled round the circular needle before the join", "Check the edge lies on the inside all the way round before you join; after a round it can't be fixed, so start again"),
]
CN37_P = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in CN37_PROBS)

_cn37 = f'''<h2 id="knitted">How do you do the knitted cast on?</h2>
<p>The knitted cast on is the knit stitch with one change: you keep the new loop and put it on the left needle. There is no tail to guess, which is why many teachers start beginners on it.</p>
<figure class="co-fig">{_kco_svg()}<figcaption class="note">Our drawing, right-handed. Repeat step 1 to 3 into the newest stitch each time.</figcaption></figure>
<ol><li>Make a slip knot with a short tail (6 in is plenty) and put it on the <strong>left</strong> needle. It counts as stitch 1.</li>
<li>Put the right needle into it from front to back, as if to knit, and wrap the yarn round the right needle the usual way.</li>
<li>Pull the loop through, but <strong>don't</strong> drop the old stitch off the left needle.</li>
<li>Put the new loop on the left needle and slide it past the taper onto the full width of the needle. Stitches left on the thin tip tighten and are hard to knit.</li>
<li>Knit into that new stitch and repeat until you have enough.</li></ol>
<p><strong>Cable cast on:</strong> the same moves, but from the third stitch on you put the right needle <em>between</em> the last two stitches instead of into the last one. It gives a firmer, straight, corded edge: good for bags, dishcloths and button bands, but not for brims that must stretch.</p>
<h2 id="problems">Cast on problems and how to fix them</h2>
<p>Find what you see in the left column. Most cast on problems come from tension, and fixing the cast on is only one row of work.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>{CN37_P}</tbody></table></div></div>
<div class="narrow prose">
<h2 id="count">How do I count cast on stitches?</h2>
<p>Count the loops sitting on the needle, not the bumps along the bottom edge. Each loop is one stitch, and in the long-tail and knitted cast ons the slip knot counts too.</p>
<ul><li><strong>Count in tens</strong> by sliding 10 stitches along with a fingertip at a time, then count the groups.</li>
<li><strong>Use markers</strong> for big numbers: put a stitch marker on the needle after every 20 or 25 stitches as you cast on. A blanket of 180 stitches is then 9 groups to check, not 180.</li>
<li><strong>Count twice</strong> before you join in the round or start a pattern repeat. A stitch out at the start shows in every row.</li>
<li>If the count is one or two short and you used the long-tail, you can add them with the knitted cast on at the end; one too many can be knitted together on row 1.</li></ul>
<p class="note">How we checked this page: long-tail steps, tail lengths and tight-edge fixes against Marly Bird, Elizabeth Smith Knits and Sarah Maker; the knitted cast on against Nimble Needles and Studio Knit; the cable cast on against LoveCrafts; right side or wrong side after a long-tail cast on against Sarah Maker and Elizabeth Smith Knits (both say it's your choice unless the pattern says). Drawings, tables and the tail estimates are our own. Last checked 25 December 2026.</p>
'''

_anchor37 = '<p>What next? Cast on and ready'
assert _anchor37 in cn
cn = cn.replace(_anchor37, _cn37 + _anchor37, 1)
_note37 = '<p class="note">Our own drawings, shown for right-handed knitting. The slip knot counts as your first stitch.</p>'
assert _note37 in cn
cn = cn.replace(_note37, _note37 + '\n<p class="sub" style="margin-top:10px">Updated 25 December 2026. Also on this page: <a href="#knitted">the knitted cast on (no tail)</a>, <a href="#problems">cast on problems and fixes</a> and <a href="#count">counting your stitches</a>.</p>', 1)
cn_faq += [
    ("How do you do the knitted cast on?", "Make a slip knot on the left needle, knit into it without dropping it, and put the new loop back on the left needle, past the taper. Knit into the newest stitch and repeat. It needs no long tail."),
    ("What is the difference between the knitted and cable cast on?", "Both start the same way. In the cable cast on you put the needle between the last two stitches instead of into the last one, which gives a firmer, corded edge that stretches less."),
    ("Why are my cast on stitches uneven?", "Your tension changes from stitch to stitch. Snug every stitch the same way so it touches its neighbour but still slides, and push finished stitches down the needle. Small differences even out after a few rows."),
    ("Does the slip knot count as a cast on stitch?", "Yes, in the long-tail and knitted cast ons the slip knot is your first stitch. The exception is a two-strand long-tail cast on, where you drop the slip knot at the end of the first row."),
]
