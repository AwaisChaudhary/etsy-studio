# 26 Dec 2026 RECOVERY run 43: improve /how-to-crochet-increase (exec'd from trends10.py just before its page() call).
# Patches cip (page body) and ci_faq in place. Drawings and tables are ours.
# Sources (read 26 Dec 2026): PlanetJune "Invisible increase for amigurumi" (sc FLO then sc both loops of same st; two sts in one
# hole stretch it and leave a gap; not for turned rounds, FLO/BLO sections or a colour change between the pair; for turned work
# BL then both loops); CraftTribe "4 reasons your crochet circle is ruffling" (US/UK mix-up, working between sts, tight tension,
# small hook; start sc 6, hdc 8, dc 12); LoveCrafts "How to crochet a flat circle" (8 Sep 2026: ruffle = too many sts, cup = too
# few, go back to last right round; one more st between increases each round); Just Be Crafty "How to crochet a flat circle (sc,
# hdc & dc)" (sc 6, hdc 8, dc 12; total = start x round; sc/hdc starting chain doesn't count, dc ch 3 does); B.Hooked "How to make
# a perfectly flat crochet circle" (sc 6, hdc 8, dc 10, tr 12; uneven spacing makes it lopsided).
import math as _m43
_N3, _B3, _T3, _Y43 = "#1f2a44", "#b8326a", "#2f8f8a", "#9aa6c4"

def _t3(x, y, t, s=12, a="middle", f=_N3, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

def _stagger_svg():
    s = '<rect width="600" height="290" fill="#fff"/>'
    heads = [("Stacked increases", "same spot every round", _B3), ("Staggered increases", "shifted half a repeat on alternate rounds", _T3)]
    for p in range(2):
        ox = 8 + p * 296
        cx, cy = ox + 146, 160
        s += f'<rect x="{ox}" y="8" width="288" height="274" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t3(cx, 32, heads[p][0], 14, w="700") + _t3(cx, 50, heads[p][1], 11, f=heads[p][2], w="600")
        for k in range(1, 6):
            r = 20 * k
            if p == 0:
                pts = " ".join(f"{cx + r * _m43.cos(_m43.radians(60 * i - 90)):.1f},{cy + r * _m43.sin(_m43.radians(60 * i - 90)):.1f}" for i in range(6))
                s += f'<polygon points="{pts}" fill="none" stroke="{_Y43}" stroke-width="2.2"/>'
            else:
                s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{_Y43}" stroke-width="2.2"/>'
            if k >= 2:
                off = 0 if (p == 0 or k % 2 == 0) else 30
                for i in range(6):
                    a = _m43.radians(60 * i - 90 + off)
                    s += f'<circle cx="{cx + r * _m43.cos(a):.1f}" cy="{cy + r * _m43.sin(a):.1f}" r="4" fill="{heads[p][2]}"/>'
        s += _t3(cx, 276, "corners appear by round 5 or 6" if p == 0 else "edge stays round", 11, f=_N3)
    return ('<svg viewBox="0 0 600 290" role="img" aria-label="Two crochet circles from above. Left: increases stacked in the same 6 '
            'places every round make a hexagon. Right: increases shifted on alternate rounds keep the circle round.">' + s + '</svg>')

CI43_START = [
    ("Single crochet (sc)", "6", "6", "6, 12, 18, 24, 30, 36", "Chain 1 doesn't count. Work in a spiral or join; most amigurumi spiral."),
    ("Half double (hdc)", "8", "8", "8, 16, 24, 32, 40, 48", "Chain 1 or 2 usually doesn't count."),
    ("Double crochet (dc)", "12 (some designers use 10 or 11)", "the same as round 1", "12, 24, 36, 48, 60, 72", "Chain 3 often counts as the first dc: check your pattern. If 12 ruffles for you, try 10 or 11."),
]
CI43_S = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{f}</td></tr>" for a, b, c, d, f in CI43_START)

CI43_READ = [
    ("inc, sc inc", "2 sc in the next stitch", "+1"),
    ("2 sc in next st (UK: 2 dc in next st)", "the same increase written out; UK dc is US sc", "+1"),
    ("inc in each st around, or 2 sc in each st", "every stitch gets 2, so the count doubles", "x2"),
    ("(sc 2, inc) x 6, or *sc in next 2 sts, 2 sc in next st; rep from * around", "3 stitches become 4, six times", "+6"),
    ("3 sc in next st", "a corner: 2 extra stitches in one place", "+2"),
    ("inv inc", "the invisible increase: front loop first, then both loops", "+1"),
    ("V-st", "(dc, ch 1, dc) in one stitch, a lacy increase", "+1 or +2, check the pattern"),
    ("[18] or (18 sts) at the end", "the stitch count you should have after the round", "check"),
]
CI43_R = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in CI43_READ)

CI43_PROBS = [
    ("Circle cups into a bowl", "Too few increases, or tight stitches", "Go back to the last round with the right count and redo it (LoveCrafts). Check the table above, or go up a hook size."),
    ("Circle ruffles like a frill", "Too many increases, UK and US terms mixed up, or a hook that's too small", "Count the last round, check which terms the pattern uses, and loosen up or go up a hook size (CraftTribe)."),
    ("Circle turns into a hexagon", "Increases stacked in the same place every round", "Stagger them on alternate rounds, as in the drawing. The writer above does it for you."),
    ("Circle is lopsided or oval", "Increases spaced unevenly", "Mark each increase for a round and check they're the same distance apart."),
    ("Small hole at every increase", "Two stitches in one stitch stretch it open", "Use the invisible increase on toys (PlanetJune). On blankets, blocking closes it."),
    ("Joined rounds gain a stitch each time", "A stitch went into the slip stitch join, or the chain 1 was counted", "For sc and hdc the starting chain doesn't count. Put the first stitch in the same stitch as the join."),
    ("Rows slowly get wider", "A stitch is going into the turning chain at the row end", "Count each row and stop at the last real stitch."),
    ("Count one short", "An increase was missed", "Clip a marker on each increase on tricky rounds so you can count them."),
    ("Invisible increase looks odd in turned rounds", "It's made for rounds worked with one side facing", "In turned work use the back loop, then both loops (PlanetJune), or just use a normal increase."),
]
CI43_P = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in CI43_PROBS)

# 1. quick answer: 2 sentences + updated line + jump links
_q0 = cip.index('<div class="quick">')
_q1 = cip.index('</div>', _q0) + 6
cip = cip[:_q0] + (
    '<div class="quick"><strong>Quick answer:</strong> to increase in crochet, work <strong>2 stitches into the same stitch</strong>, '
    'so one stitch becomes two (written <strong>inc</strong> or <strong>2 sc in next st</strong>). For a flat circle in single crochet, '
    'start with 6 stitches and add 6 every round: (sc 1, inc), then (sc 2, inc), and so on.</div>'
    '\n<p class="sub" style="margin-top:10px">Updated 26 December 2026. Also on this page: <a href="#per-round">how many to increase per round</a>, '
    '<a href="#stagger">keeping a circle round</a>, <a href="#reading">how patterns write increases</a> and '
    '<a href="#problems">when increases look wrong</a>.</p>') + cip[_q1:]

# 2. per-round table + stagger drawing, around the existing "increase evenly" section
_ev = '<h2>How to increase evenly in a round</h2>'
assert _ev in cip
cip = cip.replace(_ev, '''<h2 id="per-round">How many stitches do you increase per round?</h2>
<p>For a flat circle, add the same number of stitches every round as you started with. Taller stitches need more, because the round is further from the centre. Round 2 is always "inc in every stitch", and after that you work one more plain stitch between increases each round, so round <em>n</em> has <em>n</em> times the starting count.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Stitch</th><th scope="col">Round 1</th><th scope="col">Add each round</th><th scope="col">Rounds 1 to 6</th><th scope="col">Starting chain</th></tr></thead><tbody>''' + CI43_S + '''</tbody></table></div>
<p class="note" style="margin-top:12px">Our table. Counts match CraftTribe and Just Be Crafty; B.Hooked uses 10 for dc. Your tension decides, so trust what lies flat.</p></div>
<div class="narrow prose">
<h2 id="stagger">How to increase evenly in a round</h2>''', 1)
_st = 'The writer above gives you both versions.'
assert _st in cip
cip = cip.replace(_st, _st + '</p>\n<figure class="co-fig">' + _stagger_svg() + '<figcaption class="note">Our drawing: 6 increases a round in single crochet, seen from above. Dots are increases.</figcaption></figure>\n<p>', 1)

# 3. reading table + problems table replace the old "getting wider" list
_w0 = cip.index('<h2>Why is my crochet getting wider (or not)?</h2>')
_w1 = cip.index('</ul>', _w0) + 5
cip = cip[:_w0] + '''<h2 id="reading">How do patterns write increases?</h2>
<p>The same move goes by several names. Here's how to read them, and what each does to your stitch count.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">In the pattern</th><th scope="col">What you do</th><th scope="col">Stitch count</th></tr></thead><tbody>''' + CI43_R + '''</tbody></table></div></div>
<div class="narrow prose">
<h2 id="problems">Increase gone wrong? What you see and how to fix it</h2></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>''' + CI43_P + '''</tbody></table></div></div>
<div class="narrow prose">
<p>Need to go smaller instead? See <a href="''' + href("how-to-crochet-decrease.html") + '''">how to decrease in crochet</a>, the mirror of this page.</p>''' + cip[_w1:]

# 4. sources note replaces the old one-line note
_n0 = cip.index('<p class="note">Increasing is a standard crochet technique')
_n1 = cip.index('</p>', _n0) + 4
cip = cip[:_n0] + ('<p class="note">How we checked this page: the increase itself against Yarnspirations, Gathered, Mary Maxim, Hobbii and '
    'Crocheting For Dummies; the invisible increase against PlanetJune; circle counts, cupping and ruffling against LoveCrafts, CraftTribe, '
    'Just Be Crafty and B.Hooked. The tables, the writer and the drawings are ours. Last checked 26 December 2026.</p>') + cip[_n1:]

ci_faq += [
    ("Why is my crochet circle cupping?", "It has too few stitches for its size, or your stitches are tight. Count the last round against the pattern, redo it from the last correct round, or go up a hook size."),
    ("Why is my crochet circle ruffling?", "Too many stitches: an extra increase, US and UK terms mixed up, or tight tension with a small hook. Count, check the terms and try a bigger hook."),
    ("How many stitches do you start a double crochet circle with?", "Usually 12, with 12 added each round. Some designers use 10 or 11; if your dc circle ruffles, try fewer."),
    ("What does (sc 2, inc) x 6 mean?", "Single crochet in the next 2 stitches, then 2 single crochet in the next stitch, and repeat that 6 times. It adds 6 stitches to the round."),
]
