# ---------------- 30 Nov 2026 run 38: COLORING PAGES FOR KIDS (page printer, 16 own designs, 3 levels, word tracing) ----------------
# Executed from build.py after plan37.py (shares page(), top(), href(), e(), SHOP_FOR, _seg37).
# Indexing-first rule (DEMAND.md 29 Nov): this is the run's only NEW page; the rest of the run improves existing pages
# (granny square Christmas tree ornament H2 on /crochet-christmas-ornament-pattern, kids links on the mandala and Christmas coloring pages).
# Demand: R19 / R2 / X2 / E3 daily radar ('coloring pages' autocomplete #1 'coloring pages for kids'; we had a mandala generator and a
# Christmas set only). SERP 30 Nov 'coloring pages for kids printable free easy': Easy Drawing Guides x7 (easy, simple, printable,
# educational, outlines sets of 28-63 sheets), I Heart Crafty Things, Motherly cute coloring pages, AOL 25 printable pages, Highlights
# activity pages, Template.net; 'animal coloring pages for preschoolers tracing' SERP: many 'color and trace' worksheet PDFs.
# None lets you pick the level of detail per age, add a name or a word to trace, or print a themed set as one coloring book.
# All 16 drawings are our own, drawn by code (JS in assets/app.js, kcp-*). Paper weights are common printer paper/card weights.

KCP_LIST = ["cat", "puppy", "bunny", "owl", "teddy bear", "dinosaur", "fish", "turtle", "butterfly", "car", "rocket", "sailboat", "house", "flower", "rainbow", "sun"]

kcp = top("Free printable coloring pages for kids (16 designs, toddler to age 10)", "Sixteen free coloring pages for kids you can print right now: animals, a dinosaur, a rocket, a car, a rainbow and more. Pick how detailed each page is for your child's age, add a word to trace or their name, then print one page or a whole coloring book.", "Coloring pages for kids") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> pick a picture below, then choose <strong>Toddler</strong> (ages 2 to 4: thick lines and a few big shapes), <strong>Kids</strong> (ages 4 to 7: more parts to colour) or <strong>Older kids</strong> (ages 7 to 10: small details and patterns). Turn on <strong>Trace the word</strong> for preschool handwriting practice, add a name or message in bubble letters, and press <strong>Print</strong>. Ordinary printer paper is fine for crayons and coloured pencils; use thin card for markers or paint. All 16 pages are free for home and classroom use.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet" id="kcp-form">
<h3 style="margin-top:0">Kids coloring page printer</h3>
{_seg37("kcp-grp", "Show", [("all", "All 16"), ("a", "Animals"), ("g", "Things that go"), ("n", "Nature and home")])}
<span class="label">Picture</span>
<div class="xcp-gal" id="kcp-gal" role="group" aria-label="Choose a picture"></div>
<div class="row2"><div class="field"><label for="kcp-lv">Detail</label><select id="kcp-lv"><option value="1" selected>Toddler: thick lines, big shapes (ages 2 to 4)</option><option value="2">Kids: more to colour (ages 4 to 7)</option><option value="3">Older kids: small details (ages 7 to 10)</option></select></div>
<div class="field"><label for="kcp-tr">Word to trace</label><select id="kcp-tr"><option value="none">No tracing</option><option value="up" selected>Trace the word in CAPITALS</option><option value="low">Trace the word in lowercase</option></select></div></div>
<div class="row2"><div class="field"><label for="kcp-msg">Name or message in bubble letters (optional)</label><input type="text" id="kcp-msg" maxlength="24" value="" placeholder="e.g. Maya, or Happy Birthday" autocomplete="off"></div>
<div class="field"><label for="kcp-bg">Background</label><select id="kcp-bg"><option value="none" selected>Plain</option><option value="frame">Frame border</option><option value="stars">Stars</option><option value="dots">Bubbles</option></select></div></div>
<div class="row2"><div class="field"><span class="label" id="kcp-paper-l">Paper</span><div class="seg" role="group" aria-labelledby="kcp-paper-l" id="kcp-paper"><button type="button" data-v="letter" aria-pressed="true">US Letter</button><button type="button" data-v="a4" aria-pressed="false">A4</button></div></div>
<div class="field"><label class="chk" style="margin-top:28px"><input type="checkbox" id="kcp-nm"> Add a "colored by" name line</label></div></div>
<div class="btns"><button type="button" class="btn" id="kcp-print">Print this page</button> <button type="button" class="btn ghost" id="kcp-all">Print all 16 (coloring book)</button></div>
<p class="sub" id="kcp-sum"></p>
</div><div class="result" aria-live="polite"><h2>Preview</h2><div id="kcp-out" class="xcp-paper"></div></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>The 16 coloring pages for kids</h2>
<p>Animals: {", ".join(KCP_LIST[:9])}. Things that go: {", ".join(KCP_LIST[9:12])}. Nature and home: {", ".join(KCP_LIST[12:])}. Every picture comes in three levels of detail, so a toddler and an older brother or sister can colour the same page side by side. Use the <strong>Show</strong> buttons to print just the animals, or just the vehicles, as a themed coloring book.</p>
<h2>Which level for which age?</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Level</th><th>Good for</th><th>What's on the page</th></tr></thead><tbody>
<tr><td>Toddler</td><td>About 2 to 4 years</td><td>Thick outlines and a few big spaces. Easy to stay (mostly) inside with chunky crayons or a fat marker.</td></tr>
<tr><td>Kids</td><td>About 4 to 7 years</td><td>Adds spots, stripes, collars, windows and wheels to colour in different colours.</td></tr>
<tr><td>Older kids</td><td>About 7 to 10 years</td><td>Thinner lines, small details and a little scene (stars, clouds, grass, a ball of yarn for the cat) for slower, careful colouring.</td></tr>
</tbody></table></div>
<p>Ages are only a guide: a careful 4-year-old may love the Kids level, and a tired 8-year-old may want the big simple shapes. Let them choose.</p>
<h2>Trace the word: coloring and handwriting together</h2>
<p>Turn on <strong>Trace the word</strong> and the picture's name (CAT, DOG, SUN...) prints under it in dotted letters on handwriting lines: a solid top line, a dashed middle line and a baseline. Children trace the dots with a pencil, then colour the picture. Capitals are usually easier to start with; switch to lowercase once they're ready for it. Short words like cat, sun, owl, car and dog are the easiest first words.</p>
<h2>What paper to print kids' coloring pages on</h2>
<ul><li><strong>Crayons and coloured pencils:</strong> ordinary printer paper (20 lb / 75 to 80 gsm) is fine.</li>
<li><strong>Felt tips and washable markers:</strong> can soak through thin paper, so use heavier paper or thin card (about 65 lb cover / 170 gsm), or put a scrap sheet underneath.</li>
<li><strong>Paint or dot markers:</strong> print on card so the page doesn't wrinkle, and use the Toddler level: big spaces suit big brushes and dot markers.</li>
<li><strong>Print at actual size:</strong> pick US Letter or A4 to match your paper and set the printer to 100% or "Actual size". Black lines on white print fine in draft or eco mode.</li></ul>
<h2>Ideas for using them</h2>
<ul><li><strong>A home-made coloring book:</strong> print a set, add a card cover with your child's name in bubble letters and staple down the left side.</li>
<li><strong>Busy bag for travel or restaurants:</strong> 4 or 5 pages, a few crayons and a clipboard keep little ones happy while you wait.</li>
<li><strong>Classroom or party:</strong> tick the "colored by" line so every child can sign their page, and type the class name or "Happy Birthday" as the message.</li>
<li><strong>Cards for grandparents:</strong> colour a page, cut out the picture and glue it to folded card.</li>
<li><strong>It's December:</strong> for trees, snowmen and gingerbread, print our <a href="{href("christmas-coloring-pages.html")}">Christmas coloring pages</a>, and see <a href="{href("christmas-crafts-for-kids.html")}">Christmas crafts for kids</a> for easy makes sorted by age.</li></ul>
<h2>Colouring tips for little ones</h2>
<ul><li><strong>Chunky, triangular crayons</strong> are easier for toddlers to hold than thin ones, and they snap less.</li>
<li><strong>Offer a few colours, not the whole box.</strong> Three or four crayons is less overwhelming for 2 to 3 year olds.</li>
<li><strong>Tape the page to the table</strong> so it doesn't slide around while they colour.</li>
<li><strong>Talk about the picture:</strong> "What colour is your cat? How many wheels does the car have?" turns colouring into a little lesson in colours, counting and words.</li>
<li><strong>Older kids</strong> can try colouring light to dark, leaving a white patch for a shiny eye, or giving every spot on the dinosaur a different colour.</li></ul>
<p>Want something more grown-up? Our <a href="{href("coloring-pages.html")}">mandala coloring page generator</a> makes a new pattern every time, which older kids and adults enjoy. Making a coloring book to sell? See our free <a href="{href("seller-tools.html")}">seller tools</a> and the <a href="{href("kdp-royalty-calculator.html")}">KDP royalty calculator</a>.</p>
<p class="note">All 16 designs, the patterns and the wording are our own, drawn by code on this page (30 Nov 2026). Free to print for your family, classroom, nursery, church group or party; please don't sell the pages themselves. Ages are a rough guide. Paper weights are common printer paper and card weights; check your printer's manual for the heaviest card it takes.</p>
</div></div></section>'''
kcp_faq = [
    ("Are these coloring pages for kids free?", "Yes. Print as many as you like for home, a classroom, nursery or party. Please don't sell the pages themselves."),
    ("What are the best coloring pages for toddlers?", "Pages with thick outlines and a few big shapes. Choose the Toddler level: the sun, fish, car, owl and rainbow have the biggest spaces for chunky crayons."),
    ("What age are coloring pages for?", "Simple, bold pages suit ages 2 to 4, pages with more parts suit 4 to 7, and pages with small details suit about 7 to 10. Every design here comes in all three levels."),
    ("Can I print a whole coloring book?", "Yes. Press the 'Print all' button to print every picture in the group you're showing (all 16, or just the animals, vehicles or nature pages), each on its own sheet. Choose 'Save as PDF' in the print window to keep a copy."),
    ("Do the coloring pages have tracing words?", "Yes. Turn on 'Trace the word' and the picture's name prints under it in dotted letters on handwriting lines, in capitals or lowercase, for preschool writing practice."),
    ("Can I add my child's name?", "Yes. Type up to 24 characters and it prints in bubble letters at the top of the page so it can be coloured in too. Tick the 'colored by' line for a space to sign."),
    ("What paper is best for kids' coloring pages?", "Ordinary printer paper is fine for crayons and coloured pencils. For markers, dot markers or paint, print on thin card (about 65 lb cover or 170 gsm) so the colour doesn't soak through."),
]
SHOP_FOR["coloring-pages-for-kids.html"] = ["kids-christmas-activity-pack", "family-advent-activity-calendar", "kids-valentine-cards-classroom", "letter-from-santa-kit"]
page("coloring-pages-for-kids.html", "Free Printable Coloring Pages for Kids (16 Easy Designs)",
     "16 free printable coloring pages for kids: animals, dinosaur, rocket, car, rainbow and more, for toddlers to age 10, with words to trace and their name.",
     kcp, kcp_faq, "Coloring pages for kids", app_name="Kids coloring page printer")
