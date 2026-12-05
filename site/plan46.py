# ---------------- 5 Dec 2026 run 48: HOW TO MAKE LUCKY STARS (origami paper stars) + strip calculator and printable strips ----------------
# Executed from build.py after plan45.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27 from plan27).
# Quality rules (DEMAND.md 30 Nov): 3rd and last new page on 5 Dec.
# Demand: AH1 'how to make lucky stars' / 'how to make an origami star step by step christmas' (SERP 5 Dec: origami.me star + christmas origami,
# PlanetJune lucky wishing stars x2, Origami Resource Center, Instructables x3 (lucky stars, BIG lucky stars, easy Christmas star), HGTV little paper
# stars x2, Red Ted Art lucky star, Gathering Beauty x2, Gathered Christmas star + paper star, Chandra/Harvard mini star PDF, Kids Activities Blog,
# Skillshare). All photo or video tutorials; none sizes the strips for your paper, counts strips per sheet or prints ready-to-cut strips.
# Facts: star is about 1.5x the strip width (PlanetJune); strips are typically 25 to 30 times as long as wide (PlanetJune 35 x 1.25 cm,
# 30 x 1 cm, 15 x 0.6 cm), 13:1 works as a minimum (Origami Resource Center). Jar counts and times are our estimates.
# JS in assets/app.js (lks-*).

_LKA, _LKB = "#f2c14e", "#e8a33d"


def _pent(cx, cy, r, rot=-90):
    import math as _m
    return " ".join(f"{cx + r * _m.cos(_m.radians(rot + 72 * i)):.1f},{cy + r * _m.sin(_m.radians(rot + 72 * i)):.1f}" for i in range(5))


def _lks_svg(step, label):
    if step == 1:
        s = (f'<rect x="20" y="86" width="240" height="22" rx="2" fill="{_LKA}" stroke="{_INK}" stroke-width="2"/>'
             f'<path d="M20 120 H260" stroke="{_BERRY}" stroke-width="2"/><path d="M20 115 v10 M260 115 v10" stroke="{_BERRY}" stroke-width="2"/>'
             f'<path d="M270 86 v22" stroke="{_TEAL}" stroke-width="2"/><path d="M266 86 h8 M266 108 h8" stroke="{_TEAL}" stroke-width="2"/>'
             f'<text x="140" y="140" {_T12} text-anchor="middle">25 to 30 times as long as it is wide</text>'
             f'<text x="140" y="66" {_T12} text-anchor="middle">a strip of paper, e.g. 1 cm x 28 cm</text>')
    elif step == 2:
        s = (f'<path d="M30 120 H120 Q160 120 160 90 Q160 60 130 60 Q100 60 104 92 L120 150 H250" fill="none" stroke="{_INK}" stroke-width="20" stroke-linejoin="round"/>'
             f'<path d="M30 120 H120 Q160 120 160 90 Q160 60 130 60 Q100 60 104 92 L120 150 H250" fill="none" stroke="{_LKA}" stroke-width="16" stroke-linejoin="round"/>'
             f'<text x="60" y="104" {_T12} text-anchor="middle">short end</text><text x="210" y="178" {_T12} text-anchor="middle">long end</text>'
             f'<text x="140" y="34" {_T12} text-anchor="middle">loop the short end round and through</text>')
    elif step == 3:
        s = (f'<rect x="150" y="84" width="120" height="26" fill="{_LKA}" stroke="{_INK}" stroke-width="2"/>'
             f'<polygon points="{_pent(110, 96, 40)}" fill="{_LKA}" stroke="{_INK}" stroke-width="2"/>'
             f'<polygon points="{_pent(110, 96, 40)}" fill="none" stroke="{_LKB}" stroke-width="1.5" transform="translate(4 3) scale(.93)" transform-origin="110 96"/>'
             f'<path d="M92 112 L72 124" stroke="{_BERRY}" stroke-width="3" stroke-dasharray="4 3"/>'
             f'<text x="140" y="170" {_T12} text-anchor="middle">flatten gently into a pentagon,</text><text x="140" y="186" {_T12} text-anchor="middle">tuck the short end inside</text>')
    elif step == 4:
        s = (f'<polygon points="{_pent(110, 92, 40)}" fill="{_LKA}" stroke="{_INK}" stroke-width="2"/>'
             f'<path d="M142 78 L196 54 L250 54" fill="none" stroke="{_INK}" stroke-width="18"/><path d="M142 78 L196 54 L250 54" fill="none" stroke="{_LKA}" stroke-width="14"/>'
             f'<path d="M200 96 Q220 130 170 140" fill="none" stroke="{_BERRY}" stroke-width="3"/><path d="M170 140 l10 -8 l2 12 z" fill="{_BERRY}"/>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">wrap the long end along each edge in turn,</text><text x="140" y="192" {_T12} text-anchor="middle">keeping the pentagon shape</text>')
    elif step == 5:
        s = (f'<polygon points="{_pent(130, 92, 46)}" fill="{_LKA}" stroke="{_INK}" stroke-width="2"/>'
             f'<polygon points="{_pent(130, 92, 30)}" fill="none" stroke="{_LKB}" stroke-width="1.5"/>'
             f'<path d="M168 66 L200 46" stroke="{_INK}" stroke-width="12"/><path d="M168 66 L200 46" stroke="{_LKA}" stroke-width="8"/>'
             f'<path d="M206 40 Q226 60 180 74" fill="none" stroke="{_BERRY}" stroke-width="3"/>'
             f'<text x="140" y="172" {_T12} text-anchor="middle">tuck the last bit of strip under</text><text x="140" y="188" {_T12} text-anchor="middle">the layer next to it</text>')
    else:
        import math as _m
        pts = []
        for i in range(10):
            r = 52 if i % 2 == 0 else 30
            a = _m.radians(-90 + 36 * i)
            pts.append(f"{140 + r * _m.cos(a):.1f},{92 + r * _m.sin(a):.1f}")
        s = (f'<polygon points="{" ".join(pts)}" fill="{_LKA}" stroke="{_INK}" stroke-width="2" stroke-linejoin="round"/>'
             + "".join(f'<path d="M{140 + 50 * _m.cos(_m.radians(-54 + 72 * i)):.1f} {92 + 50 * _m.sin(_m.radians(-54 + 72 * i)):.1f} L{140 + 32 * _m.cos(_m.radians(-54 + 72 * i)):.1f} {92 + 32 * _m.sin(_m.radians(-54 + 72 * i)):.1f}" stroke="{_BERRY}" stroke-width="3" marker-end="url(#lks-ah)"/>' for i in range(5))
             + f'<defs><marker id="lks-ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{_BERRY}"/></marker></defs>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">press in the middle of each side</text><text x="140" y="192" {_T12} text-anchor="middle">with a fingernail: it puffs into a star</text>')
    return _svg12(s, label)


LKS_STEPS = [(1, "1. Cut a strip", "Cut a strip of paper about 25 to 30 times as long as it is wide. A 1 cm wide strip about 28 cm long makes a classic 1.5 cm star."),
             (2, "2. Tie a loose knot", "Near one end, loop the short end round and through to make a simple knot. Keep the short end about 2 cm long."),
             (3, "3. Flatten into a pentagon", "Ease the knot tight and press it flat so it makes a neat five-sided shape with no gaps at the corners. Tuck the short end in."),
             (4, "4. Wrap the strip round", "Fold the long end along the next edge of the pentagon, then the next, going round and round. Follow the shape; don't crease hard."),
             (5, "5. Tuck the end in", "When the strip is too short to wrap again, trim it if needed and tuck the end under the layer beside it."),
             (6, "6. Puff the star", "Hold the pentagon by two corners and press the middle of one side in with a fingernail. Turn and repeat on all five sides.")]

# width (cm), our length range (cm), approximate finished star (cm)
LKS_SIZES = [(0.6, "Mini, scrapbook strips"), (0.8, "Small"), (1.0, "Classic jar star"), (1.25, "Pre-cut star strips"), (1.5, "Medium"), (2.0, "Tree ornament"), (2.5, "Big star (tape strips)")]


def _lks_row(w, n):
    lo, hi, st = w * 25, w * 30, w * 1.5
    i = lambda c: c / 2.54
    return (f'<tr><td><strong>{e(n)}</strong></td><td>{w:g} cm<br><span class="muted">{i(w):.2f} in</span></td><td>{lo:.0f} to {hi:.0f} cm<br><span class="muted">{i(lo):.1f} to {i(hi):.1f} in</span></td>'
            f'<td>about {st:.1f} cm<br><span class="muted">{i(st):.2f} in</span></td><td>{int(21 // w)} / {int(21.59 // w)}</td></tr>')


lks_rows = "".join(_lks_row(w, n) for w, n in LKS_SIZES)

lks = top("How to make lucky stars (origami paper stars), step by step", "Tiny puffy paper stars from one strip of paper: tie, wrap, tuck and puff. The strip calculator sizes the strips for your paper and star, counts strips per sheet, sheets and jar fill, and prints ready-to-cut coloured strips.", "How to make lucky stars") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to make a lucky star, <strong>cut a strip of paper about 1 cm wide and 25 to 30 cm long</strong> (3/8 in by 10 to 12 in). <strong>Tie a loose knot</strong> near one end and press it flat into a <strong>pentagon</strong>, tucking the short end in. <strong>Wrap the long end round the pentagon</strong>, edge after edge, until a little is left, and <strong>tuck the end under</strong> a layer. Then <strong>press the middle of each of the five sides</strong> with a fingernail so it puffs into a star. The star comes out about <strong>1.5 times as wide as the strip</strong>: a 1 cm strip makes a star of about 1.5 cm.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Lucky star strip calculator and printable strips</h3>
<div class="row2"><div class="field"><label for="lks-p">Paper</label><select id="lks-p"><option value="letter" selected>US Letter (8.5 x 11 in)</option><option value="a4">A4 (21 x 29.7 cm)</option><option value="a3">A3 (29.7 x 42 cm)</option><option value="mag">Magazine page (about 21 x 27 cm)</option><option value="sq">Origami square (15 x 15 cm)</option><option value="m">My own paper size</option></select></div>
<div class="field" id="lks-own" hidden><label for="lks-cl">Long side x short side (cm)</label><div class="row2"><input type="number" id="lks-cl" value="30" min="5" max="120" step="0.5" inputmode="decimal" aria-label="Paper long side in cm"><input type="number" id="lks-cs" value="20" min="2" max="90" step="0.5" inputmode="decimal" aria-label="Paper short side in cm"></div></div></div>
<div class="row2"><div class="field"><label for="lks-w">Strip width</label><select id="lks-w"><option value="0.6">6 mm (1/4 in): mini stars</option><option value="0.8">8 mm (5/16 in)</option><option value="1" selected>1 cm (3/8 in): classic</option><option value="1.25">1.25 cm (1/2 in)</option><option value="1.5">1.5 cm (5/8 in)</option><option value="2">2 cm (3/4 in): ornament</option><option value="2.5">2.5 cm (1 in): big star</option></select></div>
<div class="field"><label for="lks-n">How many stars?</label><input type="number" id="lks-n" value="100" min="1" max="5000" step="1" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="lks-j">Fill a jar? (optional)</label><select id="lks-j"><option value="0">No jar</option><option value="118">Small 4 oz jar (120 ml)</option><option value="237">Half-pint mason jar (8 oz, 240 ml)</option><option value="473" selected>Pint mason jar (16 oz, 470 ml)</option><option value="946">Quart mason jar (32 oz, 950 ml)</option></select></div>
<div class="field"><label for="lks-c">Colours for the printable strips</label><select id="lks-c"><option value="rb" selected>Rainbow</option><option value="xm">Christmas (red, green, gold)</option><option value="pa">Pastel</option><option value="wn">Winter (blues and silver)</option><option value="gd">Gold and cream</option></select></div></div>
<div class="row2"><div class="field"><label for="lks-d">Strip pattern</label><select id="lks-d"><option value="p" selected>Plain</option><option value="d">Tiny dots</option><option value="s">Little stars</option></select></div>
<div class="field"><label for="lks-u">Show sizes in</label><select id="lks-u"><option value="cm" selected>Centimetres (with inches)</option><option value="in">Inches (with cm)</option></select></div></div>
</div><div class="result" aria-live="polite" id="lks-out"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to make a lucky star, step by step</h2>
<div class="gq-figs">{_cards27(_lks_svg, LKS_STEPS)}</div>
<p>Your first two or three stars will be a bit lopsided; by the tenth you'll have the feel of it. Most people find the knot the fiddliest part, and the wrapping goes quickly once you see that the strip always lies along the next edge of the pentagon.</p>
<h2 id="sizes">Lucky star strip size chart</h2>
<p>The width of the strip sets the size of the star; the length sets how many times it wraps round and so how thick and firm it is. Strips 25 to 30 times as long as they are wide make a plump, sturdy star. Shorter strips still work (down to about 13 times the width) but give a flatter star; if a strip is too long, just tear off the extra before you tuck the end.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Star</th><th>Strip width</th><th>Strip length</th><th>Finished star</th><th>Strips across A4 / Letter</th></tr></thead><tbody>{lks_rows}</tbody></table></div>
<p>Star sizes are about 1.5 times the strip width and vary a little with how hard you puff. "Strips across" is how many strips you get cutting across the short side of the sheet (21 cm for A4, 21.6 cm for Letter), each strip running the full long side.</p>
<h2>Which paper works best?</h2>
<ul><li><strong>Printer paper</strong> (75 to 90 gsm, 20 to 24 lb) is the best all-rounder. Print our coloured strips above, or use pastel copy paper.</li>
<li><strong>Pre-cut lucky star strips</strong> are sold in packs of hundreds, usually about 1.25 cm wide, often with a pattern on one side and a pearly or glittery finish. Easiest if you want lots of stars quickly.</li>
<li><strong>Magazine pages, old maps, sheet music and wrapping paper</strong> give a lovely scrappy mix and suit <a href="{href("junk-journal-ephemera-ideas.html")}">junk journal ephemera</a> jars. Very thin paper tears when you puff, so use the heavier pages.</li>
<li><strong>Origami paper</strong> works but 15 cm squares only give 15 cm strips, so use narrow 6 mm strips or tape two together.</li>
<li><strong>Avoid card stock</strong> (it cracks at the corners) and tissue paper (too soft to hold the puff).</li></ul>
<p>Cut strips with a paper trimmer or a craft knife and ruler: scissors make wavy edges, and a wavy strip won't wrap neatly. A strip with a pattern on one side only should be tied with the pattern facing out.</p>
<h2>Why won't my star puff? Common problems</h2>
<ul><li><strong>The pentagon is uneven.</strong> The knot wasn't pulled snug and flat. Ease it gently: if it's too tight the paper creases, too loose and there are gaps at the corners. All five edges should be the same length.</li>
<li><strong>The strip won't follow the edges.</strong> You're folding across the pentagon instead of along the next edge. Lay the strip flat along the edge it naturally reaches, turn, and repeat.</li>
<li><strong>The star is flat and soft.</strong> The strip was too short or the wraps were creased hard. Use a longer strip and keep the folds soft, especially at the corners, so there is air inside to push out.</li>
<li><strong>The sides cave in too far.</strong> Press only the middle of each side, gently, with the edge of a nail. If you push too hard, ease it back out from the corners.</li>
<li><strong>The end keeps popping out.</strong> Trim the last bit to a point and slide it deeper under the layer beside it.</li></ul>
<h2 id="ideas">What to do with lucky stars</h2>
<ul><li><strong>A star jar.</strong> The classic: fill a jar for a friend, one star for every day of the year (365 stars) or one for every reason you love them. Write a tiny message on each strip before you fold it, and it becomes a jar of hidden notes.</li>
<li><strong>Christmas tree and garland.</strong> Make 2 cm stars in gold, red and white, thread them on a needle and cotton through two corners, and drape them on the tree or across a window. A star on top of each gift tag looks lovely too (see our <a href="{href("junk-journal-tags.html")}">tag guide</a>).</li>
<li><strong>Advent and countdown jars.</strong> Fold 24 stars, each with a little task or treat inside; pick one a day. More ideas on our <a href="{href("advent-calendar-ideas.html")}">advent calendar ideas</a> page.</li>
<li><strong>Cards, journals and scrapbooks.</strong> Glue a few flattened stars to a <a href="{href("card-making.html")}">handmade card</a> or a <a href="{href("junk-journal-page-ideas.html")}">journal spread</a>, or fill a vellum <a href="{href("junk-journal-pockets.html")}">pocket</a> with them.</li>
<li><strong>Kids' crafts.</strong> Children from about 7 or 8 can usually manage wider (1.5 to 2 cm) strips. For younger ones, try the easier makes in our <a href="{href("christmas-crafts-for-kids.html")}">Christmas crafts for kids</a>.</li></ul>
<h2>Lucky stars, wishing stars and origami stars</h2>
<p>They're all the same little folded star. It's often called a lucky star or wishing star, and the custom of folding a jar of them as a gift is popular across East Asia and in craft circles everywhere. It is made from one strip, so it isn't origami in the strict one-square sense, but it's usually filed under origami and is one of the easiest "origami stars" to learn. For more paper folding, see our <a href="{href("origami.html")}">origami for beginners</a> page, or cut a window full of <a href="{href("how-to-make-paper-snowflakes.html")}">paper snowflakes</a> from free templates.</p>
<h2>Making stars to sell</h2>
<p>Star jars sell as gifts, wedding favours and party decor, but they take time: count each star at 1 to 2 minutes once you're practised. A pint jar holds a couple of hundred 1.5 cm stars by our estimate, which is several hours of folding before the jar, paper and postage. Work out a fair price for your time with <a href="{href("how-to-price-crochet-items.html")}">how to price handmade items</a> (the method works for any craft) and check the fees with the <a href="{href("etsy-fee-calculator.html")}">Etsy fee calculator</a>.</p>
<p class="note">Steps, calculator, printable strips and drawings are our own. Method and strip proportions checked against PlanetJune, Origami Resource Center, origami.me, HGTV, Red Ted Art and Instructables lucky star tutorials (5 Dec 2026): stars are about 1.5 times the strip width, and strips are usually 25 to 30 times as long as wide. Jar counts and folding times are our estimates; count how many of your stars fill a quarter cup and multiply for your own jar.</p>
</div></div></section>'''
lks_faq = [
    ("What size paper do you need for lucky stars?", "A strip about 25 to 30 times as long as it is wide. The classic size is 1 cm wide and about 25 to 30 cm long (3/8 in by 10 to 12 in), which makes a star of about 1.5 cm. One strip cut along the long side of an A4 or Letter sheet is the right length for 1 cm stars."),
    ("How big is a lucky star compared with the strip?", "About 1.5 times the strip width. A 6 mm strip makes a star of about 9 mm, a 1 cm strip about 1.5 cm and a 2 cm strip about 3 cm."),
    ("How many lucky stars can I make from one sheet of paper?", "Cut along the long side, an A4 or Letter sheet gives about 21 strips 1 cm wide, so 21 classic stars. With 6 mm strips you get about 35 strips, each long enough for one or two mini stars."),
    ("How many lucky stars fill a jar?", "Roughly 150 to 250 stars of about 1.5 cm fill a pint (16 oz) mason jar, by our estimate; a quart jar holds about twice that. It depends on the star size and how plump they are, so count how many fill a quarter cup and multiply."),
    ("Why won't my lucky star puff up?", "Usually the strip was too short, the folds were creased too hard, or the pentagon was uneven. Use a longer strip, keep the wrapping folds soft and press only the middle of each side with a fingernail."),
    ("What is the meaning of a lucky star jar?", "A jar of folded paper stars is a traditional gift of good wishes. Some people fold 365, one for each day of the year, and many write a small wish or message on each strip before folding it."),
    ("How long does it take to fold a lucky star?", "A beginner takes about 2 to 3 minutes per star; with practice most people fold one in about a minute. A jar of 200 stars is a few evenings of folding."),
]
SHOP_FOR["how-to-make-lucky-stars.html"] = ["december-days-journal-kit", "christmas-gift-tags", "kids-christmas-activity-pack", "winter-cottage-junk-journal-kit"]
page("how-to-make-lucky-stars.html", "How to Make Lucky Stars (Origami Paper Stars) Step by Step",
     "How to make lucky stars from paper strips: knot, wrap, tuck and puff, drawn step by step, with a free strip size calculator, jar counts and printable strips.",
     lks, lks_faq, "How to make lucky stars", app_name="Lucky star strip calculator")
