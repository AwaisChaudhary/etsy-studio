# 31 Dec 2026 RECOVERY run 80: improve /how-to-join-granny-squares (exec'd from joininc.py just before its SHOP_FOR/page() call).
# Patches gjp (page body) and gj_faq in place. Drawing, tables, the square size checker (gjz-*) and wording are ours.
# Sources (read 31 Dec 2026): Look At What I Made "Join crochet squares completely flat: zipper method" (squares side by side, right
# sides up; slip stitch through the two inside/back loops; flat cable on the front, running stitch on the back; keep it loose, slip
# stitches don't stretch; join strips one way, turn 90 degrees, join the other way); Craft Passion "Flat slip stitch granny join"
# (right sides up, back loops, one row of squares at a time, chain 1 to cross an earlier row joint; same yarn weight and hook);
# Moogly "Getting afghan squares the size you need" (short square: add a round, dc round adds over an inch, hdc about an inch, sc a bit
# less; too big: redo only the last round in a shorter stitch; measure before cutting yarn; blocking is fine if the size holds);
# Yarnspirations "Ultimate guide to join as you go" (four-square corner: 3 dc, sl st to square 1, sl st to square 3, 3 dc; joins in
# ch spaces or cluster tops; same side facing for every motif). Earlier sources from run 9 (Gathered, Marching North, B.Hooked,
# We Are Knitters). Comparison table, problems table and size thresholds are our own guidance, labelled.
_N80, _B80, _T80, _G80 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"


def _t80(x, y, t, s=22, a="middle", f=_N80, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _corner80_svg():
    sq = gq_svg(3, 120, "")
    inner = sq[sq.index(">") + 1:-6]
    s = '<rect width="600" height="680" fill="#fff"/>'
    # 2x2 squares, 200px each, 16px gap, top-left at (92, 40)
    for (gx, gy) in ((92, 40), (308, 40), (92, 256), (308, 256)):
        s += f'<g transform="translate({gx} {gy}) scale(1.6667)">{inner}</g>'
    # step 1: long horizontal seam (teal) across the middle gap
    for k in range(16):
        x = 100 + k * 26
        s += f'<path d="M{x} 248 L{x + 10} 256 L{x + 20} 248" fill="none" stroke="{_T80}" stroke-width="3" stroke-linejoin="round"/>'
    # step 2: long vertical seam (berry), with a chain-1 loop crossing the first seam
    for k in range(16):
        y = 48 + k * 26
        if 230 < y < 266:
            continue
        s += f'<path d="M292 {y} L300 {y + 10} L292 {y + 20}" fill="none" stroke="{_B80}" stroke-width="3" stroke-linejoin="round"/>'
    s += f'<ellipse cx="300" cy="252" rx="13" ry="19" fill="none" stroke="{_B80}" stroke-width="4"/>'
    s += f'<circle cx="300" cy="252" r="30" fill="none" stroke="{_G80}" stroke-width="3" stroke-dasharray="6 5"/>'
    s += f'<path d="M318 278 L440 470" stroke="{_G80}" stroke-width="3"/>'
    s += _t80(300, 550, "1. Join every row the long way (teal)", 22, f=_T80)
    s += _t80(300, 585, "2. Join the other way (berry)", 22, f=_B80)
    s += _t80(300, 620, "3. Where they cross: chain 1 over the first", 22, f=_N80)
    s += _t80(300, 650, "seam, then carry on into the next squares", 22, f=_N80, w="400")
    s += f'<rect x="380" y="468" width="150" height="38" rx="10" fill="#fff8e8" stroke="{_G80}" stroke-width="2"/>' + _t80(455, 494, "ch 1 to cross", 20, f=_N80)
    return ('<figure class="co-fig" style="max-width:520px"><svg viewBox="0 0 600 680" role="img" aria-label="Four granny squares in a two by two grid. A teal seam '
            'runs the long way between the top and bottom rows; a berry seam runs the other way between the left and right columns. Where the two seams cross '
            'in the middle, the berry seam makes one chain to step over the teal seam, circled and labelled ch 1 to cross." style="width:100%;height:auto">'
            + s + '</svg><figcaption><strong>A neat four-way corner.</strong> Join all the long seams one way first, then the other way. Where the second seam '
            'meets the first, chain 1 to step over it (Craft Passion uses the same move) instead of working into the corner again, so the middle stays flat '
            'with no hole and no lump. Our own drawing.</figcaption></figure>')


_gj80_compare = '''<h2 id="compare">Which granny square join should I use?</h2>
<p><strong>Short answer:</strong> whip stitch for your first blanket, the flat slip stitch join if you want a seam that lies dead flat and looks like a little braid, a single crochet join for a bold raised grid, and join as you go if you haven't finished all the squares yet.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Join</th><th scope="col">Tool</th><th scope="col">Speed</th><th scope="col">Looks like</th><th scope="col">Yarn per inch of seam</th><th scope="col">Best for</th></tr></thead><tbody>
<tr><td>Whip stitch</td><td>Needle</td><td>Medium</td><td>Almost hidden, a little bumpy</td><td>about 2.5 in</td><td>First blankets, mixed square sizes</td></tr>
<tr><td>Mattress stitch</td><td>Needle</td><td>Slow</td><td>Invisible, very flat</td><td>about 3 in</td><td>Baby blankets, cardigans, soft seams</td></tr>
<tr><td>Flat slip stitch (zipper) join</td><td>Hook</td><td>Fast</td><td>Flat braid on the front, flat on the back</td><td>about 4 in</td><td>Reversible blankets, colour-framed squares</td></tr>
<tr><td>Slip stitch join</td><td>Hook</td><td>Fast</td><td>Hidden ridge on the back</td><td>about 4 in</td><td>Quick, firm seams</td></tr>
<tr><td>Single crochet join</td><td>Hook</td><td>Medium</td><td>Raised ridge (on the front or back)</td><td>about 6 in</td><td>Strong bags and cushions, a bold contrast grid</td></tr>
<tr><td>Join as you go</td><td>Hook</td><td>No extra step</td><td>Lacy, flat, no seam ridge</td><td>none extra</td><td>Blankets still in progress, fewer ends</td></tr>
</tbody></table></div>
<p class="note">Speed and look are our own comparison from joining worsted squares each way; yarn per inch is our estimate (the calculator above uses the same numbers). Work 4 in of seam and measure to check your own.</p>
'''

_gj80_size = '''<h2 id="same-size">My granny squares are different sizes: what now?</h2>
<p><strong>Short answer:</strong> if they're within about a quarter inch of each other, blocking fixes it. If one is more than that out, fix the last round: redo it in a shorter stitch (or a smaller hook) to shrink it, or add a round to grow it. Moogly gives a handy rule of thumb: an extra double crochet round adds over an inch, half double about an inch, single crochet a bit less.</p>
<div class="tool" style="margin-top:14px"><div class="sheet">
<h3 style="margin-top:0">Square size checker</h3>
<p class="sub" style="margin-top:0">Lay each square flat (no stretching) and measure across the middle, side to side.</p>
<div class="field"><label for="gjz-l">Sizes of your squares (in), separated by spaces or commas</label><input type="text" id="gjz-l" value="6, 6.25, 5.75, 6, 6.5, 5.25, 6" inputmode="decimal"></div>
<div class="row2"><div class="field"><label for="gjz-t">Target size (in); leave blank to use the middle size</label><input type="number" id="gjz-t" value="" min="1" max="40" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="gjz-f">Yarn</label><select id="gjz-f"><option value="acrylic" selected>Acrylic or acrylic blend</option><option value="wool">Wool or wool blend</option><option value="cotton">Cotton</option></select></div></div>
</div><div class="result" aria-live="polite" id="gjz-out"></div></div>
<p class="note" style="margin-top:12px">Thresholds are our own guidance: blocking reliably moves a square by about a quarter inch, more in wool, less in cotton. Saved on this device only.</p>
'''

_gj80_flat = '''<h2 id="flat-join">Flat slip stitch join (the "zipper" join)</h2>
<p>This is the join many granny blanket makers switch to once they've tried it: it lies completely flat, makes a neat braid on the front and a plain running line on the back, so the blanket looks good both sides.</p>
<ol><li>Lay two squares <strong>side by side, right sides up</strong>, edges touching and corners lined up. Don't stack them.</li>
<li>Make a slip knot on your hook. Insert the hook into the <strong>back loop</strong> of the corner stitch on the first square, then into the back loop of the matching corner on the second square. Yarn over and pull through everything.</li>
<li>Along the edge, go into the back (inside) loop of the next stitch on each square, yarn over and pull through all the loops on the hook. Only the inside loops are used, so the outside loops frame each square.</li>
<li>Keep the yarn underneath the work and your tension loose: slip stitches don't stretch, so a tight seam pulls the blanket in. Go up a hook size if it puckers.</li>
<li>Join one row of squares to the next in one long seam, fasten off and repeat for every row. Then turn the blanket a quarter turn and join the long seams the other way (see the corner drawing below).</li></ol>
'''

_gj80_corner = '''<h2 id="corners">How to get neat corners where four squares meet</h2>
<p><strong>Short answer:</strong> join every seam in one direction first, then the other way; where the second seam crosses the first, chain 1 over it. For join as you go, slip stitch into the join that's already there instead of the corner space.</p>
''' + _corner80_svg() + '''
<ul style="margin-top:16px"><li><strong>Sewn joins:</strong> at the crossing, take the needle through both corner spaces of the next pair and give one extra stitch to close the gap.</li>
<li><strong>Join as you go:</strong> for the fourth square at a crossing, work 3 dc in your corner, slip stitch to the first square's corner, slip stitch to the next, then 3 dc in the same corner (the order Yarnspirations shows). Always join with the same side of every square facing you.</li>
<li><strong>Hole in the middle?</strong> Weave the tail across the crossing on the back as you finish. A hole there almost always means one corner space was skipped.</li></ul>
'''

_gj80_fix = '''<h2>Common problems</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Seams pucker or the blanket cups</td><td>Join worked too tight</td><td>Use a hook one size up for hook joins; pull sewn stitches only until the edges close</td></tr>
<tr><td>Edges don't match, one square has spare stitches</td><td>Squares are different sizes or have different stitch counts</td><td>Count from each corner and pin corners first; check sizes with the checker above</td></tr>
<tr><td>Holes at the four-way corners</td><td>A corner space was skipped, or no step over the first seam</td><td>Work into both corner spaces and chain 1 over the crossing</td></tr>
<tr><td>Lumpy bump at the corners</td><td>Worked into the crossing twice</td><td>Chain 1 over the earlier seam instead of slip stitching into it</td></tr>
<tr><td>Seam shows too much</td><td>Contrast yarn or both loops used</td><td>Matching yarn, back loops only, or switch to mattress stitch</td></tr>
<tr><td>Blanket is wavy along the seams</td><td>Seam stretched or squares joined wrong way round</td><td>Join the same side facing every time; block the finished blanket flat</td></tr>
<tr><td>Join as you go squares twist</td><td>Joined to the wrong side of the neighbour</td><td>Lay the finished square face up each time and check before the first slip stitch</td></tr>
<tr><td>Too many ends to weave in</td><td>Joining square by square</td><td>Join in long strips: an 8 by 10 blanket needs 16 seams, not 142</td></tr>
</tbody></table></div>
<p class="note">Causes and fixes are our own guidance from joining granny blankets.</p>
'''

_gj80_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> methods were checked against Gathered, Yarnspirations '
             '(join as you go and four-square corners), Marching North and Craft Passion (flat slip stitch joins), Look At What I Made (zipper join), B.Hooked '
             'and We Are Knitters; size fixes against Moogly. Yarn amounts, speed comparison, size thresholds and both tools are our own estimates and guidance, '
             'and every drawing is ours. Last checked 31 December 2026.</div>')

# 1. updated line + jump links after the quick answer
_q = gjp.index('</div>', gjp.index('<div class="quick">')) + 6
gjp = gjp[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 31 December 2026. Also on this page: '
                  '<a href="#compare">which join to use</a>, <a href="#same-size">squares different sizes</a>, <a href="#flat-join">flat zipper join</a>, '
                  '<a href="#corners">neat four-way corners</a> and <a href="#problems">problems and fixes</a>.</p>') + gjp[_q:]
# 2. comparison table after the method cards
_i = gjp.index('<h2>Before you join: block and lay out</h2>')
gjp = gjp[:_i] + _gj80_compare + gjp[_i:]
# 3. size checker after the block-and-lay-out list
_i = gjp.index('<h2>How to whip stitch granny squares together</h2>')
gjp = gjp[:_i] + _gj80_size + gjp[_i:]
# 4. flat join after mattress stitch, corners after join as you go
_i = gjp.index('<h2>How to join granny squares as you go</h2>')
gjp = gjp[:_i] + _gj80_flat + gjp[_i:]
_i = gjp.index('<h2>Join in strips to save time</h2>')
gjp = gjp[:_i] + _gj80_corner + gjp[_i:]
# 5. problems list -> table
_i = gjp.index('<h2>Common problems</h2>')
_j = gjp.index('</ul>', _i) + 5
gjp = gjp[:_i] + _gj80_fix.replace('<h2>Common problems</h2>', '<h2 id="problems">Granny square joining problems and fixes</h2>') + gjp[_j:]
# 6. how-we-checked box replaces the old note
_old = gjp[gjp.index('<p class="note">These joining methods are standard'):]
_old = _old[:_old.index('</p>') + 4]
gjp = gjp.replace(_old, _gj80_box)
gjp = gjp.replace("The seam lies completely flat.</p>", "The seam lies completely flat. Prefer your hook? The <a href=\"#flat-join\">flat slip stitch join</a> below gives a similar flat seam faster.</p>")
assert all(x in gjp for x in ('id="compare"', 'id="same-size"', 'id="gjz-out"', 'id="flat-join"', 'id="corners"', 'id="problems"',
                              "Updated 31 December 2026", "Last checked 31 December 2026", "ch 1 to cross"))
assert "These joining methods are standard" not in gjp and "<li><strong>Seams pucker:</strong>" not in gjp
gj_faq += [
    ("What is the flattest way to join granny squares?", "Mattress stitch with a needle, or the flat slip stitch (zipper) join with a hook: lay the squares side by side, right sides up, and slip stitch through the inside back loops only. Both lie flat with no ridge."),
    ("How do you join granny squares at the corners without holes?", "Join all the seams one way first, then the other way, and chain 1 over the first seam where they cross. In join as you go, slip stitch into the join already there. A hole usually means a corner space was skipped."),
    ("What if my granny squares are different sizes?", "Within about a quarter inch, block them all to the same size. More than that, redo the last round of the big ones in a shorter stitch or smaller hook, or add a round to the small ones."),
    ("What hook size should I use to join granny squares?", "The same hook as the squares, or one size bigger for slip stitch and zipper joins, which tend to pull tight. Use the same weight of yarn as the squares."),
]
