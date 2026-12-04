# ---------------- 4 Dec 2026 run 44: FREE CROCHET BOW PATTERN (writer for any size: mini, hair clip, gift, tree, topper; bow garland counter) ----------------
# Executed from build.py after plan42.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27 from plan27).
# Quality rules (DEMAND.md 30 Nov): the run's only NEW page; the rest links into it (gift planner quick-gift table, Christmas tree garland
# section, Christmas crafts to sell, home Fresh today, footer guides).
# Demand: AD1 'how to crochet a bow easy free pattern' (SERP 4 Dec: Ravelry Easy Bow (Naztazia), Quick and Easy Bow, Dylan Claire Bow,
# Easy Bow 3 + 4, Easiest Little Bow, Simple Bow Ribbon, Bows; Gathered 'how to crochet a bow and make a bow tie'; Daisy Cottage Designs
# Easy Peasy Bow; The Craftaholic Witch easiest bow; FaveCrafts + AllFreeCrochet how-to; Naztazia x2) and 'crochet bow garland christmas tree
# bows' (SERP 4 Dec: Ravelry Christmas Garland with Bows + Christmas Bow Garland + Perfect Festive Bows; LoveCrafts Frances Powell garland x3;
# Make: crocheted bow garland; The Works free crochet bow; Livingetc 'bow garland is this festive season's must-have, why not DIY it').
# Bows are the 2025-26 'coquette' trend and the season's tree decoration. Every result is one bow in one size; none sizes the bow for its use
# (clip, gift, tree, topper), writes it for any yarn, or counts bows and yarn for a garland.
# Construction: the standard easy bow: a rectangle in rows (or a ring for a puffy bow), pinched in the middle with a wrapped yarn tail,
# a small crocheted centre band, optional tails folded into a V. Sizes, gauges (mid-firm within the Craft Yarn Council ranges),
# yarn and time are our estimates. JS in assets/app.js (cbw-*).

_BW43, _BW43B = "#c43d4b", "#e58a93"

CBW_SIZES = [("mini", "Mini bow (ornaments, garland, gift tags)", 2.5, 1.25, 0), ("hair", "Hair clip bow", 4, 2, 0),
             ("gift", "Gift topper bow", 5, 2.5, 4), ("tree", "Christmas tree or wreath bow with tails", 6, 3, 8),
             ("topper", "Big tree topper bow", 10, 5, 18), ("tie", "Bow tie (no tails)", 4.5, 2.25, 0)]
cbw_opts = "".join(f'<option value="{k}" data-w="{w:g}" data-h="{h:g}" data-t="{t:g}"{" selected" if k == "tree" else ""}>{e(n)}: {w:g} x {h:g} in</option>' for k, n, w, h, t in CBW_SIZES) + '<option value="m">My own size</option>'


def _cbw_row(k, n, w, h, t):
    spi = 15 / 4  # worsted sc, our mid-firm gauge
    W, R = int(w * spi + 0.5), int(h * spi + 0.5)
    area = w * h + ((2 * t + 1) * 0.45 * h if t else 0) + 0.3 * h * (0.9 * h + 0.3 + (0.2 if t else 0))
    yd = area * 0.8 + 0.3 + h * 0.15
    return (f'<tr><td><strong>{e(n)}</strong></td><td>{w:g} x {h:g} in<br><span class="muted">{round(w * 2.54, 1):g} x {round(h * 2.54, 1):g} cm</span></td>'
            f'<td>{"none" if not t else f"{t:g} in"}</td><td>ch {W + 1}, {R} rows</td><td>{max(2, round(yd * 0.85))} to {max(3, round(yd * 1.2))} yd</td></tr>')


cbw_rows = "".join(_cbw_row(*x) for x in CBW_SIZES)


def _cbw_bow(Y, Y2, tails=True, sc=1.0, dx=0, dy=0):
    t = (f'<path d="M132 108 L104 176 L118 170 L124 182 L138 112 Z" fill="{Y2}" stroke="{_INK}" stroke-width="1.8"/>'
         f'<path d="M148 108 L176 176 L162 170 L156 182 L142 112 Z" fill="{Y2}" stroke="{_INK}" stroke-width="1.8"/>') if tails else ""
    loops = (f'<path d="M140 96 C116 70 72 58 66 78 C60 98 66 122 72 136 C82 140 118 120 140 104 Z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             f'<path d="M140 96 C164 70 208 58 214 78 C220 98 214 122 208 136 C198 140 162 120 140 104 Z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M{86 + i * 12} {78 + i * 3} q6 22 0 44" fill="none" stroke="{Y2}" stroke-width="1.6"/>' for i in range(4))
             + "".join(f'<path d="M{194 - i * 12} {78 + i * 3} q-6 22 0 44" fill="none" stroke="{Y2}" stroke-width="1.6"/>' for i in range(4)))
    knot = f'<rect x="128" y="86" width="24" height="30" rx="6" fill="{Y}" stroke="{_INK}" stroke-width="2"/><path d="M132 92 h16 M132 100 h16 M132 108 h16" stroke="{Y2}" stroke-width="1.6"/>'
    return f'<g transform="translate({dx} {dy}) scale({sc})">{t}{loops}{knot}</g>'


def _cbw_svg(step, label):
    Y, Y2 = _BW43, _BW43B
    if step == 1:
        s = (f'<rect x="50" y="60" width="180" height="70" rx="3" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M52 {70 + i * 10} h176" stroke="{Y2}" stroke-width="1.6"/>' for i in range(6))
             + f'<text x="140" y="156" {_T12} text-anchor="middle">rows of single crochet:</text><text x="140" y="174" {_T12} text-anchor="middle">a rectangle as wide as the bow</text>')
    elif step == 2:
        s = (f'<rect x="60" y="56" width="160" height="70" rx="34" fill="none" stroke="{Y}" stroke-width="14"/>'
             f'<path d="M140 48 v16 M140 118 v16" stroke="{_GOLD}" stroke-width="3" stroke-dasharray="4 3"/>'
             f'<text x="140" y="160" {_T12} text-anchor="middle">puffy bow: twice as long, ends</text><text x="140" y="178" {_T12} text-anchor="middle">sewn into a ring, seam at the back</text>')
    elif step == 3:
        s = (f'<path d="M50 60 L126 82 L126 108 L50 130 Z M230 60 L154 82 L154 108 L230 130 Z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             f'<path d="M126 82 L154 82 L154 108 L126 108 Z" fill="{Y2}" stroke="{_INK}" stroke-width="1.5"/>'
             + "".join(f'<path d="M{128 + i * 4} 78 v34" stroke="{_GOLD}" stroke-width="2.4"/>' for i in range(7))
             + f'<text x="140" y="156" {_T12} text-anchor="middle">pleat the middle, wrap the</text><text x="140" y="174" {_T12} text-anchor="middle">yarn tail tightly 6 to 8 times</text>')
    elif step == 4:
        s = (f'<rect x="120" y="40" width="40" height="110" rx="4" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M122 {50 + i * 10} h36" stroke="{Y2}" stroke-width="1.6"/>' for i in range(10))
             + f'<text x="140" y="174" {_T12} text-anchor="middle">a short band for the centre</text>')
    elif step == 5:
        s = (f'<path d="M70 50 L130 50 L130 64 L70 64 Z" fill="{Y}" stroke="{_INK}" stroke-width="2"/><path d="M150 50 L210 50 L210 64 L150 64 Z" fill="{Y}" stroke="{_INK}" stroke-width="2"/>'
             f'<path d="M140 80 L104 160 L118 154 L124 166 L146 86 Z M140 80 L176 160 L162 154 L156 166 L134 86 Z" fill="{Y2}" stroke="{_INK}" stroke-width="1.8"/>'
             f'<text x="140" y="190" {_T12} text-anchor="middle">tails: one strip folded into a V</text>')
    else:
        s = _cbw_bow(Y, Y2) + f'<text x="140" y="194" {_T12} text-anchor="middle">band wrapped round, sewn at the back</text>'
    return _svg12(s, label)


def _cbw_hero():
    return _svg12(_cbw_bow(_BW43, _BW43B, True, 0.62, -6, 6) + _cbw_bow(_TEAL, "#5fb3ad", False, 0.42, 120, 20) + _cbw_bow(_GOLD, "#f0c36a", True, 0.36, 150, 110),
                  "Three crocheted bows of our own drawing: a large red bow with long tails, a teal bow without tails and a small gold bow")


CBW_STEPS = [(1, "1. Crochet a rectangle", "Chain the width of the bow, then work rows of single crochet until the piece is as tall as the bow. Leave a long tail when you fasten off."),
             (2, "2. Or make a ring for a puffy bow", "For a fuller bow, make the rectangle twice as long and sew the two short ends together. Flatten the ring with the seam in the middle of the back."),
             (3, "3. Pinch the middle", "Fold the centre into two or three small pleats like a fan, then wrap the long tail tightly round the middle 6 to 8 times and knot it at the back."),
             (4, "4. Make the centre band", "Crochet a narrow strip a few stitches wide. It covers the wrapped yarn and gives the bow its knot."),
             (5, "5. Add tails (optional)", "Crochet one long strip, fold it into a V and put it behind the bow. Tree, wreath and gift bows look best with tails."),
             (6, "6. Wrap and sew", "Wrap the band round the middle (and the tails), sew its ends together at the back and weave in the ends. Slide a clip, ribbon or garland chain through the band.")]

cbw = top("Free crochet bow pattern (any size)", "An easy crochet bow in four steps: a rectangle, a pinch, a centre band and optional tails. Pick what the bow is for and your yarn, and the writer gives every row in US or UK terms, from a mini garland bow to a big tree topper, with the yarn and time.", "Crochet bow pattern") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to crochet an easy bow, <strong>chain the width of the bow</strong> plus 1 and work <strong>rows of single crochet</strong> until the rectangle is half as tall as it is wide (in worsted yarn: chain 16 and work 8 rows for a 4 x 2 in hair bow). <strong>Pleat the middle and wrap the yarn tail</strong> tightly round it, then cover the wrap with a <strong>small crocheted band</strong> sewn at the back. Add a folded strip for tails if you like. A hair bow takes about <strong>7 to 10 yards</strong> of worsted and 30 to 40 minutes.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Crochet bow pattern writer</h3>
<div class="row2"><div class="field"><label for="cbw-z">What is the bow for?</label><select id="cbw-z">{cbw_opts}</select></div>
<div class="field" id="cbw-own" hidden><label for="cbw-w">Finished width x height (in)</label><div class="row2"><input type="number" id="cbw-w" value="5" min="1.5" max="16" step="0.25" inputmode="decimal" aria-label="Bow width in inches"><input type="number" id="cbw-h" value="2.5" min="0.75" max="8" step="0.25" inputmode="decimal" aria-label="Bow height in inches"></div></div></div>
<div class="row2"><div class="field"><label for="cbw-s">Style</label><select id="cbw-s"><option value="flat" selected>Flat bow (one layer, quickest)</option><option value="loop">Puffy bow (a ring, two layers)</option></select></div>
<div class="field"><label for="cbw-tl">Tails</label><select id="cbw-tl"><option value="auto" selected>As usual for this bow</option><option value="none">No tails</option><option value="short">Short tails</option><option value="long">Long tails</option></select></div></div>
<div class="row2"><div class="field"><label for="cbw-y">Yarn</label><select id="cbw-y"><option value="1">Fingering / sock (1): tiny bows</option><option value="3">DK / light (3)</option><option value="4" selected>Worsted / aran (4)</option><option value="5">Chunky / bulky (5)</option><option value="6">Super bulky or velvet (6): big bows</option></select></div>
<div class="field"><label for="cbw-st">Stitch</label><select id="cbw-st"><option value="sc" selected>Single crochet (firm, holds its shape)</option><option value="hdc">Half double crochet (quicker, softer)</option></select></div></div>
<div class="row2"><div class="field"><label for="cbw-n">How many bows?</label><input type="number" id="cbw-n" value="1" min="1" max="200" step="1" inputmode="numeric"></div>
<div class="field"><label for="cbw-t">Terms</label><select id="cbw-t"><option value="us" selected>US terms</option><option value="uk">UK terms</option></select></div></div>
<div class="field"><label for="cbw-g">Your swatch: stitches per 4 in (optional)</label><input type="number" id="cbw-g" placeholder="leave blank for a typical gauge" min="5" max="40" step="0.5" inputmode="decimal"></div>
</div><div class="result" aria-live="polite" id="cbw-out" data-rc="{href("row-counter.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_cbw_hero()}<figcaption><strong>Three bows, one pattern.</strong> Our own drawing: a tree bow with tails, a plain bow for a hair clip and a mini bow for a garland. Only the size and the tails change.</figcaption></div></figure></div>
<h2>How to crochet a bow, step by step</h2>
<div class="gq-figs">{_cards27(_cbw_svg, CBW_STEPS)}</div>
<h2>What you need</h2>
<ul><li><strong>Yarn:</strong> any smooth yarn works. Worsted acrylic or cotton holds a crisp shape for hair bows and gift toppers. For the soft, glossy look of this year's tree bows, use a velvet or chenille yarn (usually super bulky). Fingering or DK makes tiny, neat bows for ornaments and cards.</li>
<li><strong>Hook:</strong> the size on the yarn label, or half a size smaller for a firmer bow: about 2.75 mm for fingering, 4 mm for DK, 5 mm for worsted, 6.5 mm for chunky and 8 to 9 mm for super bulky or velvet.</li>
<li><strong>Also:</strong> a tapestry needle, scissors, and whatever the bow goes on: a hair clip or bobby pin, a gift ribbon, a pipe cleaner or florist wire to tie it to a tree branch.</li></ul>
<p>New to crochet? A bow only uses the chain and <a href="{href("basic-crochet-stitches.html")}">single crochet</a>, worked back and forth in rows, so it is one of the best first projects. If the rectangle comes out a slightly different size, that's fine: our <a href="{href("foundation-chain-calculator.html")}">foundation chain calculator</a> explains how to match a width to your stitches.</p>
<h2 id="sizes">Crochet bow sizes</h2>
<p>The writer starts from these sizes. A bow looks balanced when it is about twice as wide as it is tall. Tails hang below the knot, folded into a V, and are measured from the knot down.</p>
<div class="tbl"><table class="mt"><thead><tr><th>Bow</th><th>Finished size</th><th>Tails</th><th>Worsted sc</th><th>Yarn each (worsted)</th></tr></thead><tbody>{cbw_rows}</tbody></table></div>
<p>Stitch counts assume 15 single crochet per 4 in (5 mm hook, worsted), a mid-firm gauge inside the Craft Yarn Council's range for medium yarn. Yarn amounts include the centre band, the tails and the tail you wrap with, and are our estimates; add 10% if your tension is loose.</p>
<h2 id="garland">How to make a crochet bow garland</h2>
<p>Bow garlands and trees dotted with bows are this season's big decorating look, and a crocheted version costs a fraction of a bought one. Make mini or small bows (2.5 to 4 in wide work well on a 6 to 7 ft tree), then crochet a long chain in the same or a contrast colour. Thread the chain through the centre band at the back of each bow, so the bows can slide to even spacing, and leave about 20 in of plain chain at each end to tie the garland on. As a rough guide for a tree, plan on <strong>3 garland lengths of the tree's height</strong> to wrap it loosely; for a mantel, the shelf length plus a drop at each end.</p>
<div class="sheet" style="margin:14px 0"><h3 style="margin-top:0">Bow garland counter</h3>
<div class="row2"><div class="field"><label for="cbg-l">Garland length (ft)</label><input type="number" id="cbg-l" value="6" min="1" max="60" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="cbg-s">Gap between bows (in)</label><input type="number" id="cbg-s" value="4" min="0" max="24" step="0.5" inputmode="decimal"></div></div>
<p class="muted" style="margin:6px 0 0">Uses the bow size and yarn chosen in the writer above.</p>
<div class="result" aria-live="polite" id="cbg-out"></div></div>
<p>You can tie bows straight onto branches instead: sew a 6 in length of yarn or a pipe cleaner to the back of each band and twist it round a branch. A big <strong>tree topper bow</strong> needs stiffer fabric: work it in single crochet with a hook one size smaller, and slip a length of florist wire inside each tail so it can be shaped.</p>
<h2>More ways to use a crochet bow</h2>
<ul><li><strong>Hair bows and clips:</strong> slide an alligator clip or barrette through the centre band before you sew it closed. For babies, sew the bow to a soft <a href="{href("crochet-headband-pattern.html")}">crochet headband</a> instead of a clip.</li>
<li><strong>Gift toppers:</strong> make the bow with tails and tie it on with the gift ribbon through the band. It becomes a second little present, and pairs well with <a href="{href("crochet-christmas-ornament-pattern.html")}">crochet ornaments</a> as tree decorations after Christmas.</li>
<li><strong>Stockings, wreaths and hats:</strong> sew a bow to the cuff of a <a href="{href("how-to-crochet-a-christmas-stocking.html")}">crochet stocking</a>, the bottom of a <a href="{href("crochet-wreath-pattern.html")}">crochet wreath</a> or the side of a <a href="{href("how-to-crochet-a-hat.html")}">hat</a>.</li>
<li><strong>Bow ties:</strong> pick the bow tie size, skip the tails and sew the band to a strip of elastic or a pin back. Popular for children's party outfits and pets' collars (supervise pets with anything they could chew).</li>
<li><strong>Coquette decor:</strong> pastel bows on bookmarks, phone straps, cushions and gift wrap. A <a href="{href("crochet-bookmark-pattern.html")}">crochet bookmark</a> with a bow at the top is a quick stocking filler.</li></ul>
<h2>Tips for a neat bow</h2>
<ul><li><strong>Make it crisp:</strong> work one size smaller than the label hook, and block the finished bow flat with a little spray starch (see <a href="{href("how-to-block-knitting-crochet.html")}">how to block crochet</a>). Velvet yarn should not be ironed.</li>
<li><strong>Even pleats:</strong> fold the middle into three equal folds (an M shape) before wrapping, so the two loops look the same.</li>
<li><strong>Tidy edges:</strong> work into the back of the chain on the first row for a clean bottom edge, or add a round of single crochet or slip stitch all round the rectangle before you pinch it.</li>
<li><strong>Many bows at once:</strong> make all the rectangles first, then all the bands, then put them together. Use a <a href="{href("row-counter.html")}">row counter</a> so every bow is the same height.</li></ul>
<h2>Selling crochet bows</h2>
<p>Bows are cheap in yarn and fast, which makes them good craft fair fillers and Etsy add-ons: hair clip sets, gift topper packs, garland kits and matching bows for <a href="{href("how-to-crochet-a-scrunchie.html")}">scrunchies</a>. Price them for your time, not only the yarn, with <a href="{href("how-to-price-crochet-items.html")}">how to price crochet items</a>, and see more quick sellers in <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>. Hair accessories for babies and young children need sewn-on (not glued) parts and clear age warnings; check the rules where you sell.</p>
<p class="note">Pattern, writer and drawings are our own. The construction (a rectangle or ring pinched in the middle, wrapped, and covered with a centre band; tails from a folded strip) is the standard easy bow, checked against free bow patterns and tutorials from Gathered, AllFreeCrochet, FaveCrafts, Daisy Cottage Designs, The Craftaholic Witch and Naztazia, and bow garland patterns on LoveCrafts, Ravelry and Make: (4 Dec 2026). Hook and gauge ranges follow the Craft Yarn Council yarn weight standards. Sizes, yarn amounts and times are our estimates.</p>
</div></div></section>'''
cbw_faq = [
    ("How do you crochet a bow for beginners?", "Chain the width you want plus one, work rows of single crochet until the piece is half as tall as it is wide, then pinch the middle into small pleats and wrap the yarn tail tightly round it. Cover the wrap with a small crocheted band sewn at the back. Only chain and single crochet are needed."),
    ("How many chains for a crochet bow?", "In worsted yarn at about 15 single crochet per 4 in, chain 10 for a 2.5 in mini bow, 16 for a 4 in hair bow, 20 for a 5 in gift bow and 24 for a 6 in tree bow. The writer works it out for any yarn and size."),
    ("How much yarn does a crochet bow take?", "A 4 x 2 in hair bow takes about 7 to 10 yards of worsted yarn, a 6 x 3 in tree bow with 8 in tails about 30 to 45 yards (the tails use half of it), and a big 10 in topper with long tails about 100 to 140 yards, by our estimates. Puffy two-layer bows take about twice as much for the bow itself."),
    ("What yarn is best for crochet bows?", "Smooth worsted acrylic or cotton for crisp hair bows and gift toppers, velvet or chenille for soft, glossy tree and garland bows, and fingering or DK for tiny bows on ornaments and cards."),
    ("How do I make a crochet bow stiff?", "Crochet it tightly with a hook a size smaller than the label, then spray it with starch and let it dry flat. For tree toppers, slip florist wire inside the tails. Fabric stiffener works too but makes the bow hard."),
    ("How many bows do I need for a Christmas tree?", "For a 6 to 7 ft tree, about 15 to 25 small bows tied to branches, or 2 to 3 garlands of bows wrapped round. Use the bow garland counter on this page for the count and the yarn."),
    ("How do you attach a crochet bow to a hair clip?", "Slide the clip's top bar through the centre band at the back of the bow before you sew the band closed, or sew it on with a few stitches through the band. For babies, sew the bow to a soft headband instead."),
]
SHOP_FOR["crochet-bow-pattern.html"] = ["crochet-knitting-pricing-calculator", "christmas-gift-tags", "2027-crochet-knitting-planner", "christmas-gift-planner-budget"]
page("crochet-bow-pattern.html", "Free Crochet Bow Pattern: Any Size, Easy (with Garland)",
     "Free easy crochet bow pattern with a writer for any size: mini garland bows, hair clip bows, gift toppers and tree bows with tails, plus a bow garland counter.",
     cbw, cbw_faq, "Crochet bow pattern", app_name="Crochet bow pattern writer")
