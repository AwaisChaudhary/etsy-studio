# 23 Dec 2026 RECOVERY run 28: new blocks for /foundation-chain-calculator (FC28_*) and /junk-journal-ephemera-ideas (EP28_*).
# Executed from build.py just before the ephemera page; the FC28 names are used later by the foundation chain page (which defines fc_ch/fc_sts,
# so the chain tables are built by fc28() after those exist). All drawings are our own SVG. Sources (read 23 Dec 2026):
# Lengthwise scarves: Creative Crochet Corner "Crocheting scarves the sideways way" (B. Anderson, 2022: chain = length, marker every 20th chain,
#   a few extra chains, ribbing and scrap stripes look better sideways; average scarf 60-65 in, shorter 50-55, longer 70-80), EasyCrochet
#   "Crochet scarf size chart" (adult 60-75 in long, 6-8 in wide). Chain counts: our maths with the page's typical gauges.
# Hats: head sizes from this site's hat size chart (Craft Yarn Council head circumference ranges; hat 12% smaller than the head; heights per Knit Picks).
# Ephemera: card sizes 3x4 and 4x6 in (CraftDirect "Journaling cards", The Lilypad journal/pocket card listings, which also sell 4x4),
#   shipping tag #5 = 4 3/4 x 2 3/8 in and #8 = 6 1/4 x 3 1/8 in (Staples and Avery tag listings). Pieces per sheet: our maths with a 1/4 in
#   printer margin. Pack planner amounts: our rule of thumb (3 to 5 pieces a spread, as the page already says).

def _fc28svg():
    v = lambda x, y: f'<path d="M{x} {y}l4 6 4-6" fill="none" stroke="#b8326a" stroke-width="2"/>'
    s = ['<figure class="ts-fig fc-fig"><svg viewBox="0 0 420 230" role="img" aria-label="Drawing of three ways to start: a scarf from a short chain, a scarf from a long chain along its length, and a hat from a chain joined into a ring">']
    # panel 1: short chain, rows go up
    s.append('<rect x="30" y="30" width="44" height="140" rx="3" fill="#2f8f8a"/>')
    s.append(''.join(f'<path d="M30 {y}h44" stroke="rgba(255,255,255,.45)" stroke-width="1.4"/>' for y in range(40, 170, 12)))
    s.append(''.join(v(30 + i * 7.5, 172) for i in range(6)))
    s.append('<path d="M92 160V44" stroke="#1f2a44" stroke-width="2" marker-end="url(#fca)"/>')
    s.append('<text x="64" y="200" text-anchor="middle" font-size="12" fill="#1f2a44">Short chain</text><text x="64" y="216" text-anchor="middle" font-size="11" fill="#1f2a44">= scarf width</text>')
    # panel 2: long chain along length
    s.append('<rect x="130" y="112" width="150" height="58" rx="3" fill="#f4a823"/>')
    s.append(''.join(f'<path d="M130 {y}h150" stroke="rgba(31,42,68,.3)" stroke-width="1.4"/>' for y in range(122, 170, 10)))
    s.append(''.join(v(131 + i * 7.4, 172) for i in range(20)))
    s.append('<path d="M296 166V118" stroke="#1f2a44" stroke-width="2" marker-end="url(#fca)"/>')
    s.append('<text x="205" y="200" text-anchor="middle" font-size="12" fill="#1f2a44">Long chain</text><text x="205" y="216" text-anchor="middle" font-size="11" fill="#1f2a44">= scarf length</text>')
    # panel 3: ring for a hat
    s.append('<ellipse cx="365" cy="150" rx="38" ry="14" fill="none" stroke="#b8326a" stroke-width="5" stroke-dasharray="5 3"/>')
    s.append('<path d="M327 150c0-60 14-96 38-100 24 4 38 40 38 100" fill="#2f8f8a" opacity=".9"/><ellipse cx="365" cy="150" rx="38" ry="14" fill="none" stroke="#b8326a" stroke-width="4" stroke-dasharray="5 3"/>')
    s.append('<text x="365" y="200" text-anchor="middle" font-size="12" fill="#1f2a44">Joined ring</text><text x="365" y="216" text-anchor="middle" font-size="11" fill="#1f2a44">= round the head</text>')
    s.append('<defs><marker id="fca" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5 0 10z" fill="#1f2a44"/></marker></defs>')
    s.append('<text x="210" y="18" text-anchor="middle" font-size="12" fill="#1f2a44">The chain sets the side you start along. Rows build away from it.</text>')
    s.append('</svg><figcaption class="note">Our drawing: pink Vs are the foundation chain, the arrow shows which way the rows grow.</figcaption></figure>')
    return "".join(s)


def fc28():
    """Build the foundation chain blocks. Needs fc_ch / fc_sts from build.py."""
    global FC28_LONG, FC28_HAT, FC28_FAQ
    lens = [(54, "Short"), (60, "Average"), (65, "Average to long"), (75, "Long")]
    cols = [("sc", 4, "Worsted sc"), ("hdc", 4, "Worsted hdc"), ("dc", 4, "Worsted dc"), ("dc", 5, "Bulky dc")]
    rows = "".join(f'<tr><td><strong>{L} in</strong> ({round(L * 2.54)} cm)<br><span class="muted">{n}</span></td>' + "".join(f"<td>{fc_ch(L, wn, st)}</td>" for st, wn, _ in cols) + "</tr>" for L, n in lens)
    FC28_LONG = f'''<h2 id="lengthwise">How many chains for a scarf worked lengthwise?</h2>
<p>Worked sideways, the foundation chain runs the whole <strong>length</strong> of the scarf, so it is long: about <strong>{fc_ch(60, 4, "dc")} chains</strong> for a 60 in scarf in worsted double crochet, or {fc_ch(60, 4, "sc")} in single crochet. You then work rows until the scarf is as wide as you want: about 15 rows of worsted double crochet for an 8 in scarf.</p>
{_fc28svg()}
</div><div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Scarf length</th>''' + "".join(f'<th scope="col">{h}</th>' for _, _, h in cols) + f'''</tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:12px">Our maths with the same typical gauges as the calculator above, turning chain included. Lengths from Creative Crochet Corner (average 60 to 65 in, short 50 to 55, long 70 to 80). Pick "Scarf worked lengthwise" in the calculator to use your own gauge.</p></div>
<div class="narrow prose"><p><strong>Why work it sideways?</strong> Ribbing and other ridged stitches run along the scarf, a stripe of each scrap yarn becomes a long stripe end to end (hide the tails in the fringe), and the length is fixed from the start, so you can stop when the yarn runs out. Both long edges come out tidy.</p>
<ul><li><strong>Mark every 20 or 25 chains</strong> and chain 5 to 10 spares; unpick them from the tail after row 1.</li>
<li><strong>Keep the chain loose</strong> or use a hook a size bigger for it. A tight 200-chain edge makes the scarf curve like a banana.</li>
<li><strong>Foundation single crochet</strong> saves counting and working back along a very long chain.</li></ul>'''
    hats = [h for h in D["hats"] if h["id"] in ("newborn", "baby", "toddler", "child", "teen", "adult", "adultl")]
    hrows = ""
    for h in hats:
        ar = h["head"] * 0.88
        hrows += (f'<tr><td><strong>{e(h["name"])}</strong><br><span class="muted">{h["head"]} in head</span></td><td>{('%.1f' % ar).rstrip('0').rstrip('.')} in</td>'
                  f'<td>{fc_sts(ar, 4, "hdc")}</td><td>{fc_sts(ar, 5, "hdc")}</td><td>{fc_ch(h["hn"], 4, "sc")}</td></tr>')
    FC28_HAT = f'''<h2 id="hat">How many chains for a crochet hat?</h2>
<p>For a hat worked bottom-up in joined rounds, chain the stitches that go round the hat, which is about <strong>12% smaller than the head</strong> so it hugs: about <strong>{fc_sts(22 * 0.88, 4, "hdc")} chains</strong> for an average adult in worsted half double crochet. For a hat worked sideways in rows and seamed, the chain is the hat's <strong>height</strong> instead.</p>
</div><div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Size</th><th scope="col">Hat around</th><th scope="col">Joined rounds, worsted hdc</th><th scope="col">Joined rounds, bulky hdc</th><th scope="col">Sideways, worsted sc (chain = height)</th></tr></thead><tbody>{hrows}</tbody></table></div>
<p class="note" style="margin-top:12px">Head sizes, the 12% and hat heights come from our <a href="@@HAT@@">hat size chart</a> (Craft Yarn Council head ranges). Chain counts are our maths at typical gauges: joined rounds have no turning chain, the sideways column includes 1. Swatch to be sure, and check that the chain fits loosely round the head before you join.</p></div>
<div class="narrow prose"><p>Top-down hats start from a magic ring, not a long chain, so there is nothing to count at the bottom; our hat size chart works out the crown increases. Headbands and ear warmers work like the sideways hat: chain the width of the band (about 3 to 4 in), then work rows until it goes round the head less a little stretch, and seam.</p>'''
    FC28_FAQ = [
        ("How many chains for a crochet beanie?", f"For an average adult hat worked bottom-up in joined rounds, about {fc_sts(22 * 0.88, 4, 'hdc')} chains in worsted half double crochet or {fc_sts(22 * 0.88, 5, 'hdc')} in bulky, making the hat about 12% smaller than a 22 in head. Swatch and use your own gauge."),
        ("How many chains for a scarf worked lengthwise?", f"About {fc_ch(60, 4, 'dc')} chains for a 60 in scarf in worsted double crochet, or {fc_ch(60, 4, 'sc')} in single crochet, because the chain runs the whole length. Place a marker every 20 chains and chain a few spares."),
        ("How many chains for a crochet headband or ear warmer?", "Worked sideways, chain the width of the band, about 3 to 4 in (roughly 10 to 13 chains in worsted single crochet plus 1 to turn), then work rows until it fits round the head with a little stretch and seam the ends."),
    ]


# ---------------- EPHEMERA ----------------
def _cards_per_sheet(w, h, pw, ph, m=0.25):
    pw -= 2 * m; ph -= 2 * m
    return max(int(pw // w) * int(ph // h), int(pw // h) * int(ph // w))


_EP28_CARDS = [("Journaling card, small", 3, 4, "The common pocket-card size; one line of writing or a date"),
               ("Journaling card, square", 4, 4, "Squares behind a photo or for a quote"),
               ("Journaling card, large", 4, 6, "A whole tuck-in story or a mini photo mat"),
               ("Tag, like a #5 shipping tag", 2.375, 4.75, "Tuck-ins behind a belly band; punch a hole and add string"),
               ("Tag, like a #8 shipping tag", 3.125, 6.25, "Big tags that stick out above the page"),
               ("Business-card size", 2, 3.5, "Labels, mini cards and tiny journaling spots")]
_frac = {2.375: "2⅜", 4.75: "4¾", 3.125: "3⅛", 6.25: "6¼", 3.5: "3½"}
_ff = lambda x: _frac.get(x, str(int(x)) if x == int(x) else str(x))
_ep28rows = "".join(f'<tr><td><strong>{n}</strong><br><span class="muted">{_ff(w)} × {_ff(h)} in ({round(w * 2.54, 1)} × {round(h * 2.54, 1)} cm)</span></td><td>{u}</td>'
                    f'<td>{_cards_per_sheet(w, h, 8.5, 11)}</td><td>{_cards_per_sheet(w, h, 8.27, 11.69)}</td></tr>' for n, w, h, u in _EP28_CARDS)

EP28_CARDS = f'''<h2 id="sizes">What size should journaling cards and tags be?</h2>
<p>The most common journaling card sizes are <strong>3 × 4 in</strong> and <strong>4 × 6 in</strong>, with 4 × 4 in squares too; tags are often cut to the size of a shipping tag. Six 3 × 4 cards fit on one letter sheet, so a single printout makes a page's worth of tuck-ins.</p>
</div><div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Piece</th><th scope="col">Good for</th><th scope="col">Per letter sheet</th><th scope="col">Per A4 sheet</th></tr></thead><tbody>{_ep28rows}</tbody></table></div>
<p class="note" style="margin-top:12px">Card sizes from CraftDirect and The Lilypad's journaling card listings; tag sizes from Staples and Avery shipping tag listings. Pieces per sheet are our maths with a ¼ in printer margin all round. Making tags by hand? Our <a href="@@TG@@">junk journal tags guide</a> has shapes and templates, and <a href="@@PK@@">junk journal pockets</a> shows pockets to hold them.</p></div>
<div class="narrow prose">'''

EP28_PLAN = '''<h2 id="plan">How much ephemera do I need for a whole journal?</h2>
<p>Plan on <strong>3 to 5 pieces for each two-page spread</strong>, so a 48-page journal (24 spreads) uses roughly 70 to 120 pieces. Put in your journal and style and the planner splits it into backgrounds, focal pieces, small bits and journaling cards.</p>
</div><div class="narrow"><div class="tool"><div class="sheet" id="epp-form">
<div class="row2"><div class="field"><label for="epp-p">Pages to fill</label><input type="number" id="epp-p" value="48" min="2" max="600" step="2" inputmode="numeric"></div>
<div class="field"><label for="epp-s">Style</label><select id="epp-s"><option value="light">Clean, lots of space</option><option value="bal" selected>Balanced</option><option value="full">Full and layered</option><option value="max">Packed, every corner used</option></select></div></div>
<div class="row2"><div class="field"><label for="epp-h">Pieces you already have</label><input type="number" id="epp-h" value="0" min="0" max="5000" step="1" inputmode="numeric"></div>
<div class="field"><label for="epp-c">Card size to print</label><select id="epp-c"><option value="6" selected>3 × 4 in (6 per letter sheet)</option><option value="4">4 × 4 in (4 per sheet)</option><option value="2">4 × 6 in (2 per sheet)</option></select></div></div>
</div><div class="result" aria-live="polite" id="epp-out"></div></div>
<p class="note" style="margin-top:12px">Our rule of thumb, not a standard. Count pages as journal pages (a folded sheet of paper makes 4). The <a href="@@SC@@">signature calculator</a> tells you how many pages your journal has.</p></div>
<div class="narrow prose">'''

EP28_NY = '''<h2 id="new-year">New Year and winter ephemera ideas</h2>
<p>January pages are a fresh start, and the weeks after Christmas leave plenty of paper about. Save these for a winter or "year ahead" spread:</p>
<ul><li><strong>Last year's calendar pages</strong> and diary covers: the date grids make tags, the pictures make backgrounds. A printed <a href="@@CAL@@">2027 calendar</a> month makes a ready-made title page.</li>
<li><strong>New Year's Eve bits:</strong> party hat bands, napkins, invitations, the label from a bottle or a sparkler box (empty and cold).</li>
<li><strong>Your resolutions or word of the year</strong> written on a 3 × 4 card and tucked in a pocket, to reread in December.</li>
<li><strong>Thank-you notes and gift receipts</strong> from Christmas (copy the thermal ones).</li>
<li><strong>Winter food and drink:</strong> hot chocolate and soup sachets, tea wrappers, marmalade and seed catalogue pages that arrive in January.</li>
<li><strong>Paper snowflakes</strong> cut from book pages or tracing paper, and frosty-looking tissue paper.</li>
<li><strong>Sale tags and swing tags</strong> from January sales, with the price crossed out for fun.</li></ul>
<p>Planning the year as well? Our <a href="@@BJ@@">2027 bullet journal setup</a> has the pages, and the ideas here work on both.</p>'''

EP28_FAQ = [
    ("What size are journaling cards?", "Most are 3 × 4 in or 4 × 6 in, with some 4 × 4 in squares. Six 3 × 4 in cards or two 4 × 6 in cards fit on one letter sheet."),
    ("What ephemera can I use for New Year pages?", "Old calendar pages, New Year's Eve party bits and napkins, a card with your resolutions or word of the year, thank-you notes, hot chocolate and tea wrappers, seed catalogue pages and paper snowflakes."),
    ("What size is a #8 tag?", "A #8 shipping tag is 6¼ × 3⅛ in and a #5 is 4¾ × 2⅜ in. Both make good tuck-in tags in a junk journal; cut your own from card at the same size."),
]
