# 26 Dec 2026 RECOVERY run 46: improve /how-to-change-colors-in-crochet (exec'd from build.py just before its page() call).
# Patches cc (page body) and cc_faq in place. Drawings and tables are ours.
# Sources (read 26 Dec 2026): Moogly "Standing single crochet" (14 May 2014: slip knot on hook, insert, pull up a loop,
# yarn over and through both; replaces sl st + ch 1 + sc); Crochet Spot "How to crochet standing single crochet" (2 Aug 2016);
# A Crocheted Simplicity "Standing single crochet: eliminate the gap" (updated 19 Aug 2026: no gap from sl st + ch 1, less bulk);
# PlanetJune "Ultimate stripes for amigurumi" (updated 17 Feb 2026: cut each round, ch 1 counts as the first sc so work one
# fewer, draw the cut end under both loops of the first sc then the back loop of the last stitch, lock the tail in the next round,
# move the start each round, no increase at the very start of a round) and "The cleanest stripes in amigurumi: a comparison"
# (2012: plain spiral leaves a jog, joined rounds leave a seam); Hooked by Kati "Super simple jogless color change" (2018: finish
# the last sc with the new colour, then make the first new-colour stitch a slip stitch; jog barely visible).
_N6, _B6, _T6, _G6 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"
def _t6(x, y, t, s=12, a="middle", f=_N6, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'
def _v6(x, y, c="#2f8f8a"):
    return f'<path d="M{x - 8} {y - 7} L{x} {y + 6} L{x + 8} {y - 7}" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
def _hook6(x, y):
    # hook shaft from (x,y) up-right, hooked tip at (x,y)
    return (f'<line x1="{x + 4}" y1="{y - 4}" x2="{x + 56}" y2="{y - 56}" stroke="#8a6a4a" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M{x + 4} {y - 4} q-8 4 -6 -6" fill="none" stroke="#8a6a4a" stroke-width="4" stroke-linecap="round"/>')

def _standing_svg():
    s = '<rect width="560" height="250" fill="#fff"/>'
    s += _t6(280, 22, "Standing single crochet: start a new colour with no slip stitch or chain", 13, w="700")
    heads = [("1. Slip knot on the hook", "new colour only"), ("2. Insert, pull up a loop", "2 loops on the hook"), ("3. Yarn over, pull through", "one finished sc")]
    for p in range(3):
        ox = 8 + p * 184
        s += f'<rect x="{ox}" y="34" width="176" height="208" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t6(ox + 88, 56, heads[p][0], 12, w="700") + _t6(ox + 88, 72, heads[p][1], 10)
        # last row in old colour (teal)
        for c in range(5):
            s += _v6(ox + 30 + c * 29, 214)
        hx, hy = ox + 70, 160
        if p == 0:
            s += _hook6(hx, hy - 20)
            s += f'<ellipse cx="{hx + 8}" cy="{hy - 26}" rx="9" ry="6" fill="none" stroke="{_B6}" stroke-width="3.4"/>'
            s += f'<path d="M{hx + 14} {hy - 22} q20 18 6 40" fill="none" stroke="{_B6}" stroke-width="3" stroke-linecap="round"/>'
            s += _t6(ox + 128, hy + 2, "tail", 11, f=_B6, w="700")
        elif p == 1:
            s += f'<path d="M{hx - 2} 207 L{hx} {hy - 14}" stroke="{_B6}" stroke-width="3" fill="none"/>'
            s += _hook6(hx, hy - 20)
            s += f'<ellipse cx="{hx + 8}" cy="{hy - 26}" rx="9" ry="6" fill="none" stroke="{_B6}" stroke-width="3.4"/>'
            s += f'<ellipse cx="{hx + 20}" cy="{hy - 38}" rx="9" ry="6" fill="none" stroke="{_B6}" stroke-width="3.4"/>'
            s += _t6(ox + 30, 194, "into the stitch", 10, a="start", f=_T6, w="700")
        else:
            sx = ox + 88
            s += _v6(sx, 188, _B6)
            s += _hook6(sx + 4, 150)
            s += f'<ellipse cx="{sx + 12}" cy="{144}" rx="9" ry="6" fill="none" stroke="{_B6}" stroke-width="3.4"/>'
            s += f'<path d="M{sx + 8} 150 q-8 14 0 30" fill="none" stroke="{_B6}" stroke-width="3" stroke-linecap="round"/>'
            s += _t6(sx, 236, "no gap, no extra chain", 11, f=_B6, w="700")
    return f'<figure class="co-fig"><svg viewBox="0 0 560 250" role="img" aria-label="Three steps of a standing single crochet in a new colour">{s}</svg><figcaption class="note">Our own drawing.</figcaption></figure>'

def _jog_svg():
    s = '<rect width="560" height="220" fill="#fff"/>'
    s += _t6(280, 22, "Stripes in spiral rounds: the jog, and the jogless finish", 13, w="700")
    heads = [("Plain spiral", "stripe steps up a round"), ("Jogless join", "stripe ends meet")]
    for p in range(2):
        ox = 8 + p * 276
        s += f'<rect x="{ox}" y="34" width="268" height="178" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t6(ox + 134, 56, heads[p][0], 12, w="700") + _t6(ox + 134, 72, heads[p][1], 11)
        cols = ["#2f8f8a", "#2f8f8a", "#b8326a", "#b8326a", "#2f8f8a"]
        for r in range(5):
            for c in range(10):
                y = 92 + r * 22
                if p == 0 and c >= 5:
                    col = cols[r - 1] if r >= 1 else cols[0]
                else:
                    col = cols[r]
                s += _v6(ox + 30 + c * 23, y, col)
        if p == 0:
            s += f'<line x1="{ox + 140}" y1="80" x2="{ox + 140}" y2="200" stroke="{_G6}" stroke-width="2" stroke-dasharray="4 4"/>'
            s += _t6(ox + 146, 206, "the step", 10, a="start", f=_G6, w="700")
        else:
            s += _t6(ox + 134, 206, "join moved one stitch each round", 10, f=_T6, w="700")
    return f'<figure class="co-fig"><svg viewBox="0 0 560 220" role="img" aria-label="Spiral stripes with a step where the round ends, next to stripes whose ends meet">{s}</svg><figcaption class="note">Our own drawing.</figcaption></figure>'

CC_JOG = [
    ("Plain spiral", "Change on the last yarn over and keep going", "Clear step", "No", "Toys where the stripe sits at the back"),
    ("Slip stitch first", "Finish the old round with the new colour, then make the first new stitch a slip stitch", "Smaller step", "No", "Quick projects, thin stripes"),
    ("Joined rounds", "Slip stitch to the first stitch, chain 1, start the next round", "None, but a visible seam", "No", "Hats and bags you can turn so the seam is at the back"),
    ("Jogless (cut) join", "Cut each round and sew the end under the first and last stitch", "None and no seam", "Yes, every round", "Amigurumi where stripes go all the way round"),
]
CC_PROB = [
    ("A loop of the old colour on the edge", "Changed colour in the turning chain", "Change on the last yarn over of the last stitch, then chain in the new colour."),
    ("A blip of the old colour on top of the first new stitch", "Finished the last old stitch fully before switching", "Pull the new colour through the last 2 loops (3 for hdc) of the stitch before."),
    ("First stitches in the new colour loose or gappy", "Tails left slack", "Tug both tails snug, work over the new tail, or start with a standing stitch."),
    ("Edge pulls in where yarn is carried", "Carried strand too tight", "Leave a little slack; check the edge lies flat before you pick the colour up."),
    ("Loops of carried yarn on the side", "Strand not trapped", "Work the turning chain or first stitch over the carried strand."),
    ("Carried colour peeks through in tapestry crochet", "Loose tension or a dark colour behind a light one", "Crochet a bit tighter, use a smaller hook or cut and rejoin for long stretches."),
    ("Stripe steps up in amigurumi", "A spiral can't end where it started", "Use the slip stitch first or the jogless join below."),
    ("Every join stacks into a line", "Started each round in the same stitch", "Move the start one stitch each round, or keep the line at the back."),
]
_cc46 = f'''<h2 id="standing">How do I join a new colour with a standing stitch?</h2>
<p>When you start a new colour somewhere other than at a colour change, for example a border or a new round on a granny square, a <strong>standing stitch</strong> is the tidiest start. It replaces the usual slip stitch, chain 1 and first stitch, so there's no gap and less bulk.</p>
{_standing_svg()}
<ol><li>Make a slip knot with the new colour and put it on the hook. Leave a 6 in (15 cm) tail.</li>
<li>Insert the hook into the stitch where the colour should start.</li>
<li>Yarn over and pull up a loop (2 loops on the hook).</li>
<li>Yarn over and pull through both loops. That's one single crochet; carry on as the pattern says.</li></ol>
<p>A standing half double or double works the same way: hold the slip knot on the hook with a finger, yarn over first, then make the stitch as usual. Work over the tail for the next few stitches so it can't pull out.</p>
<h2 id="jogless">How do I make stripes without a jog in amigurumi?</h2>
<p>Spiral rounds have no end, so a stripe always steps up where the round finishes. You can hide it, shrink it, or remove it:</p>
{_jog_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Method</th><th scope="col">What you do</th><th scope="col">Jog</th><th scope="col">Cut yarn?</th><th scope="col">Best for</th></tr></thead><tbody>
{"".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in CC_JOG)}</tbody></table></div>
<p><strong>The jogless (cut) join, step by step</strong>, for each striped round:</p>
<ol><li>Start the round by pulling up a loop in the new colour and chain 1. The chain counts as the first stitch, so work <strong>one fewer</strong> single crochet than the round needs. Work over the starting tail.</li>
<li>At the end of the round, cut the yarn leaving about 2 in (5 cm) and pull the end up through the last loop.</li>
<li>Thread the end under <strong>both loops of the first single crochet</strong> (not the chain), from back to front, and pull it through.</li>
<li>Then take it back down through the <strong>back loop of the last stitch</strong>. The join now looks like one more stitch. Work over the end in the next round.</li>
<li>Start the next round one stitch along so the joins don't stack, and move any increase from the start of the round to the end of the repeat.</li></ol>
<p>It is slower because you cut every round, so save it for stripes that show all the way round. Once the stripes are done, go back to a plain spiral.</p>
<h2 id="problems">Colour changes look messy? Fix it here</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
{"".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in CC_PROB)}</tbody></table></div>
<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> the last-yarn-over method from Crochet Spot, ChristaCo Design and MJ's Off The Hook Designs; standing stitches from Moogly, Crochet Spot and A Crocheted Simplicity; spiral stripes from PlanetJune and Hooked by Kati. The planner, tables and drawings are ours. Last checked 26 December 2026.</div>
'''
_anchor46 = '<h2>Should I knot the yarn when changing colours?</h2>'
assert _anchor46 in cc
cc = cc.replace(_anchor46, _cc46 + _anchor46, 1)
_sp_old = 'To soften it, change colour on the last yarn over, then work a slip stitch or a shorter stitch at the start of the new colour.</p>'
assert _sp_old in cc
cc = cc.replace(_sp_old, 'To soften it, change colour on the last yarn over, then work a slip stitch or a shorter stitch at the start of the new colour, or remove it with the <a href="#jogless">jogless join</a>.</p>', 1)
_q_old = cc[cc.index('<div class="quick">'):cc.index('</div>', cc.index('<div class="quick">')) + 6]
_q_new = ('<div class="quick"><strong>Quick answer:</strong> work the last stitch in the old colour until <strong>2 loops are left on the hook</strong> (3 for half double), '
          'then <strong>yarn over with the new colour and pull through</strong>; at the end of a row do this on the last stitch, then chain and turn. '
          'Leave 6 in (15 cm) tails, and for even-row stripes carry the spare colour up the side instead of cutting.</div>'
          '\n<p class="sub" style="margin-top:10px">Updated 26 December 2026. Also on this page: <a href="#standing">starting a colour with a standing stitch</a>, '
          '<a href="#jogless">stripes without a jog in amigurumi</a> and <a href="#problems">fixes for messy colour changes</a>.</p>')
cc = cc.replace(_q_old, _q_new, 1)
cc_faq += [
    ("What is a standing single crochet?", "A way to join new yarn without a slip stitch and chain. Put a slip knot of the new colour on the hook, insert into the stitch, pull up a loop, then yarn over and pull through both loops."),
    ("How do you get rid of the jog in crochet stripes?", "In spiral rounds, make the first new-colour stitch a slip stitch to shrink the step, or cut the yarn each round and sew the end under the first and last stitches so the stripe ends meet."),
    ("Why is there a loop of the old colour at the edge of my stripes?", "You changed colour in the turning chain. Change on the last yarn over of the last stitch of the row instead, then chain in the new colour."),
    ("Can you carry yarn for odd-row stripes in crochet?", "Not up the side, because the colour ends at the other edge. Cut and rejoin, or carry it inside the stitches as in tapestry crochet."),
]
