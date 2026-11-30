# ---------------- 29 Nov 2026 run 29: CHRISTMAS COLORING PAGES (page printer) + JUNK JOURNAL KIT (merged H2 on the supply checklist) ----------------
# Executed from build.py after plan28.py (shares page(), top(), href(), e(), SHOP_FOR).
# Demand evidence in DEMAND.md (RADAR 29 Nov run 29). Drawings and wording our own. JS in assets/app.js (xcp-*).

# ======== CHRISTMAS COLORING PAGES ========
# Demand: R15/X2/E3 autocomplete 'coloring pages' #5 christmas, #3 printable; SERP 29 Nov 'christmas coloring pages printable free':
# Hallmark Ideas, Mommy Poppins x2, Motherly, Easy Drawing Guides (12 tree sheets), many printable aggregators; 'snowman coloring pages
# printable' SERP: WeAreTeachers, Scary Mommy, ABCmouse, Arty Crafty Kids, Easy Drawing Guides, One Little Project. Peak is now to 25 Dec.
# All 12 designs are our own drawings made by code; paper tips are general printing advice.

XCP_LIST = ["Christmas tree", "Bauble", "Snowman", "Stocking", "Gingerbread man", "Christmas star", "Wreath", "Candy cane", "Present", "Mitten", "Gingerbread house", "Snowflake"]

xcp = top("Free printable Christmas coloring pages (12 designs, kids to adults)", "Twelve free Christmas coloring pages you can print right now: a tree, snowman, stocking, gingerbread man, wreath and more. Pick a design and how detailed you want it, from big simple shapes for toddlers to fine patterns for adults, add your own message, then print one page or the whole set.", "Christmas coloring pages") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> pick a design below, choose <strong>Kids</strong> (thick lines, big spaces), <strong>Older kids</strong> or <strong>Adults</strong> (fine lines and patterns), type a message such as "Merry Christmas" or a name, and press <strong>Print</strong>. Use <strong>Print all 12</strong> for a free Christmas coloring book. Plain printer paper is fine for crayons and coloured pencils; use thin card if you'll colour with markers or paint.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet" id="xcp-form">
<h3 style="margin-top:0">Christmas coloring page printer</h3>
<span class="label">Design</span>
<div class="xcp-gal" id="xcp-gal" role="group" aria-label="Choose a design"></div>
<div class="row2"><div class="field"><label for="xcp-lv">Detail</label><select id="xcp-lv"><option value="1" selected>Kids: big, simple shapes (ages 2 to 5)</option><option value="2">Older kids: more detail (ages 6 to 10)</option><option value="3">Adults and teens: fine lines and patterns</option></select></div>
<div class="field"><label for="xcp-bg">Background</label><select id="xcp-bg"><option value="none">Plain</option><option value="snow" selected>Snowflakes</option><option value="stars">Stars</option><option value="frame">Frame border</option></select></div></div>
<div class="row2"><div class="field"><label for="xcp-msg">Message in bubble letters (optional)</label><input type="text" id="xcp-msg" maxlength="28" value="Merry Christmas" autocomplete="off"></div>
<div class="field"><span class="label" id="xcp-paper-l">Paper</span><div class="seg" role="group" aria-labelledby="xcp-paper-l" id="xcp-paper"><button type="button" data-v="letter" aria-pressed="true">US Letter</button><button type="button" data-v="a4" aria-pressed="false">A4</button></div></div></div>
<label class="chk"><input type="checkbox" id="xcp-nm"> Add a "colored by" name line (nice for class or a gift)</label>
<div class="btns"><button type="button" class="btn" id="xcp-print">Print this page</button> <button type="button" class="btn ghost" id="xcp-all">Print all 12 (coloring book)</button></div>
<p class="sub" id="xcp-sum"></p>
</div><div class="result" aria-live="polite"><h2>Preview</h2><div id="xcp-out" class="xcp-paper"></div></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>The 12 Christmas coloring pages</h2>
<p>{", ".join(XCP_LIST[:-1])} and {XCP_LIST[-1].lower()}. Each one comes in three levels of detail, so siblings of different ages can colour the same picture, and with a plain, snowflake, star or frame background. Your message is drawn as outline letters, so it can be coloured in too.</p>
<h2>Which level for which age?</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Level</th><th>Good for</th><th>What changes</th></tr></thead><tbody>
<tr><td>Kids</td><td>Toddlers and preschoolers, about 2 to 5</td><td>Thick outlines and a few big shapes, easy to stay inside with chunky crayons.</td></tr>
<tr><td>Older kids</td><td>About 6 to 10</td><td>Adds garlands, stripes, stars and hearts to colour in different colours.</td></tr>
<tr><td>Adults and teens</td><td>Grown-ups, teens and patient older kids</td><td>Thin lines, zigzag bands, dots and small snowflakes for slow, relaxing colouring.</td></tr>
</tbody></table></div>
<h2>What paper to print coloring pages on</h2>
<ul><li><strong>Crayons and coloured pencils:</strong> ordinary printer paper (20 lb / 75 to 80 gsm) works well.</li>
<li><strong>Felt tips and markers:</strong> they can bleed through thin paper, so use heavier paper or thin card (around 65 lb cover / 170 gsm), or slip a scrap sheet underneath.</li>
<li><strong>Watercolour or poster paint:</strong> print on card so the page doesn't wrinkle, and keep the paint fairly dry.</li>
<li><strong>Print at actual size.</strong> Pick US Letter or A4 to match your paper, and set the printer to 100% or "Actual size".</li>
<li><strong>Save ink:</strong> the pages are black lines on white, so draft or "eco" mode prints them fine.</li></ul>
<h2>Ways to use them this Christmas</h2>
<ul><li><strong>A home-made coloring book:</strong> print all 12, add a card cover and staple or sew down the fold. Our <a href="{href("junk-journal-signature-calculator.html")}">signature calculator</a> shows where to put the sewing holes.</li>
<li><strong>Christmas Eve box or table activity:</strong> a few pages and a pack of crayons keep kids busy while dinner cooks.</li>
<li><strong>More kids' crafts:</strong> pair the pages with an easy make from our <a href="{href("christmas-crafts-for-kids.html")}">Christmas crafts for kids</a> picker (toddler to age 12, with free templates).</li>
<li><strong>Cards and gift tags:</strong> colour a page, cut out the picture and glue it to folded card. For ready-made tags, try our free <a href="{href("christmas-crafts.html")}">Christmas gift tag maker</a>.</li>
<li><strong>Classroom or party:</strong> turn on the "colored by" line so everyone can sign their page.</li>
<li><strong>Junk journals:</strong> colour the adult version with pencils, tea-stain it and glue it into a winter spread. See <a href="{href("junk-journal-page-ideas.html")}#christmas">Christmas junk journal ideas</a>.</li>
<li><strong>Window snowflakes:</strong> colour the snowflake page, then make real cut paper ones with our <a href="{href("how-to-make-paper-snowflakes.html")}">paper snowflake maker</a>.</li></ul>
<h2>Colouring tips</h2>
<ul><li><strong>Colour light to dark.</strong> Put the palest colour down first and build up; it's easy to darken and hard to lighten.</li>
<li><strong>Leave white for shine.</strong> A small white patch on baubles and buttons makes them look glossy.</li>
<li><strong>Pick three to five colours</strong> for the adult pages (red, green, gold and one accent) so the patterns look planned.</li>
<li><strong>Keep the pencil sharp</strong> for the small spaces in the zigzag bands.</li></ul>
<p>After Christmas, keep the crayons out with our 16 free <a href="{href("coloring-pages-for-kids.html")}">coloring pages for kids</a> (animals, a dinosaur, a rocket and more, each with a word to trace). Want more to colour? Our <a href="{href("coloring-pages.html")}">mandala coloring page generator</a> makes a new pattern every time. Making things to sell at a Christmas fair? See <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>.</p>
<p class="note">All 12 designs, the patterns and the wording are our own, drawn by code on this page. Free to print for your family, classroom, church group or party; please don't sell the pages themselves. Paper weights are common printer paper and card weights; check your printer's manual for the heaviest card it takes.</p>
</div></div></section>'''
xcp_faq = [
    ("Are these Christmas coloring pages free?", "Yes. Print as many as you like for your family, class or party. Please don't sell the pages themselves."),
    ("How do I print the whole set?", "Press 'Print all 12 (coloring book)'. Each design prints on its own page at the detail level, background and message you picked. Choose 'Save as PDF' in the print window to keep a copy."),
    ("Which Christmas coloring pages are best for toddlers?", "Use the Kids level: thick outlines and a few big shapes, like the bauble, star, present or snowman, are easiest for small hands with chunky crayons."),
    ("Do you have Christmas coloring pages for adults?", "Yes. Choose 'Adults and teens' for thin lines, zigzag bands, dots and little snowflakes inside every design, and try the star or frame background."),
    ("What paper is best for printable coloring pages?", "Ordinary printer paper is fine for crayons and coloured pencils. For markers or paint, print on thin card (about 65 lb cover or 170 gsm) so colours don't bleed through."),
    ("Can I add a name or message?", "Yes. Type up to 28 characters, like 'Merry Christmas' or a child's name, and it prints in outline letters to colour in. Tick the 'colored by' line for a space to sign."),
    ("Is there a snowman coloring page?", "Yes, the snowman is one of the 12 designs, along with a mitten and a snowflake that work for winter after Christmas too."),
]
SHOP_FOR["christmas-coloring-pages.html"] = ["kids-christmas-activity-pack", "letter-from-santa-kit", "family-advent-activity-calendar", "christmas-gift-tags"]
page("christmas-coloring-pages.html", "Free Printable Christmas Coloring Pages (12 Designs)",
     "12 free printable Christmas coloring pages: tree, snowman, stocking, gingerbread, wreath and more, simple for kids or detailed for adults. Print one or all.",
     xcp, xcp_faq, "Christmas coloring pages", app_name="Christmas coloring page printer")
