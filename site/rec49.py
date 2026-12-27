# 27 Dec 2026 RECOVERY run 49: improve /how-to-crochet-a-scarf (exec'd from plan14.py just before its SHOP_FOR/page() call).
# Patches csp (page body) and cs_faq in place. Drawing and table are ours, wording our own.
# Sources (read 27 Dec 2026): B.Hooked "Uneven crochet edges? Here's why and how to fix them" (updated 18 Jul 2024: one stitch
# added or missed per row from turning chain confusion; slant = every row, bump = one row; counted chain: first stitch in the
# next stitch, last stitch in the top of the turning chain; not counted: first stitch at the base of the chain, last stitch in the
# last real stitch; bumpy edge with right count = chain too tall, try one fewer); Heart Hook Home "How to keep straight edges in
# crochet" (modified 20 Aug 2025: never counts the turning chain; dc with ch 2 not counted for less holey edges; marker tips in
# comments); Dummies "Crochet troubleshooting: edges getting wider" and "foundation edge too tight" (16 Feb 2017: work into the
# turning chain at the row end; 2tog to lose an extra; loose chain or one hook size larger); Jo to the World "How to add crochet
# fringe or tassels" (modified 30 Apr 2026: fringe on the foundation and last rows, knots on the right side, strands by yarn
# weight, double the finished length plus 1 to 2 in, scarves 3 to 4 in).
_N9, _B9, _T9, _G9 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"
def _t9(x, y, t, s=12, a="middle", f=_N9, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _edge49_svg():
    s = '<rect width="560" height="290" fill="#fff"/>'
    s += _t9(280, 22, "Where the first and last stitches of a row go", 13, w="700")
    heads = [("Turning chain counts (dc, ch 3)", "skip the stitch under the chain"), ("Turning chain doesn't count (sc, ch 1)", "first stitch at the base of the chain")]
    for p in range(2):
        ox = 8 + p * 276
        s += f'<rect x="{ox}" y="34" width="268" height="248" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t9(ox + 134, 56, heads[p][0], 12, w="700") + _t9(ox + 134, 72, heads[p][1], 11)
        xs = [ox + 52 + i * 20 for i in range(9)]  # stitch posts of the row below
        base = 200
        s += f'<rect x="{ox + 30}" y="{base}" width="208" height="12" rx="3" fill="#f2e6cf"/>'
        for i, x in enumerate(xs):
            if p == 0 and i == 0:
                for k in range(3):  # last row's ch 3 standing as the left-hand stitch
                    s += f'<ellipse cx="{x}" cy="{base - 9 - k * 14}" rx="5" ry="7" fill="none" stroke="{_B9}" stroke-width="2.6"/>'
            else:
                s += f'<path d="M{x} {base} V{base - 40} M{x - 7} {base - 40} h14" stroke="{_T9}" stroke-width="3"/>'
        if p == 1:
            s += f'<ellipse cx="{ox + 38}" cy="{base - 9}" rx="5" ry="7" fill="none" stroke="#b9b2a4" stroke-width="2.2"/>'
            s += _t9(ox + 38, base + 30, "old ch 1:", 10, f="#6b6458") + _t9(ox + 38, base + 43, "skip it", 10, f="#6b6458")
        # new turning chain at the right end
        rx = xs[-1] + 22 if p == 0 else xs[-1] + 22
        n = 3 if p == 0 else 1
        for k in range(n):
            s += f'<ellipse cx="{rx}" cy="{base - 52 - k * 14}" rx="5" ry="7" fill="none" stroke="{_B9}" stroke-width="2.6"/>'
        s += _t9(rx, base - 60 - n * 14, "new ch", 10, f=_B9, w="700") if p == 0 else _t9(rx - 8, 124, "new ch", 10, a="start", f=_B9, w="700")
        first = xs[-2] if p == 0 else xs[-1]
        last = xs[0]
        s += f'<path d="M{first} 104 V{base - 46}" stroke="{_G9}" stroke-width="3"/><path d="M{first - 5} {base - 52} l5 7 l5 -7" fill="none" stroke="{_G9}" stroke-width="3"/>'
        s += _t9(first - 4, 98, "first stitch", 11, a="end", f=_N9, w="700")
        lx = last
        s += f'<path d="M{lx} 120 V{base - (52 if p == 0 else 46)}" stroke="{_G9}" stroke-width="3"/><path d="M{lx - 5} {base - (58 if p == 0 else 52)} l5 7 l5 -7" fill="none" stroke="{_G9}" stroke-width="3"/>'
        s += _t9(lx + 6, 116, "last stitch", 11, a="start", f=_N9, w="700")
        s += _t9(ox + 134, base + 30 if p == 0 else base + 62, "into the top of the old ch 3" if p == 0 else "into the last real stitch", 11, f=_N9)
        if p == 0:
            s += _t9(ox + 134, base + 46, "(it stands in for a stitch)", 10, f="#6b6458")
    return ('<figure class="co-fig"><svg viewBox="0 0 560 290" role="img" aria-label="Two rows drawn side by side. Left: when the chain 3 counts as a double crochet, '
            'the first stitch of the new row goes into the second stitch and the last stitch goes into the top of the old chain 3. '
            'Right: when the chain 1 does not count, the first stitch goes into the stitch at the base of the chain and the last stitch goes into the last real stitch, skipping the old chain.">'
            + s + '</svg><figcaption class="note">Our own drawing. Rows shown after turning.</figcaption></figure>')


CS49_PROBS = [
    ("Scarf keeps getting wider", "An extra stitch at an edge: one worked into a turning chain that doesn't count, or into the stitch under a chain that does", "Count every row for a while. One or two over: crochet 2 together at the edge. Many over: pull back to the last right row"),
    ("Scarf getting narrower", "The last stitch is missed, usually the top of a counted turning chain, which hides behind the row", "Put a stitch marker in the first stitch of every row; the last stitch of the next row goes into the marked stitch"),
    ("One edge slants, the other is straight", "The same mistake at the same end of every row", "Check that end only, using the drawing above"),
    ("Wider after a few inches, but the count is right", "The foundation chain is tighter than the rows", "Make the chain with a hook one size bigger, or chain more loosely, and start again"),
    ("Bumpy or loopy side edge, count is right", "The turning chain is too tall for your tension", "Try one fewer chain, for example ch 2 instead of ch 3 for double crochet"),
    ("Holes or gaps along double crochet edges", "A chain 3 is thinner than a real double crochet", "Chain 2, don't count it, and work the first dc into the first stitch"),
    ("Stiff, board-like fabric", "Hook too small for the yarn, or tight single crochet", "Go up one or two hook sizes; a scarf should bend and drape"),
    ("Long chain twisted (lengthwise scarf)", "The chain rolled before row 1", "Lay the chain flat with the Vs on top before every few stitches of row 1"),
]
CS49_P = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in CS49_PROBS)

_cs49 = f'''<h2 id="problems">Beginner crochet scarf problems: what you see and how to fix it</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>{CS49_P}</tbody></table></div>
<p>Almost every crooked scarf comes down to one stitch gained or lost at an edge. A slant means it happens on every row; a single bump or dip means one row.</p>
<h2 id="edges">How do you keep crochet scarf edges straight?</h2>
{_edge49_svg()}
<p>First check whether your pattern counts the turning chain as a stitch. Then the two ends of each row follow simple rules:</p>
<ul><li><strong>Chain counts</strong> (most double crochet patterns, ch 3): skip the stitch right under the chain, work the first stitch into the next one, and work the <strong>last stitch into the top of the old turning chain</strong>. That top is easy to miss.</li>
<li><strong>Chain doesn't count</strong> (single crochet with ch 1, and many modern half double patterns): work the first stitch into the stitch at the base of the chain, and the <strong>last stitch into the last real stitch</strong>. Never work into the old chain.</li>
<li><strong>Mark it:</strong> clip a stitch marker or a scrap of yarn into the first stitch of each row. On the way back, the last stitch goes into the marked one. Move the marker up as you go.</li>
<li><strong>Count</strong> at the end of each row for the first 10 rows. After that, every few rows is enough.</li></ul>
<p>If your double crochet edges look holey, try a chain 2 that doesn't count instead of a chain 3 that does. Many designers prefer it because the edge sits flatter.</p>
<h2 id="fringe">How to add fringe to a crochet scarf</h2>
<p>Crochet fringe is added the same way as on a knitted scarf: fold a few strands in half, pull the fold through a stitch with your hook, pull the ends through the loop and tighten. A few points that are different with crochet:</p>
<ul><li><strong>Where:</strong> along the foundation chain and the last row, in every stitch, every 2nd or every 3rd stitch. On a lengthwise scarf the short ends are row ends, so tie a bundle into every row (sc) or every other row.</li>
<li><strong>Which side:</strong> keep the knots on the side you want to show, and work both ends from the same side.</li>
<li><strong>How many strands:</strong> roughly 3 or more of light yarn, 2 or 3 of worsted, 1 or 2 of chunky per bundle.</li>
<li><strong>How long:</strong> cut each strand twice the finished length plus 1 to 2 in. Scarf fringe is usually 3 to 5 in long, so cut 8 to 12 in.</li>
<li><strong>Trim last</strong>, with the scarf flat and a ruler as a guide.</li></ul>
<p>The <a href="{href("how-to-knit-a-scarf.html")}#fringe">fringe calculator</a> works for crochet too: enter the stitches across your scarf end to get the strands to cut and the yarn to keep back. Hide the scarf's tails inside a fringe bundle instead of weaving them in.</p>
<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> crochet gauge by yarn weight from the Craft Yarn Council standards; turning chains and straight edges from B.Hooked, Heart Hook Home and Dummies; tight foundation chains from Dummies; fringe from Jo to the World, ChristaCo Design and Hooked by Robin. The problem table and drawing are ours. Last checked 27 December 2026.</div>
'''

_s0 = csp.index('<h2>Beginner crochet scarf mistakes and fixes</h2>')
_s1 = csp.index('<h2>How long does it take to crochet a scarf?</h2>')
csp = csp[:_s0] + _cs49 + '<h2 id="time">How long does it take to crochet a scarf?</h2>' + csp[_s1 + len('<h2>How long does it take to crochet a scarf?</h2>'):]
_q0 = csp.index('<div class="quick">')
_q1 = csp.index('</div>', _q0) + 6
_q_new = ('<div class="quick"><strong>Quick answer:</strong> with <strong>worsted yarn and a 6 mm (J-10) hook</strong>, <strong>chain about 22 to 25</strong> '
          '(7 to 8 in wide), work <strong>half double crochet</strong> into each chain, then <strong>turn, chain and work one stitch in every stitch</strong> '
          'until it\'s about <strong>60 to 70 in (150 to 180 cm)</strong> long. Fasten off and weave in the ends; an adult scarf takes about 300 to 450 yd of worsted '
          '(our estimate; the <a href="' + href("scarf-size-chart.html") + '">scarf size calculator</a> works it out for your yarn).</div>'
          '\n<p class="sub" style="margin-top:10px">Updated 27 December 2026. Also on this page: <a href="#problems">fixes for a scarf that grows, shrinks or slants</a>, '
          '<a href="#edges">straight edges and where the last stitch goes</a> and <a href="#fringe">how to add fringe</a>.</p>')
csp = csp[:_q0] + _q_new + csp[_q1:]
assert 'id="fringe"' in csp and "Updated 27 December 2026" in csp and 'mistakes and fixes' not in csp
cs_faq += [
    ("Why is my crochet scarf getting wider?", "You're adding a stitch at an edge, usually by working into a turning chain that doesn't count or into the stitch under one that does. Put a marker in the first stitch of each row and count after every row until the edges stay straight."),
    ("Does the turning chain count as a stitch in crochet?", "It depends on the pattern. A chain 1 for single crochet never counts. A chain 3 for double crochet usually does, so you work the last stitch into its top. Many modern half double patterns use a chain that doesn't count."),
    ("Why are there holes at the edges of my double crochet scarf?", "A chain 3 is thinner than a double crochet, so it leaves a gap. Try a chain 2 that doesn't count and work the first double crochet into the first stitch."),
    ("How do you add fringe to a crochet scarf?", "Cut strands twice the finished length plus 1 to 2 in, fold 2 or 3 together, pull the fold through a stitch on the end row with your hook, pull the ends through the loop and tighten. Space them evenly, then trim level."),
]
