# ---------------- 30 Nov 2026 run 32: CROCHET SANTA HAT PATTERN (size writer) ----------------
# Executed from build.py after plan31.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27/_ring27 from plan27,
# HAT_OPTS / YARN_OPTS from plan16, _RED31 from plan31).
# Indexing-first rule (DEMAND.md 29 Nov): this is the run's only NEW page; the rest of the run improves existing pages
# (gauge swatch H2 + ruler drawing on /gauge-converter, candy cane H2 on /crochet-christmas-ornament-pattern).
# Demand: 'crochet santa hat pattern free' (SERP 30 Nov: Oombawka Design crochet Santa hat, Make and Do Crew, Yarnspirations Red Heart Santa hat,
# MJ's Off The Hook Designs, Marie Segares slouchy Santa stocking cap, Crochet 365 Knit Too, Christa Lynn, Ribblr, Ravelry x8; each one or a few
# fixed sizes, no writer for any head or yarn). Hat sizes = Craft Yarn Council head ranges (same table as /hat-size-chart). The cone method
# (start at the tip with 6 stitches and add 6 every few rounds) is standard crochet technique; round heights, yarn and time are our estimates.
# JS in assets/app.js (sh-*).

_WHT32 = "#fbf8f2"


def _hat32(x, y, s=1.0, flop=True):
    """Santa hat: red cone (tip flopped to the right if flop), white band, white pom pom. x,y = band centre bottom."""
    w = 120 * s
    bx, by = x - w / 2, y - 26 * s
    if flop:
        cone = (f'<path d="M{bx + 6 * s:.1f} {by + 2:.1f} C{bx + 14 * s:.1f} {by - 70 * s:.1f} {x + 10 * s:.1f} {by - 110 * s:.1f} {x + 78 * s:.1f} {by - 70 * s:.1f} '
                f'C{x + 64 * s:.1f} {by - 82 * s:.1f} {x + 40 * s:.1f} {by - 66 * s:.1f} {bx + w - 6 * s:.1f} {by + 2:.1f}Z" fill="{_RED31}" stroke="#8f1b28" stroke-width="1.5"/>')
        px, py = x + 80 * s, by - 62 * s
    else:
        cone = f'<path d="M{bx + 6 * s:.1f} {by + 2:.1f} Q{x - 10 * s:.1f} {by - 60 * s:.1f} {x:.1f} {by - 112 * s:.1f} Q{x + 10 * s:.1f} {by - 60 * s:.1f} {bx + w - 6 * s:.1f} {by + 2:.1f}Z" fill="{_RED31}" stroke="#8f1b28" stroke-width="1.5"/>'
        px, py = x, by - 116 * s
    band = f'<rect x="{bx:.1f}" y="{by:.1f}" width="{w:.1f}" height="{26 * s:.1f}" rx="{12 * s:.1f}" fill="{_WHT32}" stroke="#b9b2a4" stroke-width="1.5"/>'
    bumps = "".join(f'<circle cx="{bx + 10 * s + i * (w - 20 * s) / 9:.1f}" cy="{by + 13 * s:.1f}" r="{4 * s:.1f}" fill="none" stroke="#d8d1c3" stroke-width="1.2"/>' for i in range(10))
    pom = (f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{17 * s:.1f}" fill="{_WHT32}" stroke="#b9b2a4" stroke-width="1.5"/>' +
           "".join(f'<path d="M{px:.1f} {py:.1f} l{11 * s * _m27.cos(a):.1f} {11 * s * _m27.sin(a):.1f}" stroke="#d8d1c3" stroke-width="1.2"/>' for a in [i * 0.785 for i in range(8)]))
    return cone + band + bumps + pom


def _sh_svg(step, label):
    if step == 1:
        s = (f'<circle cx="140" cy="88" r="16" fill="none" stroke="{_INK}" stroke-width="3"/>{_ring27(140, 88, 16, 6, _RED31)}'
             f'<text x="140" y="158" {_T12} text-anchor="middle">start at the tip: 6 stitches</text><text x="140" y="176" {_T12} text-anchor="middle">into a magic ring</text>')
    elif step == 2:
        rows = "".join(f'<path d="M{140 - 8 - i * 9} {40 + i * 14} L{140 + 8 + i * 9} {40 + i * 14}" stroke="#8f1b28" stroke-width="1.2"/>' for i in range(1, 9))
        dots = "".join(f'<circle cx="{224}" cy="{40 + i * 14}" r="4" fill="{_GOLD}"/>' for i in (2, 5, 8))
        s = (f'<path d="M140 30 L60 156 L220 156Z" fill="{_RED31}"/>' + rows + dots +
             f'<text x="232" y="100" {_T12}>+6</text><text x="140" y="180" {_T12} text-anchor="middle">add 6 stitches every few rounds: a cone</text>')
    elif step == 3:
        s = (f'<path d="M140 26 L64 146 L216 146Z" fill="{_RED31}"/><path d="M64 160 L216 160" stroke="{_INK}" stroke-width="2"/>'
             f'<path d="M64 154 v12 M216 154 v12" stroke="{_INK}" stroke-width="2"/><path d="M232 26 V146" stroke="{_TEAL}" stroke-width="2" stroke-dasharray="4 3"/>'
             f'<text x="140" y="182" {_T12} text-anchor="middle">check the width around and the length</text>')
    elif step == 4:
        s = (f'<path d="M140 22 L74 128 L206 128Z" fill="{_RED31}"/><rect x="66" y="124" width="148" height="34" rx="12" fill="{_WHT32}" stroke="#b9b2a4" stroke-width="1.5"/>' +
             "".join(f'<circle cx="{78 + i * 14}" cy="141" r="5" fill="none" stroke="#d8d1c3" stroke-width="1.3"/>' for i in range(10)) +
             f'<text x="140" y="182" {_T12} text-anchor="middle">change to white for the brim</text>')
    elif step == 5:
        s = (f'<circle cx="140" cy="86" r="34" fill="{_WHT32}" stroke="#b9b2a4" stroke-width="1.5"/>' +
             "".join(f'<path d="M140 86 l{26 * _m27.cos(a):.1f} {26 * _m27.sin(a):.1f}" stroke="#d8d1c3" stroke-width="1.5"/>' for a in [i * 0.524 for i in range(12)]) +
             f'<text x="140" y="150" {_T12} text-anchor="middle">a white pom pom</text><text x="140" y="168" {_T12} text-anchor="middle">tied on the tip</text>')
    else:
        s = _hat32(132, 178, 1.0, True) + f'<text x="140" y="194" {_T12} text-anchor="middle"></text>'
    return _svg12(s, label)


def _sh_stagger_svg():
    # our own drawing: increases stacked in a line (ridge) vs moved along each time (smooth cone)
    T = 'font-family="Inter,sans-serif" font-size="13" fill="#1f2a44"'
    g = '<rect width="420" height="220" rx="10" fill="#f6f1e6"/>'
    for cx in (110, 310):
        g += f'<path d="M{cx} 24 L{cx - 70} 170 L{cx + 70} 170Z" fill="{_RED31}" stroke="#8f1b28" stroke-width="1.5"/>'
        g += "".join(f'<path d="M{cx - 9 - i * 7.6:.1f} {38 + i * 16} L{cx + 9 + i * 7.6:.1f} {38 + i * 16}" stroke="#8f1b28" stroke-width="1" opacity=".6"/>' for i in range(1, 9))
    # left: increases stacked straight down -> visible line
    g += "".join(f'<circle cx="{110 + 6 + i * 2.5:.1f}" cy="{54 + i * 16}" r="4.5" fill="{_GOLD}" stroke="#1f2a44" stroke-width="1"/>' for i in range(0, 8, 1) if i % 2 == 0)
    g += '<path d="M116 54 L124 150" stroke="#1f2a44" stroke-width="2" stroke-dasharray="4 3"/>'
    # right: increases moved along each time
    for k, i in enumerate(range(0, 8, 2)):
        x = 310 + (-6, 6, 20, 36)[k]
        g += f'<circle cx="{x:.1f}" cy="{54 + i * 16}" r="4.5" fill="{_GOLD}" stroke="#1f2a44" stroke-width="1"/>'
    g += f'<text x="110" y="194" {T} text-anchor="middle">increases stacked:</text><text x="110" y="210" {T} text-anchor="middle">a ridge or corner</text>'
    g += f'<text x="310" y="194" {T} text-anchor="middle">increases moved along:</text><text x="310" y="210" {T} text-anchor="middle">a smooth round cone</text>'
    return _svg12(g, "Two Santa hat cones: on the left the increases sit in a straight line and make a ridge; on the right each increase round starts a stitch or two later, so the cone stays smooth", "0 0 420 220")


SH_STEPS = [(1, "1. Start at the tip", "With red, make a magic ring and work 6 stitches into it. Pull it closed and join. The hat grows from the point down."),
            (2, "2. Grow the cone", "Add 6 stitches on an increase round, then work a few plain rounds, and repeat. Spacing the increases out is what makes a long pointed hat instead of a flat circle."),
            (3, "3. Check the size", "When the writer's last increase is done, the edge should be about the hat width it gives. Keep working plain rounds until the cone is long enough."),
            (4, "4. Add the white brim", "Change to white and work the brim rounds: a plain band, a deeper band to fold up, or a stretchy ribbed one."),
            (5, "5. Make the pom pom", "Wind white yarn round card or a pom pom maker, tie it tightly in the middle, cut the loops and trim it round. Tie it to the tip."),
            (6, "6. Finish it", "Weave in the ends. For a floppy Santa hat, let the tip fall to one side and tack it to the side with a few stitches if you like.")]

SH_SIZES = [("Baby 3-12 months", 17, 15), ("Toddler 1-3 years", 18.5, 16.5), ("Child 3-10 years", 20, 17.5), ("Teen", 21, 18.5), ("Adult average", 22, 19.5), ("Adult large", 23.5, 20.5)]
_LEN32 = {17: 6.5, 18.5: 7, 20: 7.5, 21: 8, 22: 8.5, 23.5: 9}


def _q32(v):
    return f"{round(v * 2) / 2:g}"


sh_rows = "".join(
    f"<tr><td>{n}</td><td>{h} in</td><td>{c} in</td><td>{_q32(_LEN32[h] * 1.35)} in</td><td>{_q32(_LEN32[h] * 1.75)} in</td><td>{max(1.0, round(h * 0.09 * 4) / 4):g} in</td></tr>"
    for n, h, c in SH_SIZES)

sh = top("Free crochet Santa hat pattern (any size)", "A crochet Santa hat is worked from the tip down: a red cone, a white brim and a pom pom. Choose the size, yarn and stitch, and the writer gives every round for your hat, from a tiny tree ornament to a large adult, with the yarn and time it takes, in US or UK terms.", "Crochet Santa hat pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> start at the <strong>tip with 6 stitches in a magic ring</strong> and <strong>add 6 stitches every 2 to 4 rounds</strong> until the cone is about <strong>19.5 in around</strong> (average adult, 22 in head), then work to about 11.5 in long, add a <strong>2 in white brim</strong> and a pom pom. In worsted half double crochet that's roughly 100 to 130 yards of red, 60 to 80 of white and 2.5 to 4 hours (our estimates; the writer below gives every round for any size).</div><p class="note" style="margin-top:8px">Updated 10 December 2026.</p></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet Santa hat pattern writer</h3>
<div class="row2"><div class="field"><label for="sh-z">Size</label><select id="sh-z"><option value="orn">Mini tree ornament (about 3 in wide)</option>{HAT_OPTS}</select></div>
<div class="field"><label for="sh-m">Head around (in), if measuring</label><input type="number" id="sh-m" value="22" min="10" max="26" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="sh-y">Yarn</label><select id="sh-y">{YARN_OPTS}</select></div>
<div class="field"><label for="sh-s">Stitch</label><select id="sh-s"><option value="hdc" selected>Half double crochet (cosy, classic)</option><option value="dc">Double crochet (quickest)</option><option value="sc">Single crochet (dense and warm)</option></select></div></div>
<div class="row2"><div class="field"><label for="sh-f">Shape</label><select id="sh-f"><option value="c" selected>Classic (tip just flops over)</option><option value="f">Long and floppy (tip hangs down)</option></select></div>
<div class="field"><label for="sh-b">Brim</label><select id="sh-b"><option value="p" selected>Plain white band</option><option value="fold">Deep band to fold up</option><option value="rib">Ribbed (stretchy post stitches)</option></select></div></div>
<div class="row2"><div class="field"><label for="sh-n">How many hats</label><input type="number" id="sh-n" value="1" min="1" max="50" step="1" inputmode="numeric"></div>
<div class="field"><label for="sh-t">Terms</label><select id="sh-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
</div><div class="result" aria-live="polite" id="sh-out" data-pom="{href("how-to-make-a-pom-pom.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_svg12(_hat32(86, 182, 0.9, True) + _hat32(216, 182, 0.62, False), "Two finished crochet Santa hats: a floppy hat with the tip hanging to the side and a small classic cone hat")}<figcaption><strong>The finished hats.</strong> Our own drawing: a long floppy Santa hat and a small classic one (the ornament size looks the same, just tiny).</figcaption></div></figure></div>
<h2>How to crochet a Santa hat, step by step</h2>
<div class="gq-figs">{_cards27(_sh_svg, SH_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> red and white in the same weight. Soft acrylic is warm, cheap and washes well. For a fluffy brim, hold a white faux-fur or eyelash yarn together with your white yarn, or use a soft super bulky yarn for the brim only (keep the stitch count the same).</li>
<li><strong>Hook:</strong> the writer suggests one for your yarn: about 5 to 5.5 mm (H-8 to I-9) for worsted.</li>
<li><strong>Also:</strong> a stitch marker for the first stitch of each round, a tape measure, a tapestry needle, and card or a pom pom maker.</li></ul>
<p>New to crochet? Learn the stitches in <a href="{href("basic-crochet-stitches.html")}">basic crochet stitches</a>, the start in <a href="{href("how-to-crochet-magic-ring.html")}">how to make a magic ring</a>, and the colour change in <a href="{href("how-to-change-colors-in-crochet.html")}">how to change colours in crochet</a>.</p>
<h2>Santa hat sizes</h2>
<p>Length is measured from the tip to the bottom of the brim, along the side. A Santa hat is the same width around as a beanie but much longer, so the tip can flop over.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Size</th><th>Head</th><th>Hat around</th><th>Classic length</th><th>Floppy length</th><th>Brim</th></tr></thead><tbody>{sh_rows}</tbody></table></div>
<p>Head sizes follow the Craft Yarn Council ranges, as on our <a href="{href("hat-size-chart.html")}">hat size chart</a>; the hat is made about 11% smaller around than the head so it stays on. Lengths and brim depths are our own suggestions. A mini ornament hat is about 6 in around and 4 in long.</p>
<h2>Why spacing the increases matters</h2>
<p>A flat circle adds 6 stitches every round in single crochet. A Santa hat adds the same 6 stitches but only every few rounds, so instead of spreading out flat, the fabric grows down into a long cone. The more plain rounds between increases, the longer and pointier the hat. That's all the writer changes between the classic and floppy shapes. If your cone looks lumpy, move the increases along a little each time (start the repeat with 1 stitch more or less) so they don't stack in a line.</p>
<div class="gq-figs"><figure class="gq-fig"><div>{_sh_stagger_svg()}<figcaption><strong>Stacked or moved along.</strong> Our own drawing: start each increase round a stitch or two later than the last and the cone stays round.</figcaption></div></figure></div>
<h2>Brim ideas</h2>
<ul><li><strong>Plain band:</strong> a few rounds of white in the same stitch. Quick and neat.</li>
<li><strong>Fold-up cuff:</strong> twice as deep, folded up over the red. Warmer round the ears and easy to adjust.</li>
<li><strong>Ribbed:</strong> front and back post double crochet, for a snug, stretchy fit on adults (see the ribbed brim on <a href="{href("how-to-crochet-a-hat.html")}">how to crochet a hat</a>).</li>
<li><strong>Fluffy:</strong> any of these worked with a faux-fur yarn held together with the white. It hides the stitches, so it's very forgiving.</li></ul>
<h2 id="fur">How to crochet a fluffy faux-fur brim</h2>
<p>A fur brim looks the most like a shop Santa hat, but the fluff hides your stitches. These tips make it easier:</p>
<ul><li><strong>Hold it with a plain yarn,</strong> or work the fur yarn on its own only if it's a super bulky fur yarn made for crochet. Change to a hook that suits the fur yarn's label.</li>
<li><strong>Keep the stitch count</strong> of the last red round, so the brim is the same size as the hat. If a super bulky brim feels loose, work 1 stitch decrease every 6 stitches on the first white round.</li>
<li><strong>Feel, don't look:</strong> push the fluff back with your thumb and feel for the top loops. A stitch marker in the first stitch of each round stops you losing your place.</li>
<li><strong>Short brim, few rounds:</strong> 2 to 3 rounds of bulky fur is usually enough. Brush the fluff out of the stitches with your fingers when you're done.</li>
<li><strong>Beginner option:</strong> use a soft super bulky (6) non-fur white yarn instead; it still looks plush and you can see every stitch.</li></ul>
<h2 id="fix">Santa hat problems and fixes</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Problem</th><th>Why</th><th>Fix</th></tr></thead><tbody>
<tr><td>Hat is too big</td><td>Loose tension, or too many increase rounds</td><td>Pull out to the last increase round and stop one increase sooner, or redo it with a hook a size smaller. For a quick fix, weave elastic thread round the inside of the brim.</td></tr>
<tr><td>Hat is too tight</td><td>Tight tension, or stopped increasing too soon</td><td>Add one more increase round (6 more stitches is about 1.5 to 2 in more around in worsted hdc), or use a bigger hook.</td></tr>
<tr><td>Ridge or corners down the cone</td><td>Increases stacked in the same place each time</td><td>Start each increase round a stitch or two later, as in the drawing above.</td></tr>
<tr><td>Edge ruffles or flares</td><td>Too many stitches for the length</td><td>Space the increases out with one more plain round between them.</td></tr>
<tr><td>Tip stands up instead of flopping</td><td>Hat too short or the fabric too stiff</td><td>Choose the floppy shape, use half double or double crochet instead of single, or tack the tip to the side with a few stitches.</td></tr>
<tr><td>Brim rolls or flips</td><td>Brim tighter or looser than the hat</td><td>Keep the same stitch count; for a fold-up cuff, work it in the back loops so it folds neatly.</td></tr>
<tr><td>Pom pom droops or comes off</td><td>Too heavy or tied loosely</td><td>Make a smaller pom pom and tie it on with both tie ends pulled through the tip and knotted inside.</td></tr></tbody></table></div>
<p>Adding a jingle bell to the tip? Skip it on hats for babies and children under 3, since a small bell can come loose and is a choking risk.</p>
<h2>Santa hat ideas</h2>
<ul><li><strong>Tree ornaments:</strong> choose the mini size: each one takes about 30 minutes and a few yards of scraps. Add a chain loop to the pom pom, or pop them on the tree with our <a href="{href("crochet-christmas-ornament-pattern.html")}">crochet baubles</a> and <a href="{href("crochet-snowflake-pattern.html")}">snowflakes</a>.</li>
<li><strong>Family set:</strong> enter the number of hats and the writer adds up the yarn, handy for matching hats for a Christmas photo.</li>
<li><strong>Elf or Grinch hat:</strong> the same pattern in green, with a red or white brim.</li>
<li><strong>Gnome hat:</strong> a long floppy hat is exactly what a <a href="{href("crochet-gnome-pattern.html")}">crochet gnome</a> wears; that pattern sizes a small one for you.</li>
<li><strong>Bottle or jar topper:</strong> a mini hat with a wider brim fits over a wine bottle neck or a jam jar lid as a gift topper.</li></ul>
<h2>How long does a crochet Santa hat take?</h2>
<p>About 2.5 to 4 hours for an adult hat in worsted half double crochet, 2 to 3 for a child and under an hour for a mini ornament, plus about 20 minutes for the pom pom, by our estimates. Double crochet and chunky yarn are quicker. Making several before Christmas? Check they'll be ready in time with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>.</p>
<h2>Selling crochet Santa hats</h2>
<p>Santa hats sell well at December fairs, especially baby and toddler sizes for first-Christmas photos and mini ones as ornament sets of 3. Price your hours and yarn fairly with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>, and see <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a> for more quick sellers. Selling online? Check the <a href="{href("etsy-shipping-calculator.html")}#christmas">Christmas shipping deadlines</a> first.</p>
<p class="note">Pattern, writer and drawings are our own. Hat sizes follow the Craft Yarn Council head ranges (as on our hat size chart). Starting at the tip and adding stitches every few rounds is standard crochet technique for cone hats; checked against free Santa hat patterns from Oombawka Design, Make and Do Crew, Yarnspirations and MJ's Off The Hook Designs (30 Nov 2026). Fur brim and fit fixes checked against Make and Do Crew's crochet Santa hat and AllFreeCrochet's guide to resizing a hat that's too big (10 Dec 2026). Round heights, yarn and time are estimates: tension changes them, so measure as you go.</p>
</div></div></section>'''
sh_faq = [
    ("How do you crochet a Santa hat for beginners?", "Start at the tip with 6 stitches in a magic ring. Add 6 stitches every few rounds so the hat grows into a cone, until it's the right width around (about 19.5 in for an average adult). Work plain rounds until it's long enough, change to white for the brim and add a white pom pom."),
    ("How much yarn do I need for a crochet Santa hat?", "For an adult hat in worsted half double crochet, roughly 100 to 130 yards of red and 60 to 80 yards of white including the pom pom, by our estimates. A long floppy hat takes about a third more red. A mini ornament hat takes about 20 to 30 yards in all."),
    ("How long should a Santa hat be?", "For an average adult, about 11 to 12 in from the tip to the bottom of the brim for a classic hat whose tip just flops over, and about 15 in for a long floppy one. A baby hat is about 9 in, or 11.5 in floppy."),
    ("How many stitches do you start a Santa hat with?", "Usually 6 stitches in a magic ring at the tip. You then add 6 stitches on each increase round, with a few plain rounds in between."),
    ("How long does it take to crochet a Santa hat?", "About 2.5 to 4 hours for an adult hat in worsted half double crochet, 2 to 3 hours for a child's hat and under an hour for a mini ornament hat, by our estimates."),
    ("What size hook for a crochet Santa hat?", "With worsted yarn, about a 5 to 5.5 mm (H-8 to I-9) hook. With chunky yarn, about 6.5 to 8 mm."),
    ("How do you crochet a Santa hat brim with fur yarn?", "Keep the same number of stitches as the last red round, use the hook the fur yarn's label suggests, and feel for the top loops rather than looking for them, with a marker in the first stitch of each round. Two or three rounds of bulky fur yarn make a full brim."),
    ("What do I do if my crochet Santa hat is too big?", "Pull back to the last increase round and stop one increase round sooner, or remake it with a hook one size smaller. For a quick fix, weave elastic thread round the inside of the brim."),
    ("Why does my Santa hat have a ridge down the side?", "The increases are stacked on top of each other. Start each increase round a stitch or two later than the last one so they spread round the cone."),
    ("Can I sell Santa hats made from this pattern?", "Yes, you're welcome to sell hats you make from it. Please don't share or sell the pattern itself as your own."),
]
SHOP_FOR["crochet-santa-hat-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-planner-budget", "christmas-gift-tags", "2027-crochet-knitting-planner"]
page("crochet-santa-hat-pattern.html", "Free Crochet Santa Hat Pattern (Any Size, Baby to Adult)",
     "Free crochet Santa hat pattern for any size, mini ornament to adult: every round, yarn and time, plus a faux-fur brim guide and fixes for fit and shape.",
     sh, sh_faq, "Crochet Santa hat pattern", app_name="Crochet Santa hat pattern writer")
