# 29 Dec 2026 RECOVERY run 63: improve /how-to-tea-stain-paper (exec'd from build.py just before its page() call).
# Patches ts (page body) and ts_faq in place. Drawing, tables and wording are ours.
# Sources (read 29 Dec 2026): Jackson's Art blog "How to flatten a buckled watercolour painting" (Julie Caves, 31 Aug 2026,
# upd. 3 Nov 2026: face down on clean paper, light spray or sponge on the back, clean sheet + board + weights overnight; if still
# cockled, iron from the back, checking often so it doesn't scorch); NPS Conserve O Gram 13/2 "How to flatten folded or rolled paper"
# (upd. 2 Jul 2025: damp paper pressed between blotters under glass and 20+ lb of weight, blotters changed after 30 min and 1 h,
# left overnight, repeat until dry; "air-drying will cause the paper to curl"); Splitcoaststampers forum "How do you flatten CS
# that has been wet" (iron while still damp or mist the back, low/medium, no steam, cloth on top); Library of Congress "The
# deterioration and preservation of paper: some essential facts" (moisture + acids break down cellulose; light and oxidation too;
# good paper lasts at 30-40% RH, cool); Canadian Conservation Institute "Basic care - paper documents and newspaper clippings"
# (mod. 14 Nov 2018: dampness promotes mould and pests, light fades inks, anything touching valuable papers should be plain
# white and acid-free, avoid attic/basement/garage).
_N3, _B3, _T3, _G3, _M3 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"


def _t3(x, y, t, s=12, a="start", f=_N3, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _press63_svg():
    s = '<rect width="560" height="330" fill="#fff"/>'
    s += _t3(280, 24, "How to stack a damp sheet to dry flat", 13, "middle", w="700")
    layers = [  # (label, colour, height, note)
        ("Books or a heavy board", "#cfd6e4", 26, "spread the weight evenly"),
        ("Sheet of card or glass", "#eef1f6", 8, "keeps the top flat"),
        ("Plain paper or paper towel", "#ffffff", 6, "soaks up moisture"),
        ("Your tea-stained sheet, just damp", "#dcbf8a", 6, "never dripping"),
        ("Plain paper or paper towel", "#ffffff", 6, "change it after 30 min"),
        ("Flat table or board", "#c9b79a", 14, "hard and level"),
    ]
    y = 50
    for lab, col, h, note in layers:
        s += f'<rect x="40" y="{y}" width="230" height="{h + 12}" rx="3" fill="{col}" stroke="{_M3}" stroke-width="1.2"/>'
        s += _t3(290, y + (h + 12) / 2 - 2, lab, 13, w="700")
        s += _t3(290, y + (h + 12) / 2 + 14, note, 12, f=_M3)
        y += h + 12 + 22
    s += f'<path d="M155 34 V44" stroke="{_B3}" stroke-width="3"/><path d="M147 38 L155 46 L163 38" fill="none" stroke="{_B3}" stroke-width="3"/>'
    return ('<figure class="co-fig"><svg viewBox="0 0 560 330" role="img" aria-label="Layers for pressing tea-stained paper flat, from the bottom: a flat table, '
            'a sheet of plain paper, the just-damp stained sheet, another sheet of plain paper, a piece of card or glass, then books on top.">' + s +
            '</svg><figcaption class="note">Our own drawing. Swap the paper layers for dry ones after about 30 minutes and leave the stack overnight.</figcaption></figure>')


_ts63_flat = f'''<h2 id="flatten">Tea stained paper went wavy? How to flatten it</h2>
<p><strong>Short answer:</strong> make the sheet evenly damp again (mist the back lightly), sandwich it between plain paper, put card or glass and heavy books on top and leave it overnight. If it's still rippled, iron it from the back on a low, dry setting with a cloth or plain paper between the iron and the sheet.</p>
{_press63_svg()}
<p>Paper ripples because the wet fibres swell and then dry unevenly. Pressing works best while the sheet is only damp, so the fibres dry in place under the weight. Paper left to air dry on its own tends to curl, which is why the drying table above says "flattest" for pressing.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Method</th><th scope="col">How</th><th scope="col">Time</th><th scope="col">Best for</th><th scope="col">Watch out for</th></tr></thead><tbody>
<tr><td><strong>Press while damp</strong></td><td>Sandwich as in the drawing, swap the paper layers after about 30 minutes</td><td>Overnight</td><td>Every sheet; the easiest fix</td><td>Pressing a dripping sheet can stick or tear it</td></tr>
<tr><td><strong>Mist and re-press</strong></td><td>Already dry and wavy: lightly mist the back with water, then press</td><td>Overnight, longer for card</td><td>Sheets that dried rippled</td><td>Too much water makes new ripples</td></tr>
<tr><td><strong>Iron from the back</strong></td><td>Low to medium, steam off, cloth or plain paper on top, keep the iron moving</td><td>A minute or two a sheet</td><td>Cardstock and watercolour paper</td><td>Scorching; test a scrap and never iron near printed inkjet</td></tr>
<tr><td><strong>Tape it down first</strong></td><td>Tape the dry sheet's edges to a board with paper tape before staining, cut it off when dry</td><td>Until fully dry</td><td>Big or thin sheets</td><td>Tape can pull up the surface on thin paper</td></tr>
</tbody></table></div>
<p class="note">Times are typical ranges from artists' and crafters' guides and our own tests. If you plan to sew pages into a journal, flatten them before you fold them into signatures; a wavy sheet folds crooked.</p>
'''

_ts63_last = f'''<h2 id="last">Will tea stained paper last? Fading, acid and mould</h2>
<p><strong>Short answer:</strong> inside a closed journal it keeps its colour for years, but tea fades in sunlight, the paper is no longer "acid-free" in any tested sense, and damp stored sheets can grow mould. Use it for the look, and keep precious photos and documents off it.</p>
<ul><li><strong>Fading:</strong> tea isn't a lightfast dye, so a page in a sunny window fades. Light also speeds up the breakdown of paper itself. Keep the journal closed or out of direct sun, and seal a page with matte gel medium if it will be on show.</li>
<li><strong>Acid:</strong> paper breaks down fastest when acid and moisture are both present. Tea is a drink, not an archival treatment, so even if you stained acid-free cardstock, don't count on it staying acid-free. That doesn't matter for most junk journal pages, but it does for heirlooms.</li>
<li><strong>Photos and family papers:</strong> don't stain or glue originals. Scan or copy them, stain the copy, and put the original somewhere safe. Conservators advise that anything touching valuable papers should be plain white and acid-free.</li>
<li><strong>Mould and smells:</strong> damp encourages mould and pests such as silverfish. Only stack or bind sheets when they're dry right through (cool to the touch means still damp), and don't store journals in an attic, basement or garage.</li>
<li><strong>Storage:</strong> a cool, dry room is best. Libraries aim for about 30 to 40% humidity; at home, a shelf in a living space is fine.</li></ul>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Using it for</th><th scope="col">Tea staining OK?</th><th scope="col">Better choice</th></tr></thead><tbody>
<tr><td>Junk journal pages, tags, envelopes</td><td>Yes</td><td>-</td></tr>
<tr><td>Cards, school projects, props, treasure maps</td><td>Yes</td><td>-</td></tr>
<tr><td>Framed art in a sunny room</td><td>It will fade</td><td>Hang it out of direct sun, or use printed aged paper</td></tr>
<tr><td>Behind original family photos</td><td>No</td><td>Acid-free card; stain a printed copy instead</td></tr>
<tr><td>Wedding or baby keepsake album</td><td>Only for decorations, not behind originals</td><td>Acid-free, photo-safe scrapbook paper</td></tr>
</tbody></table></div>
'''

_i = ts.index("<h2>Will tea stained paper fade?</h2>")
_j = ts.index("<p>What next?", _i)
ts = ts[:_i] + _ts63_flat + _ts63_last + ts[_j:]
_e = ts.index("<p>What next?")
ts = ts[:_e] + ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> the recipe, drying and coffee amounts were checked against '
                'craft tutorials from The Graphics Fairy, Hands That Bless, wikiHow and Go Make Something; flattening against Jackson\'s Art "How to flatten a buckled '
                'watercolour painting" and the US National Park Service guide to flattening paper; lasting and storage against the Library of Congress "Deterioration '
                'and preservation of paper" and the Canadian Conservation Institute\'s basic paper care page. Shades, times and batch amounts are our estimates from our '
                'own tests. The drawings, tables and tools are our own. Last checked 29 December 2026.</div>\n') + ts[_e:]
ts = ts.replace("Updated 22 December 2026. Also on this page: ",
                'Updated 29 December 2026. Also on this page: <a href="#flatten">flattening wavy paper</a>, <a href="#last">fading, acid and mould</a>, ', 1)
assert all(x in ts for x in ('id="flatten"', 'id="last"', "Updated 29 December 2026", "Last checked 29 December 2026"))
assert "Will tea stained paper fade?</h2>" not in ts
ts_faq += [
    ("How do you flatten tea stained paper that dried wavy?", "Mist the back lightly with water, sandwich it between plain paper, then press it under card or glass and heavy books overnight. If it's still rippled, iron it from the back on a low, dry setting with a cloth on top."),
    ("Can you iron tea stained paper?", "Yes, on a low to medium setting with the steam off and a cloth or plain paper between the iron and the sheet. Keep the iron moving, test a scrap first and don't iron over inkjet printing."),
    ("Is tea stained paper acid-free?", "Don't count on it. Tea isn't an archival treatment, so treat stained paper as fine for journal pages, cards and projects, but keep original photos and family papers off it and use acid-free card behind them."),
    ("Why did my tea stained paper go mouldy?", "It was stacked or stored before it was dry right through, or kept somewhere damp. Dry every sheet fully, store journals in a cool, dry room and throw away sheets with fuzzy spots."),
]
