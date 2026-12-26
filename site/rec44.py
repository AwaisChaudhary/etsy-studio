# 26 Dec 2026 RECOVERY run 44: improve /how-to-knit-a-scarf (exec'd from plan13.py just before its SHOP_FOR/page() call).
# Patches ksp (page body) and ks_faq in place. Drawings, tables and the fringe calculator maths are ours.
# Sources (read 26 Dec 2026): Jessie At Home "Step by step guide to knitting neat garter stitch edges" (updated 19 Sep 2023:
# slip the first stitch of every row purlwise with yarn in front, move yarn to the back without wrapping it over the needle,
# knit the last stitch of every row); Woolly Wormhead "Garter stitch slipped stitch selvedge" (19 May 2016: chain-like edge,
# can be a little loose depending on yarn and gauge); KnittingHelp forum "My scarf keeps getting wider" (stitches not slid off,
# yarn overs, knitting into the slack between stitches, tight cast on then looser knitting = flare); ChristaCoDesign
# "How to add fringe to a crochet or knit scarf" (updated 30 Oct 2026: double the finished length and add 1-2 in; every stitch or
# every other stitch; fold, pull loop through, pull ends through loop, trim after); Dummies "How to add fringe to crochet"
# (updated 4 Apr 2017: several strands per fringe, fold, loop through with a hook, ends through loop, trim even);
# Hooked by Robin "How to add a fringe to a crochet scarf" (double it and cut; 3 strands; work scarf tails into the fringe).
_N4, _B4, _T4, _G4, _P4 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#d97aa0"
def _t4(x, y, t, s=12, a="middle", f=_N4, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _edge44_svg():
    s = '<rect width="560" height="270" fill="#fff"/>'
    s += _t4(280, 22, "Garter scarf edges: plain vs slipped first stitch", 13, w="700")
    heads = [("Knit every stitch", "uneven bumps and loose loops"), ("Slip the first stitch", "a neat chain up each side")]
    for p in range(2):
        ox = 8 + p * 276
        s += f'<rect x="{ox}" y="34" width="268" height="228" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t4(ox + 134, 56, heads[p][0], 12, w="700") + _t4(ox + 134, 72, heads[p][1], 11)
        x0, x1 = ox + 64, ox + 204
        s += f'<rect x="{x0}" y="86" width="{x1 - x0}" height="164" fill="#f2e6cf"/>'
        for r in range(11):
            y = 96 + r * 14
            d = f"M{x0} {y}" + "".join(f" q7 -7 14 0" for _ in range(10))
            s += f'<path d="{d}" fill="none" stroke="{_T4}" stroke-width="2.6"/>'
        if p == 0:
            for r in range(11):
                y = 92 + r * 14
                dl = 6 + (r * 5) % 9
                dr = 5 + (r * 7) % 10
                s += f'<path d="M{x0} {y} q-{dl} 2 -{dl} 7 q0 5 {dl} 7" fill="none" stroke="{_T4}" stroke-width="2.6"/>'
                s += f'<path d="M{x1} {y} q{dr} 2 {dr} 7 q0 5 -{dr} 7" fill="none" stroke="{_T4}" stroke-width="2.6"/>'
            s += _t4(ox + 30, 170, "uneven", 11, f=_B4, w="700") + _t4(ox + 238, 170, "loopy", 11, f=_B4, w="700")
        else:
            for r in range(6):
                y = 92 + r * 28
                for xx in (x0 - 8, x1 + 8):
                    s += f'<path d="M{xx - 7} {y} L{xx} {y + 26} L{xx + 7} {y}" fill="none" stroke="{_B4}" stroke-width="3" stroke-linejoin="round"/>'
            s += _t4(ox + 30, 170, "chain", 11, f=_B4, w="700") + _t4(ox + 238, 170, "chain", 11, f=_B4, w="700")
    return ('<svg viewBox="0 0 560 270" role="img" aria-label="Two garter stitch swatches. Left: knitting every stitch leaves uneven bumps and loose loops along both edges. '
            'Right: slipping the first stitch of every row gives a neat chain of V shapes up each edge, one V for every two rows.">' + s + '</svg>')


def _fringe44_svg():
    s = '<rect width="560" height="250" fill="#fff"/>'
    s += _t4(280, 22, "Adding fringe: fold, pull a loop through, pull the ends through", 13, w="700")
    heads = ["1. Fold the strands", "2. Hook a loop through", "3. Ends through, tighten"]
    for p in range(3):
        ox = 8 + p * 184
        s += f'<rect x="{ox}" y="34" width="176" height="208" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t4(ox + 88, 56, heads[p], 12, w="700")
        cx = ox + 88
        if p == 0:
            for k in range(3):
                dx = (k - 1) * 6
                s += f'<path d="M{cx - 20 + dx} 226 L{cx - 4 + dx} 84 Q{cx + dx} 74 {cx + 4 + dx} 84 L{cx + 20 + dx} 226" fill="none" stroke="{_B4}" stroke-width="2.4"/>'
            s += _t4(cx + 22, 92, "fold", 11, a="start", f=_N4, w="700")
            s += _t4(cx, 240, "3 strands, folded in half", 10)
        else:
            s += f'<rect x="{ox + 14}" y="80" width="148" height="44" fill="#f2e6cf"/>'
            for r in range(3):
                d = f"M{ox + 14} {90 + r * 14}" + "".join(" q7 -7 14 0" for _ in range(10))
                s += f'<path d="{d}" fill="none" stroke="{_T4}" stroke-width="2.4"/>'
            s += _t4(cx, 75, "scarf end", 10, f=_T4, w="700")
            if p == 1:
                s += f'<path d="M{cx - 4} 150 C{cx - 14} 120 {cx - 10} 96 {cx} 92 C{cx + 10} 96 {cx + 14} 120 {cx + 4} 150" fill="none" stroke="{_B4}" stroke-width="2.6"/>'
                s += f'<path d="M{cx - 4} 150 L{cx - 22} 228 M{cx + 4} 150 L{cx + 22} 228" stroke="{_B4}" stroke-width="2.4"/>'
                s += f'<path d="M{cx + 54} 60 L{cx + 2} 98" stroke="{_G4}" stroke-width="5" stroke-linecap="round"/><path d="M{cx + 2} 98 q-6 2 -4 -6" fill="none" stroke="{_G4}" stroke-width="3"/>'
                s += _t4(cx + 58, 160, "loop", 11, f=_B4, w="700")
            else:
                s += f'<path d="M{cx - 10} 112 Q{cx} 124 {cx + 10} 112 L{cx + 10} 132 L{cx - 10} 132 Z" fill="{_P4}" stroke="{_B4}" stroke-width="2"/>'
                for k in range(6):
                    dx = (k - 2.5) * 4
                    s += f'<path d="M{cx + dx} 132 L{cx + dx * 1.6} 222" stroke="{_B4}" stroke-width="2.2"/>'
                s += f'<path d="M{ox + 30} 222 H{ox + 146}" stroke="{_N4}" stroke-width="1.6" stroke-dasharray="4 3"/>'
                s += _t4(cx, 240, "trim level when all are on", 10)
    return ('<svg viewBox="0 0 560 250" role="img" aria-label="Three panels. One: three strands of yarn folded in half. Two: a crochet hook pulls the folded loop through a stitch at the end of the scarf. '
            'Three: the cut ends pulled through the loop make a knot; a dashed line shows trimming the fringe level.">' + s + '</svg>')


KS44_PROBS = [
    ("Scarf keeps getting wider", "Extra stitches: a yarn over when the yarn goes over the needle by mistake, a stitch left on the left needle and knitted again, or knitting into the slack strand between stitches", "Count every few rows. If you're one or two over, knit 2 together near the edge; if many, rip back to the last right count"),
    ("Scarf getting narrower", "A dropped stitch, or two stitches knitted together by accident", f'Look for a ladder or a loose loop and <a href="{href("how-to-fix-a-dropped-stitch.html")}">pick it back up</a>'),
    ("Flares out just above the cast on", "Tight cast on, then looser knitting", "Cast on with a needle one or two sizes bigger, or over two needles held together, and start again"),
    ("Edges roll into a tube", "Stockinette (knit a row, purl a row)", "Use garter, seed or rib, or knit the first and last 4 stitches of every row for a garter border"),
    ("Loose, loopy or uneven edges", "The first stitch of each row is worked loosely", "Slip the first stitch of every row for a chain edge (below), or give the second stitch a firm tug"),
    ("Holes in the middle", "Yarn in front while knitting makes an accidental yarn over", "On the next row drop that extra loop off the needle, then tidy with the needle tip; keep the yarn at the back for knit stitches"),
    ("Fabric is stiff, like cardboard", "Needles too small for the yarn, or very tight hands", "Go up one or two needle sizes; garter should bend easily"),
    ("Runs out of yarn mid-row", "Not enough left for a full row", "Join new balls at the start of a row. Roughly, a row uses 3 to 4 times the scarf's width (our rule of thumb)"),
]
KS44_P = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in KS44_PROBS)

_ks44 = f'''<h2 id="problems">Beginner scarf problems: what you see and how to fix it</h2></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>{KS44_P}</tbody></table></div></div>
<div class="narrow prose">
<p>The single best habit: count your stitches at the end of every few rows. A scarf only changes width when the count changes.</p>
<h2 id="edges">How do you get neat edges on a garter stitch scarf?</h2>
<figure class="gq-fig" style="max-width:none">{_edge44_svg()}</figure>
<p>Slip the first stitch of every row. It makes a tidy chain up both sides instead of bumps and loops, and it's easy once you've done it twice:</p>
<ol><li><strong>Bring the yarn to the front</strong> before you start the row.</li>
<li><strong>Slip the first stitch purlwise:</strong> put the right needle into it as if to purl and move it across without knitting it.</li>
<li><strong>Take the yarn to the back between the needles.</strong> Don't take it over the top of the needle, or you've made an extra stitch.</li>
<li><strong>Knit to the end, including the last stitch.</strong> Always knit the last one; slipping both ends makes a gap.</li></ol>
<p>Each chain link covers two rows. If the edge comes out a little loose with your yarn, pull the yarn snug on the second stitch. If slipping feels fiddly in your first few rows, wait: plain garter is fine and you can start the chain edge on the next scarf.</p>
<h2 id="fringe">How to add fringe to a knitted scarf</h2>
<figure class="gq-fig" style="max-width:none">{_fringe44_svg()}</figure>
<ol><li><strong>Cut the strands.</strong> Each strand is folded in half, so cut it <strong>twice the finished fringe length plus 1 to 2 in</strong> for the knot. For a 5 in fringe, cut about 12 in. A quick way: wrap the yarn round a piece of card half that height, then cut along one edge.</li>
<li><strong>Group and fold.</strong> Hold 2 or 3 strands together (1 for a skinny scarf, more for a thick fringe) and fold them in half.</li>
<li><strong>Pull a loop through.</strong> Put a crochet hook through a stitch at the scarf end from one side, catch the fold and pull it through to make a loop.</li>
<li><strong>Pull the ends through the loop</strong> and tug gently to tighten. Use the same side of the scarf for every bundle so the knots match.</li>
<li><strong>Space them evenly:</strong> every stitch or every other stitch works well on a garter scarf. Work both ends the same.</li>
<li><strong>Trim last.</strong> Lay the scarf flat, smooth the fringe and cut it level with a ruler as a guide.</li></ol>
<p>Tip: tuck the scarf's cast-on and bind-off tails into a fringe bundle instead of weaving them in.</p>
</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Fringe calculator</h3>
<div class="row2"><div class="field"><label for="kfr-n">Stitches across the scarf end</label><input type="number" id="kfr-n" value="32" min="4" max="200" step="1" inputmode="numeric"></div>
<div class="field"><label for="kfr-e">A bundle in</label><select id="kfr-e"><option value="1">every stitch</option><option value="2" selected>every other stitch</option><option value="3">every 3rd stitch</option><option value="4">every 4th stitch</option></select></div></div>
<div class="row2"><div class="field"><label for="kfr-s">Strands per bundle</label><select id="kfr-s"><option value="1">1 (skinny scarf)</option><option value="2">2</option><option value="3" selected>3</option><option value="4">4 (thick fringe)</option></select></div>
<div class="field"><label for="kfr-l">Finished fringe length (in)</label><input type="number" id="kfr-l" value="5" min="1" max="20" step="0.5" inputmode="decimal"></div></div>
</div><div class="result" aria-live="polite" id="kfr-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<p class="note">How we checked this page: yarn weights and gauge ranges against the Craft Yarn Council standards; the chain edge against Jessie At Home and Woolly Wormhead; scarves that grow or flare against KnittingHelp forum answers from experienced knitters; fringe length, bundles and spacing against ChristaCoDesign, Dummies and Hooked by Robin. The problem table, drawings and fringe calculator are ours. Last checked 26 December 2026.</p>
'''

_old_mist = ksp[ksp.index('<h2>Beginner scarf mistakes and fixes</h2>'):ksp.index('<h2>How long does it take to knit a scarf?</h2>')]
ksp = ksp.replace(_old_mist, _ks44, 1)
_anch = '<h2>How long does it take to knit a scarf?</h2>'
assert _anch in ksp
ksp = ksp.replace(_anch, '<h2 id="time">How long does it take to knit a scarf?</h2>', 1)
_q_old = ksp[ksp.index('<div class="quick">'):ksp.index('</div>', ksp.index('<div class="quick">')) + 6]
_q_new = ('<div class="quick"><strong>Quick answer:</strong> with <strong>worsted yarn and 5 mm (US 8) needles</strong>, cast on about '
          '<strong>27 to 32 stitches</strong> (6 to 7 in wide) and <strong>knit every row</strong> until the scarf is about <strong>60 to 70 in '
          '(150 to 180 cm)</strong> long. Bind off and weave in the ends; an adult scarf takes about 2 skeins of 200 yd worsted (our estimate; '
          'the <a href="' + href("scarf-size-chart.html") + '">scarf size calculator</a> works it out for your yarn).</div>'
          '\n<p class="sub" style="margin-top:10px">Updated 26 December 2026. Also on this page: <a href="#problems">fixes for a scarf that grows, '
          'flares or curls</a>, <a href="#edges">neat chain edges</a> and <a href="#fringe">how to add fringe</a> with a fringe calculator.</p>')
ksp = ksp.replace(_q_old, _q_new, 1)
assert 'id="fringe"' in ksp and "Updated 26 December 2026" in ksp
ks_faq += [
    ("How do you add fringe to a knitted scarf?", "Cut strands twice the finished fringe length plus 1 to 2 in, fold 2 or 3 together, pull the fold through an end stitch with a crochet hook, pull the ends through that loop and tighten. Space bundles every stitch or every other stitch, then trim level."),
    ("How long should I cut fringe for a scarf?", "Double the finished length you want and add 1 to 2 in for the knot. For a 5 in fringe, cut strands about 12 in long."),
    ("How do I get neat edges on a garter stitch scarf?", "Slip the first stitch of every row purlwise with the yarn in front, take the yarn to the back between the needles, and knit the rest of the row including the last stitch. You get a neat chain up each side."),
    ("Why does my knitted scarf flare out at the bottom?", "The cast on is tighter than your knitting. Cast on with a needle one or two sizes bigger, or over two needles held together."),
]
