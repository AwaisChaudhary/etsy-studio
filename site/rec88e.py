# 1 Jan 2027 RECOVERY run 88: improve /junk-journal-ephemera-ideas (exec'd from build.py just before the ephemera page() call).
# Patches ep (page body) and ep_faq in place. Table and wording are ours.
# Sources (read 1 Jan 2027): A Beautiful Space "14 Valentine's junk journaling ideas" (22 Jan 2026, mod. 10 Feb 2026: love letter in a
# kraft or tea-stained envelope with faux stamps and wax seal stickers; candy wrapper collage under vellum; pink monochrome with fabric
# scraps, washi and magazine cut-outs; vintage romance with lace/doilies; playlist page; pocket page; memory spread with date, weather and
# what you ate; sealed letter to open in a year); Archer and Olive "Valentine's Day memory keeping 5 ways" (washi-tape hearts, "things I
# love" list, photo spread). Card fronts, ticket and receipt ideas repeat this page's own lists. Table is our guidance.

_ep88_val = f'''<h2 id="valentines">Valentine's Day ephemera ideas</h2>
<p><strong>Short answer:</strong> save card fronts, sweet wrappers, paper doilies, restaurant receipts and tickets from a date, pressed flowers from a bouquet and any handwritten note. Start an envelope now and make the spread after 14 February, when you have the real pieces.</p>
<div class="tbl-wrap"><table>
<thead><tr><th>What to save</th><th>How to use it</th></tr></thead>
<tbody>
<tr><td>Card fronts and gift tags</td><td>Cut off the picture and glue it in as a flip-up, with the message kept behind it</td></tr>
<tr><td>Sweet and chocolate wrappers</td><td>Flatten, then glue them in a collage and lay vellum or tissue over the top to calm the colours</td></tr>
<tr><td>Paper doilies and lace</td><td>Half a doily behind a photo, or a strip of lace as a tuck spot for tickets</td></tr>
<tr><td>Dinner receipt, cinema or concert tickets</td><td>A "date night" page: note the date, the weather and what you ate (copy the receipt first, it fades)</td></tr>
<tr><td>Petals from a bouquet</td><td>Press for one to two weeks between book pages, then glue flat; single petals press fastest</td></tr>
<tr><td>A love letter or note</td><td>Fold it into a kraft or tea-stained envelope glued to the page, with a faux stamp or wax seal sticker</td></tr>
<tr><td>A playlist or song list</td><td>Write the songs on a tag or a strip of old sheet music and tuck it in a pocket</td></tr>
<tr><td>Red and pink scraps</td><td>Wrapping paper, tissue, ribbon and magazine colours for a one-colour page; punch or cut hearts from the leftovers</td></tr>
</tbody></table></div>
<p>Not a romance page? Friendship, "things I love" and letter-to-future-me spreads use the same pieces. Want a textile touch? Sew on a small heart from our <a href="{href("how-to-crochet-a-heart.html")}">crochet heart pattern</a>.</p>
'''

_ep88_box = ('<section style="padding-top:0"><div class="narrow prose"><div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> '
             'every idea is something we can get for free or from our own recycling. Tag and card sizes follow the standard tag numbers sold by stationery '
             'makers, receipt fading reflects how thermal paper works, and the seasonal lists were compared with established junk journal and memory-keeping '
             'blogs (read 1 January 2027). Amounts of ephemera per journal are our estimates. The checklist, drawings and tables are ours. '
             'Last checked 1 January 2027.</div></div></section>\n')

ep = ep.replace('Updated 23 December 2026. Also on this page: <a href="#themes">ephemera by theme</a>, <a href="#new-year">New Year ephemera</a>',
                'Updated 1 January 2027. Also on this page: <a href="#themes">ephemera by theme</a>, <a href="#new-year">New Year ephemera</a>, <a href="#valentines">Valentine\'s ephemera</a>')
assert ep.count('<h2 id="sizes">') == 1
ep = ep.replace('<h2 id="sizes">', _ep88_val + '<h2 id="sizes">', 1)
ep = ep + _ep88_box
assert ep.count('id="valentines"') == 1 and "Updated 1 January 2027" in ep

ep_faq += [
    ("What can I put in a Valentine's junk journal?", "Card fronts, gift tags, sweet wrappers, paper doilies, dinner receipts and tickets from a date, pressed petals from a bouquet, love notes in a small envelope and red or pink paper scraps. Collect them in one envelope and make the page after the day."),
    ("How long does it take to press flowers for a junk journal?", "About one to two weeks between the pages of a heavy book, with plain paper on each side to catch the moisture. Thin petals and small flowers are ready first; thick blooms like roses press better as single petals."),
]
