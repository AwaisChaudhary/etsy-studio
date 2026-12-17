# 17 Dec 2026 RECOVERY run 22: new blocks for /crochet-knitting-gift-planner (GP22_*) and /christmas-crafts-to-sell (CS22_*).
# Executed from build.py before the gift planner body (shares e(), href()). All drawings are our own SVG.
# Sources (read 17 Dec 2026): blocking/drying: Elizabeth Smith Knits "Top 10 tips for wet blocking" (garment about 24 h with a fan),
# Purl Soho "How to block your knitting" (towel roll; thick knits can take a long time). Washing by fibre: LoveCrafts "How to wash
# your knitting", Yarn.com hand-knit care. Children's products: CPSC small batch page. Selling after Christmas: eRank post-holiday
# guide (Dec 2026), Insight Agent January guide. Card fee: NerdWallet Square fees (Mar 2026).
_N, _G, _B, _T, _C = "#1f2a44", "#e39a14", "#b8326a", "#2f8f8a", "#fbf8f1"
def _tx(x, y, t, s=13, a="middle", f=_N, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

# hours -> what fits (crochet, knitting); sums use the page's own times
GP22_FITS = [(0.5, "a scrunchie or a bookmark", "a few rows of something bigger"),
             (2, "a set of 4 coasters, or 2 small ornaments", "a dishcloth, or 2 bookmarks"),
             (5, "a chunky beanie and a set of coasters", "a chunky beanie and a bookmark"),
             (8, "a chunky beanie, an ear warmer and a set of coasters", "a chunky beanie, an ear warmer and a bookmark"),
             (15, "a worsted hat and a chunky cowl", "a worsted scarf, or a hat and a chunky cowl"),
             (30, "a throw blanket and a chunky beanie", "2 worsted hats, a chunky beanie and an ear warmer"),
             (60, "even a throw, a sweater and a hat", "a throw blanket and a hat")]
def gp22_fit(h):
    r = GP22_FITS[0][1]
    for x, c, k in GP22_FITS:
        if h >= x: r = c
    return r
GP22_ROWS = "".join(f'<tr><td><strong>{"Half an hour" if h < 1 else f"{h} hours"}</strong></td><td>{e(c[0].upper() + c[1:])}</td><td>{e(k[0].upper() + k[1:])}</td></tr>' for h, c, k in GP22_FITS)

GP22_PLAN = [("8 to 10 days", "15 to 17 Dec", "One worsted hat, a chunky cowl or a pair of mitts", "Last sensible start for anything over 8 hours"),
             ("5 to 7 days", "18 to 20 Dec", "Chunky beanie, ear warmer, a small toy", "Switch to bulky or super bulky yarn now"),
             ("3 to 4 days", "21 to 22 Dec", "Set of 4 coasters, dishcloths, a mug cozy", "Last safe days to wet block: allow 1 to 2 days to dry"),
             ("2 days", "23 Dec", "Ornaments, a gift card holder", "Weave in every end tonight"),
             ("1 day", "24 Dec", "A scrunchie, a bookmark or a bow", "Wrap, and print a card for anything unfinished")]
GP22_PLAN_ROWS = "".join(f'<tr><td><strong>{a}</strong><br><span class="muted">{b}</span></td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in GP22_PLAN)

def _gp22_svg(k):
    if k == 0:  # box with work in progress
        s = (f'<rect x="40" y="80" width="180" height="90" rx="4" fill="{_B}" stroke="{_N}" stroke-width="2.5"/><path d="M40 80 L62 56 H198 L220 80 Z" fill="#f3d3df" stroke="{_N}" stroke-width="2.5"/>'
             f'<path d="M80 82 V46 Q105 38 130 46 V82 Z" fill="{_T}" stroke="{_N}" stroke-width="2"/>' + "".join(f'<path d="M83 {y} h44" stroke="#fff" stroke-width="2" stroke-dasharray="5 3"/>' for y in (54, 62, 70))
             + f'<path d="M70 42 H146" stroke="{_G}" stroke-width="5" stroke-linecap="round"/><circle cx="146" cy="42" r="6" fill="{_G}" stroke="{_N}" stroke-width="1.5"/>'
             f'<circle cx="174" cy="62" r="20" fill="{_G}" stroke="{_N}" stroke-width="2"/><path d="M158 54 Q174 64 190 54 M157 64 Q174 74 191 64 M166 46 Q160 62 168 79" fill="none" stroke="{_N}" stroke-width="1.5"/>'
             f'<rect x="40" y="80" width="180" height="90" rx="4" fill="{_B}" stroke="{_N}" stroke-width="2.5"/><rect x="122" y="80" width="16" height="90" fill="#fff" opacity=".85"/>')
        l = "A gift box with knitting still on the needle and a ball of yarn inside"
    elif k == 1:  # skein with card
        s = (f'<ellipse cx="105" cy="105" rx="68" ry="44" fill="{_T}" stroke="{_N}" stroke-width="2.5"/>' + "".join(f'<path d="M{46 + i * 9} {84 - i * 2} Q{92 + i * 8} {102 + i * 3} {58 + i * 12} {134 + i * 2}" fill="none" stroke="#fff" stroke-width="2" opacity=".7"/>' for i in range(4)) + '<path d="M134 70 Q158 100 136 138 M146 76 Q168 102 148 132" fill="none" stroke="#fff" stroke-width="2" opacity=".7"/>'
             + f'<rect x="82" y="58" width="46" height="94" fill="{_C}" stroke="{_N}" stroke-width="2"/><path d="M128 80 Q150 62 168 78" fill="none" stroke="{_N}" stroke-width="2"/>'
             f'<path d="M160 84 l14 -14 h50 v62 h-64 z" fill="#fff" stroke="{_N}" stroke-width="2.5"/><circle cx="173" cy="83" r="3.5" fill="{_N}"/>' + _tx(194, 102, "this will", 12) + _tx(194, 117, "be a hat", 12))
        l = "A skein of yarn with a tag that says this will be a hat"
    else:  # half now
        s = (f'<path d="M50 60 h46 v66 q0 22 24 22 h14 v22 h-34 q-50 0 -50 -44 z" fill="{_B}" stroke="{_N}" stroke-width="2.5"/><path d="M50 74 h46" stroke="#fff" stroke-width="4" stroke-dasharray="6 4"/>'
             f'<path d="M148 60 h46 v66 q0 22 24 22 h14 v22 h-34 q-50 0 -50 -44 z" fill="none" stroke="{_N}" stroke-width="2.5" stroke-dasharray="7 6"/>' + _tx(73, 48, "now", 14, w="700") + _tx(171, 48, "in January", 14, w="700"))
        l = "One finished sock to give now and a dashed outline of the second, coming in January"
    return f'<svg viewBox="0 0 260 185" role="img" aria-label="{l}">{s}</svg>'

GP22_FIT = f'''<section style="padding-top:0"><div class="wrap"><h2 id="time-left">What can I still make before Christmas?</h2>
<p>Add up the hours you really have, then find the closest row. Each row is one full list, not a choice from every gift.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Hours you have</th><th scope="col">Crochet</th><th scope="col">Knitting</th></tr></thead><tbody>{GP22_ROWS}</tbody></table></div>
<p class="note" style="margin-top:12px">Uses the typical hours in the tables on this page, for a comfortable maker and a simple pattern. Still learning? Add about a quarter.</p>
<h2 id="last-week">What should I make in the last week before Christmas?</h2>
<p>Start the longest gift first and drop to smaller makes as the days go. This plan assumes one to two hours a day.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Days to go</th><th scope="col">Good to start</th><th scope="col">Keep in mind</th></tr></thead><tbody>{GP22_PLAN_ROWS}</tbody></table></div>
<p style="margin-top:16px"><strong>Need it dry fast?</strong> Roll the wet piece in a towel and press hard, then repeat with a dry towel until it's damp, not wet. Lay it flat with a fan pointing at it. Designer Elizabeth Smith gets a garment dry in about 24 hours that way, but thick knits in a cold room take longer. Full steps are in <a href="{href("how-to-block-knitting-crochet.html")}">how to block knitting and crochet</a>.</p>
</div></section>
'''
GP22_CARD = f'''<section style="padding-top:0"><div class="wrap"><h2 id="unfinished">How do I give a gift that isn't finished?</h2>
<p>Wrap it anyway. Most people love seeing a gift being made for them, and a clear "ready by" date keeps it from feeling like an excuse.</p>
<div class="sb-fig"><figure style="margin:0">{_gp22_svg(0)}<figcaption>Box it on the needles, yarn and all</figcaption></figure><figure style="margin:0">{_gp22_svg(1)}<figcaption>Wrap the yarn with a tag</figcaption></figure><figure style="margin:0">{_gp22_svg(2)}<figcaption>Give half now, half later</figcaption></figure></div>
<ul><li><strong>Secure it first.</strong> Put point protectors on the needles, or a stitch marker in the live crochet loop, so nothing unravels in the box.</li>
<li><strong>Let them choose.</strong> If you haven't started, wrap the yarn with two pattern photos and let them pick.</li>
<li><strong>Check the size.</strong> An unfinished hat or sweater can be tried on, so use the day to measure.</li>
<li><strong>Pick a date you can keep.</strong> Add the hours left to the planner above, then add a week.</li></ul>
<h2 id="card">Printable gift card: "still on the hook" note or washing tag</h2>
<p>Fill in the boxes and print. Choose the washing tag for finished gifts, so your hard work survives its first wash.</p></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<div class="field"><label for="gc-kind">Which card?</label><select id="gc-kind"><option value="iou">Still being made (IOU)</option><option value="care">Washing instructions tag</option></select></div>
<div class="row2"><div class="field"><label for="gc-to">To</label><input type="text" id="gc-to" maxlength="30" placeholder="Mum"></div><div class="field"><label for="gc-from">From</label><input type="text" id="gc-from" maxlength="30" placeholder="Sam"></div></div>
<div class="row2"><div class="field"><label for="gc-gift">The gift</label><input type="text" id="gc-gift" maxlength="40" placeholder="cosy hat"></div>
<div class="field" id="gc-when-w"><label for="gc-when">Ready by</label><input type="text" id="gc-when" maxlength="30" placeholder="the end of January"></div>
<div class="field" id="gc-fib-w" hidden><label for="gc-fib">Yarn</label><select id="gc-fib"><option value="wool">Wool, alpaca or mohair (not superwash)</option><option value="sw">Superwash wool</option><option value="acr">Acrylic</option><option value="cot">Cotton</option><option value="mix">Blend or not sure</option></select></div></div>
<p class="sub">Nothing you type is saved or sent.</p>
<div class="toolbar"><button type="button" class="btn gold" id="gc-print">Print this card</button></div></div>
<div class="result" id="gc-out" aria-live="polite"></div></div></section>
<section style="padding-top:0"><div class="wrap"><h3 id="care">What should I write on a washing tag?</h3>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Yarn</th><th scope="col">Wash</th><th scope="col">Dry</th></tr></thead><tbody>
<tr><td><strong>Wool, alpaca, mohair</strong></td><td>Hand wash in lukewarm water. Don't rub or wring: heat plus rubbing felts it for good</td><td>Press in a towel, dry flat</td></tr>
<tr><td><strong>Superwash wool</strong></td><td>Machine wash at 30 °C (cool) on a delicate cycle, or by hand</td><td>Dry flat</td></tr>
<tr><td><strong>Acrylic</strong></td><td>Machine wash cool on a delicate cycle. Never iron it: high heat ruins acrylic</td><td>Dry flat</td></tr>
<tr><td><strong>Cotton</strong></td><td>Machine wash on a delicate cycle</td><td>Pull to shape, dry flat, because wet cotton stretches</td></tr></tbody></table></div>
<p class="note" style="margin-top:12px">The yarn label always wins: follow its wash symbols, and only tumble dry if it says you can. Tuck a few yards of leftover yarn in with the tag for repairs. General care advice from LoveCrafts and Yarn.com; drying advice from Purl Soho and Elizabeth Smith Knits (checked 17 December 2026).</p>
</div></section>
'''

def _cs22_year():
    mo = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    x0, w = 10, 42
    s = "".join(f'<rect x="{x0 + i * w}" y="30" width="{w}" height="176" fill="{"#f3ede2" if i % 2 else _C}"/>' + _tx(x0 + i * w + w / 2, 21, m, 13, w="700") for i, m in enumerate(mo))
    bars = [(0, 2, 40, _T, "Winter makes", "#fff"), (0, 1.5, 72, _B, "Valentine", "#fff"), (1.5, 3.2, 104, _G, "Easter", _N),
            (6, 10.5, 136, "#5b6b94", "Make Christmas stock", "#fff"), (9.8, 11.65, 168, _B, "Christmas", "#fff")]
    for a, b, y, c, t, f in bars:
        s += f'<rect x="{x0 + a * w:.0f}" y="{y}" width="{(b - a) * w:.0f}" height="26" rx="6" fill="{c}"/>' + _tx(round(x0 + (a + b) / 2 * w), y + 17, t, 12, f=f, w="600")
    return f'<svg viewBox="0 0 524 214" role="img" aria-label="A selling year: winter makes in January and February, Valentine\'s until mid February, Easter until early April, make Christmas stock from July to mid November, sell Christmas from late October to mid December" style="max-width:640px;min-width:500px">{s}</svg>'

CS22 = f'''<h2 id="batch">How many should I make?</h2>
<p>Type your free hours into the calculator above and it shows how many of each quick make you'd finish, what the materials cost up front and what the batch would sell for. Two checks before you buy supplies:</p>
<ul><li><strong>Make three, then time the third.</strong> The first one is always slow. The third is close to your real speed.</li>
<li><strong>Batch by step.</strong> Cut everything, then sew everything, then finish everything. You lose less time swapping tools.</li></ul>
<h2 id="late">Can I still sell Christmas crafts in the last week?</h2>
<p>Yes, but change what you sell. Once the post can't promise delivery, these still work:</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What to offer</th><th scope="col">Why it works late</th></tr></thead><tbody>
<tr><td><strong>Local pickup</strong></td><td>No post at all. Agree a place and a cut-off, such as 23 December</td></tr>
<tr><td><strong>A made-to-order voucher</strong></td><td>They give a card on the day and you make the hat in January. Write the size, colour and finish date on it</td></tr>
<tr><td><strong>Digital files</strong></td><td>Your own patterns and printables arrive at once, even on Christmas Eve</td></tr>
<tr><td><strong>Ready-made small sets</strong></td><td>Ornaments, scrunchies and coasters suit last-minute work, school and neighbour gifts</td></tr>
<tr><td><strong>Faster post</strong></td><td>Check the <a href="{href("etsy-shipping-calculator.html")}#christmas">2026 USPS send-by dates</a> and take your making time off them</td></tr></tbody></table></div>
<p style="margin-top:16px">Say it plainly in the listing: "Order by 18 December for pickup" beats a vague promise.</p>
<h2 id="after">What handmade items sell after Christmas?</h2>
<p>Anything that says winter rather than Christmas. Demand for Christmas decor drops fast in January, so move your time to the next reason to buy:</p>
<div class="sb-fig" style="display:block"><div style="overflow-x:auto" tabindex="0" role="group" aria-label="Seller's year chart">{_cs22_year()}</div><p class="sub" style="text-align:center;margin:8px 0 0">A handmade seller's year (a rough guide; Easter moves)</p></div>
<div class="tbl-wrap"><table><thead><tr><th scope="col">When</th><th scope="col">What to make</th><th scope="col">Start with</th></tr></thead><tbody>
<tr><td><strong>January</strong></td><td>Hats, cowls, mitts, mug cozies, self-care sets, planners</td><td><a href="{href("how-to-crochet-a-cowl.html")}">Cowl</a>, <a href="{href("crochet-mittens-pattern.html")}">mittens</a>, <a href="{href("crochet-mug-cozy-pattern.html")}">mug cozy</a></td></tr>
<tr><td><strong>To 14 February</strong></td><td>Hearts, small toys, name hoops, couples' gifts. List in early January</td><td><a href="{href("how-to-crochet-a-heart.html")}">Crochet heart</a>, <a href="{href("free-amigurumi-patterns.html")}">small toys</a></td></tr>
<tr><td><strong>March and April</strong></td><td>Easter basket fillers, spring baby gifts, flowers</td><td><a href="{href("crochet-sheep-pattern.html")}">Crochet sheep</a>, <a href="{href("paper-flowers.html")}">paper flowers</a></td></tr></tbody></table></div>
<h3>What should I do with leftover Christmas stock?</h3>
<ul><li><strong>Re-label what you can.</strong> Snowflakes, snowmen, plaid and plain baubles are winter decor. Take "Christmas" out of the title and tags.</li>
<li><strong>Bundle before you discount.</strong> Four ornaments for the price of three clears stock and keeps your single price intact.</li>
<li><strong>Box the rest.</strong> Yarn and fabric makes keep for a year in a dry, sealed box. Write down what sold out: that's your list for July.</li>
<li><strong>Buy supplies in the sales.</strong> Christmas ribbon, fabric and tags are cheapest in the week after Christmas.</li></ul>
'''
