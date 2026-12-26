# 26 Dec 2026 RECOVERY run 40: improve /how-to-crochet-magic-ring (exec'd from build.py just before its page() call).
# Patches mr (page body) and mr_faq in place. Drawings and tables are ours.
# Sources (read 26 Dec 2026): PlanetJune "Amigurumi double ring" (wrap twice, ch 1, every stitch goes round both loops and
# the tail; close by pulling the tail, then the side of the smaller loop that shrinks the other loop, then the tail again;
# more secure, good for slippery yarn or many stitches); PlanetJune "Amigurumi troubleshooter" (visible horizontal bars at
# decreases = piece inside out; moving stitch marker; smaller hook than the ball band for no gaps); Moogly "How to keep a magic
# circle closed" (don't cut the tail early; weave it round the circle in the same direction, then reverse, then a third pass;
# repair an opening circle by sewing a new circle through the base of round 1 with ~12 in of matching yarn); Hobbii "Master the
# magic ring: 3 ways" (finger wrap, X method, tabletop; it only works if you crochet over the tail too); Ribblr forum "Inside out"
# (outside shows Vs, inside shows little horizontal lines; hook going in from the outside keeps the right side out).
_N0, _B0, _T0, _G0, _S0, _Y0 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#5b6b94", "#b8326a"
def _t0(x, y, t, s=12, a="middle", f=_N0, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

def _dbl_svg():
    s = '<defs><marker id="ar40" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1 L9 5 L1 9" fill="none" stroke="#e39a14" stroke-width="2"/></marker></defs>'
    s += '<rect width="560" height="250" fill="#fff"/>'
    s += _t0(280, 22, "Double magic ring: two loops, closed one at a time", 13, w="700")
    titles = [("1. Wrap twice", "two loops + the tail"), ("2. Pull the tail", "the small loop shrinks"), ("3. Pull the small loop", "then the tail again")]
    for i in range(3):
        ox = 4 + i * 184
        cx = ox + 92
        s += f'<rect x="{ox+4}" y="34" width="176" height="196" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t0(cx, 56, titles[i][0], 12, w="700") + _t0(cx, 72, titles[i][1], 11)
        if i == 0:
            s += f'<circle cx="{cx}" cy="138" r="34" fill="none" stroke="{_T0}" stroke-width="4"/>'
            s += f'<circle cx="{cx}" cy="138" r="27" fill="none" stroke="{_Y0}" stroke-width="4"/>'
            s += f'<path d="M{cx+20} 168 q10 20 26 30" fill="none" stroke="{_S0}" stroke-width="4" stroke-linecap="round"/>'
            s += _t0(cx+52, 214, "tail", 11, f=_S0, w="700") + _t0(cx-60, 214, "loop A", 11, f=_Y0, w="700") + _t0(cx-60, 100, "loop B", 11, f=_T0, w="700")
        elif i == 1:
            s += f'<circle cx="{cx}" cy="138" r="34" fill="none" stroke="{_T0}" stroke-width="4"/>'
            s += f'<circle cx="{cx}" cy="138" r="10" fill="none" stroke="{_Y0}" stroke-width="4"/>'
            s += f'<path d="M{cx+20} 168 q10 20 26 30" fill="none" stroke="{_S0}" stroke-width="4" stroke-linecap="round"/>'
            s += f'<path d="M{cx+30} 190 l18 20" stroke="{_G0}" stroke-width="3" marker-end="url(#ar40)"/>'
            s += _t0(cx-44, 214, "loop A small", 11, f=_Y0, w="700") + _t0(cx-44, 98, "loop B open", 11, f=_T0, w="700")
        else:
            s += f'<circle cx="{cx}" cy="138" r="6" fill="none" stroke="{_T0}" stroke-width="4"/>'
            s += f'<path d="M{cx-4} 132 q-30 -30 -50 -40" fill="none" stroke="{_Y0}" stroke-width="4" stroke-linecap="round"/>'
            s += f'<path d="M{cx-48} 98 l-18 -10" stroke="{_G0}" stroke-width="3" marker-end="url(#ar40)"/>'
            s += f'<path d="M{cx+4} 144 q10 24 26 40" fill="none" stroke="{_S0}" stroke-width="4" stroke-linecap="round"/>'
            s += f'<path d="M{cx+24} 178 l18 20" stroke="{_G0}" stroke-width="3" marker-end="url(#ar40)"/>'
            s += _t0(cx, 214, "both closed: hole gone", 11, f=_N0, w="700")
    return ('<svg viewBox="0 0 560 250" role="img" aria-label="Double magic ring in three steps: wrap the yarn twice so there are two loops and the tail, pull the tail so one loop shrinks, then pull that small loop to close the other loop and pull the tail once more.">' + s + '</svg>')

MR40_PROBS = [
    ("Tail won't slide, hole stays open", "Some stitches went over the ring but not over the tail", "Look at the back: the tail must run inside every stitch. Pull out round 1 and redo it under both strands"),
    ("You pull and the whole ring unravels", "You pulled the working yarn (the strand to the ball)", "Start again and pull only the short starting tail"),
    ("Tail snapped while closing", "Thin, fuzzy or chenille yarn gripped by tight stitches", "Close in small tugs as you go; make round 1 loose, or start in smooth cotton, or use a double ring"),
    ("Ring opens up after a few rounds or a wash", "Tail trimmed short, or woven in one direction only", "Pull it closed again and weave the tail round, then back the other way, then off to one side"),
    ("A small hole that won't fully close", "Many tall stitches (10+ dc) in the ring", "Normal for dc rings; use fewer stitches, or a double ring and pull both loops"),
    ("Circle cups into a bowl", "Too few stitches in the ring or too few increases", "Follow the count; for a flat sc circle add 6 stitches every round"),
    ("Circle ruffles", "Too many stitches in the ring or too many increases", "Count each round; our circle calculator lists the right number per round"),
    ("Amigurumi shows little horizontal bars", "The piece is inside out (you're looking at the wrong side)", "Push it right side out so the Vs face outwards; the tail usually sits inside"),
]
MR40_P = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in MR40_PROBS)
MR40_WAYS = [
    ("Finger wrap", "Wrap the yarn round one or two fingers so the tail crosses the working yarn", "The usual way; quick once you know it", "Ring can slip off your fingers at first"),
    ("Tabletop", "Lay a loop flat on the table, tail underneath, and hook through it there", "First-timers, or anyone with stiff hands", "You have to pick it up after round 1 starts"),
    ("X method", "Wrap round two fingers to make an X, hook the bottom strand and catch the top one", "Even tension, and the ring stays put", "More steps to learn"),
    ("Double ring", "Wrap twice so there are two loops; stitch over both and the tail", "Slippery yarn, amigurumi, rings that keep opening", "Takes two pulls to close"),
]
MR40_W = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in MR40_WAYS)

_mr40 = f'''<h2 id="problems">Magic ring problems and how to fix them</h2>
<p>Almost every magic ring problem comes from one of two things: a stitch that missed the tail, or a tail that wasn't secured. Find what you see on the left.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>{MR40_P}</tbody></table></div></div>
<div class="narrow prose">
<h2 id="ways">Four ways to make the ring: which is easiest?</h2>
<p>They all end the same way: stitches worked over a loop and the tail, then the tail pulled. Only the first wrap differs. If the finger wrap keeps falling off, try the tabletop way first.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Method</th><th scope="col">How the loop is made</th><th scope="col">Best for</th><th scope="col">Downside</th></tr></thead><tbody>{MR40_W}</tbody></table></div></div>
<div class="narrow prose">
<h2 id="double">How do you make a double magic ring?</h2>
<p>A double ring is the most secure start for amigurumi, slippery yarn like cotton or bamboo, and rings that keep working loose.</p>
<figure class="co-fig">{_dbl_svg()}<figcaption class="note">Our drawing, seen from the front.</figcaption></figure>
<ol><li>Wrap the yarn twice round two fingers so there are two loops, with the tail crossing over the working yarn.</li>
<li>Put the hook under both loops, pull up a loop of working yarn and chain 1.</li>
<li>Work round 1 into the ring: every stitch goes round both loops and the tail, three strands in all.</li>
<li>Pull the tail. One loop shrinks and the other stays open.</li>
<li>Find the side of the small loop that moves the open loop when you tug it, and pull it until the open loop disappears.</li>
<li>Pull the tail again to close the first loop. Then join or carry on in a spiral as usual.</li></ol>
<h2 id="right-side">Which side of the magic ring is the right side?</h2>
<p>In amigurumi and other spiral rounds, the right side shows neat little <strong>V</strong> shapes (or X shapes if you yarn under). The wrong side shows rows of small <strong>horizontal bars</strong>. If your piece shows bars, it isn't ruined: it's just inside out, so push it the other way. With the right side facing you, the hook goes into each stitch from the outside of the piece, and the starting tail usually ends up inside, where it's stuffed over and hidden. For a flat circle like a coaster, either side can face up; pick one and keep it.</p>
<h2 id="repair">How do I fix a magic ring that has already opened?</h2>
<p>If the tail is still there, thread it on a yarn needle, pull the ring shut and weave it again: once round the back of round 1 in the direction it was going, once back the other way, then a few stitches off to one side. If the tail was cut, thread about 12 in (30 cm) of matching yarn, run it through the base of every round 1 stitch from the back like a drawstring, pull it closed and weave both ends in the same way.</p>
<p class="note">How we checked this page: stitch counts against Sarah Maker, Love Life Yarn and B.Hooked; the double ring against PlanetJune; securing and repairing the tail against Moogly; the four starting methods against Hobbii; right and wrong side against PlanetJune's amigurumi troubleshooter and crocheters on Ribblr. Tables and drawings are ours. Last checked 26 December 2026.</p>
'''

_anchor40 = '<h2>What\'s the difference between a magic ring and a magic circle?</h2>'
assert _anchor40 in mr
mr = mr.replace(_anchor40, _mr40 + _anchor40, 1)
_q_old = mr[mr.index('<div class="quick">'):mr.index('</div>', mr.index('<div class="quick">')) + 6]
_q_new = ('<div class="quick"><strong>Quick answer:</strong> loop the yarn so the tail crosses the working yarn, pull up a loop, '
          '<strong>chain 1</strong>, then work <strong>6 single crochet</strong> into the ring, going under both the ring and the tail. '
          '<strong>Pull the tail</strong> to close the hole, and weave the tail in both directions so it never opens.</div>'
          '\n<p class="sub" style="margin-top:10px">Updated 26 December 2026. Also on this page: <a href="#problems">magic ring problems and fixes</a>, '
          '<a href="#ways">four ways to make the ring</a>, <a href="#double">the double magic ring</a>, <a href="#right-side">which side is the right side</a> '
          'and <a href="#repair">fixing a ring that opened</a>.</p>')
mr = mr.replace(_q_old, _q_new, 1)
_note40 = 'Left-handed? It\'s the same steps mirrored: the tail sits on the other side.</p>'
assert _note40 in mr
mr = mr.replace(_note40, _note40 + '\n<p>For half double crochet start with ch 2 and 8 hdc; for double crochet, ch 3 and 10 to 12 dc. The table below has the counts for the next rounds too.</p>', 1)
mr_faq += [
    ("How do you make a double magic ring?", "Wrap the yarn twice so there are two loops, chain 1, and work round 1 over both loops and the tail. Pull the tail to shrink one loop, pull that small loop to close the other, then pull the tail again."),
    ("Why does my magic ring tail break when I pull it?", "The stitches are gripping a thin or fuzzy yarn. Close the ring in small tugs, work round 1 looser, start in a smooth cotton, or use a double magic ring."),
    ("Which side of a magic ring is the right side?", "The side with little V shapes. The side with horizontal bars is the wrong side; in amigurumi that usually faces inside, with the tail hidden in the stuffing."),
    ("How do I fix a magic ring that came open?", "Pull it closed with the tail and weave the tail round the back of round 1, then back the other way. If the tail was cut, run about 12 in of matching yarn through the base of round 1 like a drawstring, pull it closed and weave in."),
]
