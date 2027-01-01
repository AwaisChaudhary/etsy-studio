# 1 Jan 2027 RECOVERY run 88: improve /foundation-chain-calculator (exec'd from build.py just before the foundation chain page() call).
# Patches fc (page body) and fc_faq in place. Drawing, table and wording are ours.
# Sources (read 1 Jan 2027): Treasurie "Chain stitch crochet" (16 Dec 2026: slip knot near the hook; yarn over back to front; pull through;
# hold the knot between thumb and finger and move them up every few chains; loop on hook and slip knot not counted; too tight -> relax or
# one hook size up; too loose -> smaller hook or wrap yarn round little finger; keep Vs facing you so it doesn't twist; marker every 10-20);
# Handy Little Me "How to start a crochet chain" (24 Jun 2025: pinch just below the knot, yarn over index finger for tension; hook should
# slide easily, looser chains are easier to work into; curling start usually uneven tension; practise with a bigger hook and thicker yarn);
# Dummies "How to crochet the chain stitch" (upd. 27 Mar 2016: yarn over back to front; every chain the same size; to loosen, bring the
# hands closer and lift the forefinger); Harrisville Designs "How to crochet the chain stitch" (yarn over the top of the hook, angle the
# hook down to scoop the yarn through; H/5 mm practice hook). "Chain check" table is our guidance, labelled.
_N88, _B88, _T88, _G88 = "#1f2a44", "#b8326a", "#2f8f8a", "#f4a823"


def _tx88(x, y, t, s=15, a="middle", f=_N88, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _hook88(x, y):
    """A crochet hook lying diagonally, head at (x, y)."""
    return (f'<line x1="{x}" y1="{y}" x2="{x + 120}" y2="{y + 110}" stroke="#8a7a5c" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M{x - 4} {y + 6} q-8 -14 6 -16" fill="none" stroke="#8a7a5c" stroke-width="7" stroke-linecap="round"/>')


def _chain88_svg():
    s = '<rect width="660" height="250" fill="#fff"/>'
    # Panel 1: slip knot on the hook
    s += _hook88(95, 70)
    s += f'<ellipse cx="112" cy="90" rx="22" ry="12" fill="none" stroke="{_B88}" stroke-width="5" transform="rotate(42 112 90)"/>'
    s += f'<path d="M100 104 q-20 30 -40 50" fill="none" stroke="{_B88}" stroke-width="5" stroke-linecap="round"/>'
    s += f'<path d="M124 104 q10 35 -5 60" fill="none" stroke="{_B88}" stroke-width="5" stroke-linecap="round"/>'
    s += _tx88(60, 168, "tail", 13, "middle", _N88, "500") + _tx88(150, 178, "working yarn", 13, "middle", _N88, "500")
    s += _tx88(110, 222, "1. Slip knot on the hook", 16)
    # Panel 2: yarn over, back to front
    s += _hook88(305, 70)
    s += f'<ellipse cx="330" cy="96" rx="20" ry="11" fill="none" stroke="{_B88}" stroke-width="5" transform="rotate(42 330 96)"/>'
    s += f'<path d="M282 58 q16 -22 30 2 q6 18 22 40" fill="none" stroke="{_B88}" stroke-width="5" stroke-linecap="round"/>'
    s += f'<path d="M272 40 a28 28 0 0 1 48 -4" fill="none" stroke="{_T88}" stroke-width="3" stroke-dasharray="5 4"/>'
    s += f'<path d="M320 36 l-4 -10 l-6 9 z" fill="{_T88}"/>'
    s += _tx88(266, 50, "back to front", 13, "end", _T88, "700")
    s += _tx88(330, 222, "2. Yarn over the hook", 16)
    # Panel 3: pulled through, one chain made
    s += _hook88(515, 60)
    s += f'<ellipse cx="532" cy="80" rx="20" ry="11" fill="none" stroke="{_B88}" stroke-width="5" transform="rotate(42 532 80)"/>'
    for i, yy in enumerate((108, 136)):
        s += f'<path d="M532 {yy - 14} l-12 14 l12 14 l12 -14 z" fill="none" stroke="{_B88}" stroke-width="5" stroke-linejoin="round"/>'
    s += f'<path d="M516 108 l-20 0" stroke="{_G88}" stroke-width="3"/>' + _tx88(490, 112, "1 chain", 13, "end", _N88, "700")
    s += f'<path d="M516 136 l-20 0" stroke="{_G88}" stroke-width="3"/>' + _tx88(490, 140, "slip knot", 13, "end", _N88, "500")
    s += _tx88(540, 222, "3. Pull through the loop", 16)
    return (f'<figure class="ts-fig" style="margin:16px 0"><svg viewBox="0 0 660 250" width="660" height="250" role="img" '
            f'aria-label="Three steps of a crochet chain: a slip knot on the hook, the yarn wrapped over the hook from back to front, and the yarn pulled '
            f'through the loop to make one chain above the slip knot." style="width:100%;height:auto;max-width:660px">{s}</svg>'
            f'<figcaption>Our drawing: one chain is one yarn over pulled through the loop on the hook. Repeat steps 2 and 3.</figcaption></figure>')


_fc88_make = f'''<h2 id="make">How do I crochet a foundation chain?</h2>
<p><strong>Short answer:</strong> put a slip knot on the hook, wrap the yarn over the hook from back to front, and pull it through the loop on the hook. That is one chain. Repeat until you have the number the calculator gives you, keeping every chain the same size.</p>
{_chain88_svg()}
<ol>
<li><strong>Make a slip knot</strong> about 6 in (15 cm) from the end of the yarn, put it on the hook and snug it up. It should slide, not grip.</li>
<li><strong>Hold the knot</strong> between the thumb and middle finger of your other hand, with the working yarn running over your index finger. That finger controls the tension.</li>
<li><strong>Yarn over</strong> from back to front, so the yarn sits over the top of the hook and in its throat.</li>
<li><strong>Pull through</strong> the loop on the hook, tipping the hook down slightly so it doesn't catch. You now have one chain and one loop on the hook.</li>
<li><strong>Move your fingers up</strong> every two or three chains, pinching just below the hook. Holding far down the chain is the main reason chains come out uneven.</li>
</ol>
<div class="tbl-wrap"><table>
<thead><tr><th>What you see</th><th>What it means</th><th>What to change</th></tr></thead>
<tbody>
<tr><td>The hook won't slide back into a chain</td><td>Too tight</td><td>Relax your index finger or bring your hands closer together; or chain with a hook one size up</td></tr>
<tr><td>Big, floppy loops with gaps</td><td>Too loose</td><td>Wrap the yarn once round your little finger, or chain with a hook one size down</td></tr>
<tr><td>Chains of different sizes</td><td>Fingers too far from the hook</td><td>Pinch just below the hook and move up every few chains</td></tr>
<tr><td>The chain curls or twists</td><td>Uneven tension, or the Vs have turned</td><td>Lay it flat with the Vs facing you before row 1; it settles once row 1 is on</td></tr>
</tbody></table></div>
<p class="muted">Table: our guidance, based on the beginner tutorials listed in the "how we checked" box below. Learning? Practise on a 5 or 6 mm hook with smooth, light-coloured worsted or chunky yarn: the Vs are easier to see and count. Next step: the stitches for row 1 are on our <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a> page.</p>
'''

_fc88_box = ('<section style="padding-top:0"><div class="narrow prose"><div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> '
             'gauges are the middle of each Craft Yarn Council crochet range for the yarn weight. The turning-chain rule and chain technique were checked against '
             'several established beginner tutorials (Treasurie, Handy Little Me, Dummies and Harrisville Designs, read 1 January 2027), and the calculator '
             'maths against worked examples in the tables above. Chain counts are estimates: your own swatch always wins. '
             'The calculator, drawings and tables are ours. Last checked 1 January 2027.</div></div></section>\n')

fc = fc.replace('Updated 23 December 2026. Also on this page: <a href="#count">counting a chain</a>',
                'Updated 1 January 2027. Also on this page: <a href="#make">making a chain</a>, <a href="#count">counting a chain</a>')
fc = fc.replace('<h2 id="count">', _fc88_make + '<h2 id="count">', 1)
fc = fc + _fc88_box
assert fc.count('id="make"') == 1 and "Updated 1 January 2027" in fc and "Last checked 1 January 2027" in fc

fc_faq += [
    ("How do you crochet a chain for beginners?", "Make a slip knot on the hook, yarn over from back to front, and pull the yarn through the loop on the hook. Repeat. Keep your thumb and finger pinching just below the hook and move them up every few chains so each chain is the same size."),
    ("Which way do you yarn over in crochet?", "From back to front: the yarn goes behind the hook, over the top and into the hook's throat. Wrapping the other way twists the stitches and makes them harder to work into."),
    ("What hook is best for practising a foundation chain?", "A 5 or 6 mm hook with smooth, light-coloured worsted or chunky yarn. The chains are big enough to see and count, and it is easy to spot a tight one. Switch to your pattern's hook once your chains come out even."),
]
