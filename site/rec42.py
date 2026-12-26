# 26 Dec 2026 RECOVERY run 42: improve /how-to-crochet-decrease (exec'd from build.py just before its page() call).
# Patches dcp (page body) and dc_faq in place. Drawings and tables are ours.
# Sources (read 26 Dec 2026): Yarnspirations "How to crochet a double crochet decrease (dc2tog)" (each stitch worked to its
# last step, then yarn over through all loops; same idea for any stitch); The Nicole Chase "Double crochet increase and
# decrease" (loop counts 3, 2, 4, 3, then through all; decreases at both row ends; tighten the final pull-through if holes);
# Crochet Spot "Chainless initial double crochet decrease" (start a row with a decrease without a turning chain; not a beginner
# technique); PlanetJune "How to crochet an invisible decrease" (working loop loosens as the hook swings to the front loops:
# tug it snug before each yarn over; keep normal tension; best where only one side shows); PlanetJune "Amigurumi troubleshooter"
# (invdec showing two horizontal bars = work is inside out; count the Vs, not the working loop; spiral bias is normal, losing more
# than one stitch per decrease is a mistake); Hooked by Kati "Basic amigurumi shapes" (stitches added per round set the shape:
# 6 round, fewer pointy, more flat) - we apply the same rule to decreases, which we say on the page.
_N2, _B2, _T2, _G2, _Y42 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b7a99"
def _t2(x, y, t, s=12, a="middle", f=_N2, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

def _dc2_svg():
    s = '<rect width="600" height="250" fill="#fff"/>'
    s += _t2(300, 22, "Double crochet 2 together (dc2tog): loops on the hook", 13, w="700")
    heads = [("1. First stitch, half done", "2 loops left"), ("2. Second stitch, half done", "3 loops left"), ("3. Yarn over, through all 3", "1 stitch on top of 2")]
    for p in range(3):
        ox = 8 + p * 196
        s += f'<rect x="{ox}" y="34" width="188" height="208" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t2(ox + 94, 56, heads[p][0], 12, w="700") + _t2(ox + 94, 72, heads[p][1], 11, f=_B2 if p < 2 else _T2, w="600")
        # row of stitch tops below
        for c in range(5):
            s += f'<ellipse cx="{ox + 30 + c * 32}" cy="214" rx="13" ry="6" fill="none" stroke="{_Y42}" stroke-width="2.4"/>'
        a, b = ox + 62, ox + 94  # the two stitches being worked
        if p < 2:
            # half-made posts
            posts = [a] if p == 0 else [a, b]
            for x in posts:
                s += f'<path d="M{x} 208 L{x} 131" stroke="{_B2}" stroke-width="5" stroke-linecap="round"/>'
                s += f'<path d="M{x - 6} 176 L{x + 6} 168" stroke="#fff" stroke-width="2"/>'
            # hook across the top
            hx = ox + 150
            s += f'<path d="M{ox + 22} 120 L{hx} 120" stroke="{_N2}" stroke-width="5" stroke-linecap="round"/>'
            s += f'<path d="M{hx} 120 q10 0 10 -9 q0 -5 -6 -5" fill="none" stroke="{_N2}" stroke-width="4" stroke-linecap="round"/>'
            n = 2 if p == 0 else 3
            for k in range(n):
                cx = ox + 60 + k * 26
                s += f'<ellipse cx="{cx}" cy="120" rx="8" ry="13" fill="none" stroke="{_G2}" stroke-width="3"/>'
            s += _t2(ox + 94, 100, f"{n} loops", 12, f=_G2, w="700")
        else:
            s += f'<path d="M{a} 208 L{(a + b) / 2} 132 L{b} 208" fill="none" stroke="{_T2}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
            s += f'<ellipse cx="{(a + b) / 2}" cy="126" rx="15" ry="6" fill="#fff" stroke="{_T2}" stroke-width="3.2"/>'
            s += _t2(ox + 94, 104, "one top = 1 stitch", 11, f=_T2, w="600")
    return f'<svg viewBox="0 0 600 250" role="img" aria-label="Double crochet 2 together in three steps: 2 loops on the hook, then 3 loops, then one stitch sitting on two">{s}</svg>'

DC42_PROBS = [
    ("Stitch count one short after a round", "A decrease was worked over 3 stitches, or a stitch was skipped next to it", "Count the Vs on the top edge (not the loop on the hook). Each decrease should sit on exactly 2 stitches. Losing more than one stitch per decrease means a mistake, so frog back to it."),
    ("Stitch count too high", "A decrease was missed, or a stitch was worked into the top of the decrease twice", "The top of a decrease is one stitch: work only one stitch into it on the next round."),
    ("Bump where the decrease is", "Standard sc2tog through both loops in tight work", "Switch to the invisible decrease for anything worked in the round with one side showing."),
    ("Gap or hole beside the decrease", "The working loop grew while the hook moved to the next stitch", "Tug the loop on the hook snug before each yarn over (PlanetJune). Keep normal tension otherwise; pulling extra hard makes the next stitch hard to work."),
    ("Two horizontal bars at each invisible decrease", "The piece is inside out", "Turn it so the Vs face out and the yarn tail sits inside."),
    ("Toy closes into a cone or point", "Too few stitches taken away per round, or too many rounds", "Take away the same number per round you added (usually 6). See the shape table below."),
    ("Flat, puckered or squashed top", "Too many stitches taken away per round", "Spread the decreases over more rounds, for example 6 per round instead of 12."),
    ("Hexagon corners or a line of decreases", "Decreases stacked in the same place every round", "Stagger them: start alternate rounds halfway into the repeat. The writer above does this."),
    ("dc2tog leaves a hole", "Last pull-through is loose, or the turning chain counted wrongly", "Tighten the final yarn-over pull-through (The Nicole Chase), and check whether your pattern's turning chain counts as a stitch."),
]
DC42_P = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in DC42_PROBS)

DC42_SHAPE = [
    ("3", "A long, sharp point", "horns, claws, spikes"),
    ("4", "A pointy taper", "carrot tips, beaks, snowman noses"),
    ("6", "A smooth round end", "heads, balls, bodies (the usual)"),
    ("8", "A flatter, wider end", "flat bottoms, feet"),
]
DC42_S = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in DC42_SHAPE)

_dc42 = f'''<h2 id="dc2tog">How do you decrease in double crochet (dc2tog)?</h2>
<p>Work two double crochets but stop each one before its last step, then join them with one final yarn over. Count the loops as you go:</p>
<figure class="co-fig">{_dc2_svg()}<figcaption class="note">Our drawing, US terms (UK: tr2tog).</figcaption></figure>
<ol><li>Yarn over, insert the hook in the next stitch, yarn over and pull up a loop (<strong>3 loops</strong>).</li>
<li>Yarn over, pull through 2 loops (<strong>2 loops</strong> left). Stop here.</li>
<li>Yarn over, insert the hook in the stitch after, yarn over and pull up a loop (<strong>4 loops</strong>).</li>
<li>Yarn over, pull through 2 (<strong>3 loops</strong> left).</li>
<li>Yarn over and pull through all 3. Two stitches are now one.</li></ol>
<p><strong>Half double (hdc2tog):</strong> yarn over and pull up a loop in each of the next 2 stitches (5 loops), then yarn over and pull through all 5. <strong>Treble (tr2tog, UK dtr2tog):</strong> work each treble until 2 loops are left, then pull through all 3. The rule is the same for any stitch (Yarnspirations).</p>
<h2 id="problems">Decrease gone wrong? What you see and how to fix it</h2></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>{DC42_P}</tbody></table></div></div>
<div class="narrow prose">
<h2 id="shape">How many stitches should I decrease per round?</h2>
<p>For a round shape, take away the same number each round that you added when you started: 6 if you began with 6 in a magic ring. Taking away fewer per round makes a longer, pointier end; taking away more makes it flatter. This is the same rule designers use for increases (Hooked by Kati shows it for increases; the decrease side is our own working).</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Stitches taken away each round</th><th scope="col">Shape you get</th><th scope="col">Good for</th></tr></thead><tbody>{DC42_S}</tbody></table></div>
<p class="note" style="margin-top:12px">Our own guide. The writer above handles 6, 8, 10 or 12 per round.</p></div>
<div class="narrow prose">
'''

_rows_old_start = dcp.index('<h2>How do I decrease at the end of a row?</h2>')
_rows_old_end = dcp.index('</p>', _rows_old_start) + 4
_rows_new = '''<h2 id="rows">How do I decrease at the start and end of a row?</h2>
<p>To shape a triangle, a sleeve or a neckline, decrease at the edges instead of across the row. Each edge decrease takes away 1 stitch, so one at each end takes away 2 per row and keeps the edges smooth.</p>
<ul><li><strong>Single crochet rows:</strong> chain 1 and turn (it doesn't count as a stitch), sc2tog over the first 2 stitches, work across, sc2tog over the last 2.</li>
<li><strong>Double crochet rows, turning chain doesn't count:</strong> chain 2, dc2tog over the first 2 stitches, work across, dc2tog over the last 2.</li>
<li><strong>Double crochet rows, turning chain counts as a dc:</strong> many patterns start with "ch 2, dc in next st", which counts as the first dc2tog. Follow your pattern's note on whether the chain counts, then check your stitch count.</li>
<li><strong>No turning chain at all:</strong> the chainless starting dc decrease (Crochet Spot) gives a neater edge, but it's not a beginner technique.</li></ul>
<p>Skipping a stitch instead also takes one away, but leaves a small hole.</p>'''
dcp = dcp[:_rows_old_start] + _rows_new + dcp[_rows_old_end:]

_anchor42 = '<h2>What does "dec" mean in a crochet pattern?</h2>'
assert _anchor42 in dcp
dcp = dcp.replace(_anchor42, _dc42 + _anchor42, 1)

_src42 = ('<p class="note">How we checked this page: sc2tog against Handy Little Me and One Little Project; the invisible decrease '
          'against PlanetJune, Moogly and Desert Blossom Crafts; dc2tog against Yarnspirations and The Nicole Chase; row-edge '
          'decreases against The Nicole Chase and Crochet Spot; problems against the PlanetJune invisible decrease tips and amigurumi '
          'troubleshooter. The problem and shape tables, the writer and the drawings are ours. Last checked 26 December 2026.</p>\n')
_anchor42b = '<p>Need to add stitches instead?'
assert _anchor42b in dcp
dcp = dcp.replace(_anchor42b, _src42 + _anchor42b, 1)

_q_old = dcp[dcp.index('<div class="quick">'):dcp.index('</div>', dcp.index('<div class="quick">')) + 6]
_q_new = ('<div class="quick"><strong>Quick answer:</strong> for a <strong>single crochet decrease (sc2tog)</strong>, pull up a loop in each of '
          'the next 2 stitches (<strong>3 loops</strong> on the hook), then yarn over and pull through all 3, so two stitches become one. '
          'For amigurumi, use the <strong>invisible decrease</strong> through the front loops only, and take away 6 stitches a round '
          '(36, 30, 24, 18, 12, 6) to close a ball.</div>'
          '\n<p class="sub" style="margin-top:10px">Updated 26 December 2026. Also on this page: <a href="#dc2tog">double crochet decrease</a>, '
          '<a href="#problems">when decreases look wrong</a>, <a href="#shape">how many to decrease per round</a> and '
          '<a href="#rows">decreasing at the start and end of a row</a>.</p>')
dcp = dcp.replace(_q_old, _q_new, 1)

dc_faq += [
    ("How do you do a double crochet decrease (dc2tog)?", "Yarn over, pull up a loop in the next stitch, yarn over and pull through 2. Do the same in the stitch after, leaving 3 loops on the hook, then yarn over and pull through all 3."),
    ("Why is my amigurumi pointy when I decrease?", "You are taking away too few stitches per round. For a round end, decrease 6 stitches every round if you started with 6, and stagger the decreases so they don't stack."),
    ("How do you decrease at the beginning of a row in crochet?", "Chain to turn as usual, then work 2 stitches together over the first 2 stitches, for example sc2tog or dc2tog. Check whether your pattern counts the turning chain as a stitch."),
    ("Why does my invisible decrease show two lines?", "If each decrease shows two horizontal bars, your piece is inside out. Turn it so the Vs face out and the yarn tail is inside."),
]
