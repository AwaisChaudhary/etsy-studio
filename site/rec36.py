# 25 Dec 2026 RECOVERY run 36: improve /basic-crochet-stitches (exec'd from build.py just before its page() call).
# Patches bsp (page body) and bs_faq in place. All drawings are our own SVG; tables and the practice plan are ours.
# Sources (read 25 Dec 2026): B.Hooked "Uneven crochet edges? Here's why and how to fix them" (turning chain counts -> skip first
# stitch, last stitch in top of turning chain; doesn't count -> work first stitch; slant = every row, dip = one row, bumpy edge with
# right count = turning chain too tall, use one fewer; undo is the only true fix). EasyCrochet "Common crochet mistakes and how to
# avoid them" (tight foundation chain -> chain with a hook one size larger; yarn under instead of over; marker in last stitch;
# light solid yarn). I Can Crochet That "8 crochet mistakes" (hook slipping out -> both loops of the V; curling -> tension/hook
# size, block; markers every 5-10 sts). Darn Good Yarn "10 common crochet mistakes" (front loop only by accident; first stitch in
# wrong chain; 5-6 in tail; gauge swatch). Jo to the World "How to hold a crochet hook" (knife and pencil grips, neither better,
# don't grip tight). Handy Little Me "Best yarn for crochet beginners" (worsted, 5-6 mm H-8 to J-10, acrylic/cotton/wool blends,
# light solid colours; avoid dark, variegated, mohair, eyelash, boucle, lace-sport weights). Lion Brand "Best yarns for
# beginners" (smooth, light/solid, worsted, machine-washable).
_N6, _B6, _T6, _G6, _S6 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#5b6b94"
def _t6(x, y, t, s=13, a="middle", f=_N6, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

def _bs36_panel(ox, counts):
    # One edge drawing: row below (6 stitches, grey) + where the new row's first and last stitches go after turning.
    s = ""
    n, w, gap = 6, 26, 6
    x0 = ox + 26
    tall = 34
    for i in range(n):
        x = x0 + i * (w + gap)
        s += f'<rect x="{x}" y="130" width="{w}" height="{tall}" rx="5" fill="#fff" stroke="{_S6}" stroke-width="2"/>'
        s += f'<ellipse cx="{x + w/2}" cy="128" rx="{w/2}" ry="5" fill="#fff" stroke="{_S6}" stroke-width="2"/>'
    tx = x0 + n * (w + gap) - gap + 14
    links = 3 if counts else 1
    for k in range(links):
        s += f'<ellipse cx="{tx}" cy="{118 - k * 15}" rx="7" ry="9" fill="none" stroke="{_B6}" stroke-width="3"/>'
    s += _t6(ox + 266, 190, "ch 3 counts as a stitch" if counts else "ch 1 doesn't count", 11, a="end", f=_B6, w="700")
    first_i = n - 2 if counts else n - 1
    fx = x0 + first_i * (w + gap) + w / 2
    s += f'<path d="M{fx} 92 L{fx} 114" stroke="{_T6}" stroke-width="3" marker-end="url(#ar36)"/>'
    s += _t6(fx, 84, "first stitch", 11, f=_T6, w="700")
    if counts:
        sx = x0 + (n - 1) * (w + gap) + w / 2
        s += _t6(sx, 176, "skip", 11, f=_S6)
        lx = x0 - 13
        for k in range(3):
            s += f'<ellipse cx="{lx}" cy="{158 - k * 14}" rx="6" ry="8" fill="none" stroke="{_S6}" stroke-width="2" stroke-dasharray="3 2"/>'
        s += f'<path d="M{lx} 76 L{lx} 112" stroke="{_G6}" stroke-width="3" marker-end="url(#ar36)"/>'
        s += _t6(lx - 6, 56, "last stitch: top of", 11, a="start", f="#a86a00", w="700") + _t6(lx - 6, 70, "the old ch 3", 11, a="start", f="#a86a00", w="700")
    else:
        lx = x0 + w / 2
        s += f'<path d="M{lx} 76 L{lx} 114" stroke="{_G6}" stroke-width="3" marker-end="url(#ar36)"/>'
        s += _t6(lx - 12, 68, "last stitch", 11, a="start", f="#a86a00", w="700")
    return s

def _bs36_svg():
    s = '<defs><marker id="ar36" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M1 1 L9 5 L1 9" fill="none" stroke="#1f2a44" stroke-width="2"/></marker></defs>'
    s += '<rect width="560" height="250" fill="#fff"/>'
    s += _t6(140, 24, "Single crochet rows", 14, w="700") + _t6(420, 24, "Double crochet rows", 14, w="700")
    s += '<line x1="280" y1="12" x2="280" y2="196" stroke="#e3ddd0" stroke-width="2"/>'
    s += _bs36_panel(6, False) + _bs36_panel(286, True)
    s += _t6(280, 222, "Row below in grey; you have just turned, so the new row runs right to left.", 11, f=_S6)
    s += _t6(280, 240, "Same number of stitches every row. Our own drawing, not to scale.", 11, f=_S6)
    return ('<svg viewBox="0 0 560 250" role="img" aria-label="Where the first and last stitch of a row go: in single crochet rows the chain 1 does not count, so the first stitch goes in the first stitch and the last in the last stitch; in double crochet rows the chain 3 counts, so skip the first stitch and put the last stitch in the top of the previous turning chain">'
            + s + '</svg>')

BS36_MISTAKES = [
    ("Edges slant outwards, piece gets wider", "A stitch added at a row end: working into the first stitch when the turning chain already counts, or two stitches in one", "Count after every row. Skip the first stitch when the turning chain counts (drawing above)"),
    ("Edges slant inwards, piece gets narrower", "The last stitch missed, usually the top of the turning chain, which is easy to overlook", "Put a marker in the top of each turning chain and work your last stitch into it"),
    ("A single dip or bump at the edge", "One row was a stitch short or long", "Undo back to that row, or hide it with a border of taller or shorter stitches"),
    ("Correct count, but the edge is loopy and bumpy", "Turning chains taller than the stitches beside them", "Use one fewer chain (for example ch 2 for a double crochet row), or chain tighter"),
    ("First row is tight and the piece puckers at the bottom", "Foundation chain tighter than the stitches", "Make the chain with a hook one size bigger, then switch back to the pattern hook"),
    ("Hook keeps slipping out, fabric has ridges", "Going into only one loop of the V by accident", "Put the hook under both loops of the top V unless the pattern says front or back loop"),
    ("Stitches look twisted or messy", "Yarn wrapped under the hook instead of over", "Yarn over from back to front, over the top of the hook"),
    ("Fabric curls or won't lie flat", "Tension too tight, or a hook too small for the yarn", "Go up a hook size and loosen your grip; blocking flattens what's left"),
]
BS36_MIST = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in BS36_MISTAKES)

BS36_GRIP = [("How you hold it", "Like a dinner knife: hand over the hook, handle under your palm", "Like a pencil: hook rests between thumb and index finger, handle past your knuckle"),
             ("Moves come from", "Wrist and fingers", "Fingers"),
             ("Comfort tip", "Rest the index finger on the flat thumb rest", "Hold near the thumb rest, not the tip"),
             ("Same stitches?", "Yes", "Yes")]
BS36_GR = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in BS36_GRIP)

BS36_KIT = [("Yarn weight", "Worsted (medium, 4)", "Thick enough to see each stitch, works up fast. Bulky (5) is fine too", "Lace, fingering and sport: stitches are tiny"),
            ("Hook", "5 to 6 mm (H-8 to J-10)", "Matches worsted; check the yarn label", "Very small steel hooks"),
            ("Colour", "Light or medium solid", "Shows every V and the turning chain", "Black, navy and busy variegated yarns"),
            ("Fibre", "Acrylic, wool blend or cotton blend", "Smooth, cheap and easy to undo", "Mohair, eyelash, boucle and other fluffy or novelty yarns"),
            ("Extras", "4 to 6 stitch markers, scissors, a blunt yarn needle", "Mark row ends; weave in tails of 5 to 6 in", "")]
BS36_K = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d or '-'}</td></tr>" for a, b, c, d in BS36_KIT)

BS36_WEEK = [("1", "Slip knot and chain: make chains of 20, pull out, repeat", "Your chains are even and you can count 20 without losing track"),
             ("2", "Single crochet: chain 16, work 10 rows", "Still 15 stitches on row 10, straight edges"),
             ("3", "Half double crochet: 10 rows on the same width", "You can find the top of the turning chain"),
             ("4", "Double crochet: 10 rows, chain 3 counts as the first stitch", "Edges stay straight with the skip-first rule"),
             ("5", "Treble crochet: 6 rows, then one row of slip stitch along the top", "4 loops on the hook after you pull up the loop"),
             ("6", "Mix: 2 rows of each stitch in one swatch, then fasten off and weave in", "Your first finished sampler"),
             ("7", "Start a dishcloth or a granny square", "A real project on the hook")]
BS36_W = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in BS36_WEEK)

_bs36_edge = f'''<h2 id="edges">Why is my crochet getting wider or narrower?</h2>
<p>Almost always a stitch gained or lost at the edges. A stitch added in the first stitch (when the turning chain also counts) or one missed at the end (the top of the turning chain is easy to miss) changes the count each row. The rule for where the first and last stitches go:</p>
<figure class="co-fig">{_bs36_svg()}<figcaption class="note">Our drawing. When the turning chain counts, skip the first stitch and finish in the top of the old turning chain.</figcaption></figure>
<p><strong>Read the edge:</strong> a steady slant means a stitch gained or lost every row; a single dip or bump means one row was off; a loopy edge with the right count means the turning chains are too tall. Put a stitch marker in the first and last stitch of every row, count after each row for a while, and use a <a href="{href("row-counter.html")}">row counter</a> to keep your place.</p>'''

_bs36_more = f'''<h2 id="mistakes">Why does my crochet look wrong? Beginner mistakes and fixes</h2>
<p>Almost every first swatch has one of these. Find what you see in the left column.</p></div>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>{BS36_MIST}</tbody></table></div>
<div class="narrow prose">
<p>Pulling out rows (frogging) is normal: smooth acrylic or cotton unravels cleanly, so you can redo a row in a minute. Put a marker in your live loop before you put the work down so it can't unravel by itself.</p>
<h2 id="hold">How do I hold the hook and yarn?</h2>
<p>There are two common grips and neither is better: pick the one that feels comfortable and lets you keep a loose wrist.</p></div>
<div class="tbl-wrap"><table><thead><tr><th scope="col"></th><th scope="col">Knife grip</th><th scope="col">Pencil grip</th></tr></thead><tbody>{BS36_GR}</tbody></table></div>
<div class="narrow prose">
<p>The other hand controls the yarn. One easy way: run the yarn from the ball between your little and ring fingers, then over your index finger, and pinch the work just below the hook with your thumb and middle finger. Lifting or lowering your index finger loosens or tightens the yarn. Don't squeeze the hook: a tight grip makes tight stitches and sore hands. If your hands ache, take regular breaks and relax your grip.</p>
<h2 id="start">What yarn and hook should a beginner use?</h2>
<p>A smooth, light-coloured <strong>worsted</strong> yarn and a <strong>5 to 6 mm (H-8 to J-10)</strong> hook. You can see each stitch, mistakes are easy to undo, and it works up quickly.</p></div>
<div class="tbl-wrap"><table><thead><tr><th scope="col"></th><th scope="col">Pick</th><th scope="col">Why</th><th scope="col">Avoid at first</th></tr></thead><tbody>{BS36_K}</tbody></table></div>
<div class="narrow prose">
<p>Check the hook on the yarn label and our <a href="{href("hook-needle-sizes.html")}">hook size chart</a>. Aluminium hooks let yarn glide; wood or bamboo grip a little more if your stitches keep sliding off.</p>
<h2 id="week">A first-week practice plan</h2>
<p>About 20 to 30 minutes a day. Each day adds one stitch, and day 7 gives you something to keep. Count your stitches at the end of every row.</p></div>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Day</th><th scope="col">Do this</th><th scope="col">You're done when</th></tr></thead><tbody>{BS36_W}</tbody></table></div>
<div class="narrow prose">
<p class="note">How we checked this page: stitch steps and turning chains against the Craft Yarn Council and Lion Brand; edges against B.Hooked; beginner mistakes against EasyCrochet, I Can Crochet That and Darn Good Yarn; grips against Jo to the World; beginner yarn and hooks against Handy Little Me and Lion Brand. Drawings, tables and the practice plan are our own. Last checked 25 December 2026.</p>
'''

_old_edge = bsp[bsp.index('<h2>Why is my crochet getting wider or narrower?</h2>'):bsp.index('<h2>Why are US and UK crochet terms different?</h2>')]
bsp = bsp.replace(_old_edge, _bs36_edge + "\n")
bsp = bsp.replace('<div class="callout"><strong>Ready for a first project?</strong>', _bs36_more + '<div class="callout"><strong>Ready for a first project?</strong>', 1)
bsp = bsp.replace('<div class="bs-terms">', '<p class="sub" style="margin-top:10px">Updated 25 December 2026. Also on this page: <a href="#edges">straight edges</a>, <a href="#mistakes">beginner mistakes and fixes</a>, <a href="#hold">holding the hook</a>, <a href="#start">best yarn and hook to start</a> and <a href="#week">a first-week practice plan</a>.</p>\n<div class="bs-terms">', 1)
assert "#week" in bsp and 'id="edges"' in bsp and 'id="mistakes"' in bsp
bs_faq += [
    ("Why is my crochet getting wider?", "You are adding a stitch at the row ends, usually by working into the first stitch when the turning chain already counts as a stitch. Skip the first stitch in that case, count after every row, and mark the first and last stitch."),
    ("Should I hold my crochet hook like a pencil or a knife?", "Either. Both grips make the same stitches and neither is more correct. Pick the one that feels comfortable and don't squeeze the hook."),
    ("What yarn and hook size is best for beginners?", "A smooth, light-coloured worsted (medium, 4) yarn in acrylic or a wool or cotton blend, with a 5 to 6 mm (H-8 to J-10) hook. Avoid dark, fluffy, novelty and very thin yarns for your first projects."),
    ("Why is my foundation chain so tight?", "Most beginners chain tighter than they crochet. Make the chain with a hook one size bigger than the pattern hook, then switch back for the first row."),
]
