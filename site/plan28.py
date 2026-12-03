# ---------------- 29 Nov 2026 run 28: JUNK JOURNAL STICKERS (sheet maker + sticker book) + 2027 BULLET JOURNAL SETUP (spread printer) ----------------
# Executed from build.py after plan27.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _cards27 from plan27).
# Demand evidence in DEMAND.md (RADAR 29 Nov run 28). Drawings, layouts and wording our own. JS in assets/app.js (stk-*, bj-*).


# ======== JUNK JOURNAL STICKERS + STICKER BOOK ========
# Demand: R13 autocomplete 'junk journal' #6 sticker book, #7 stickers; SERP 29 Nov: Pipsticks junk journal sticker books (Urban Outfitters,
# pipsticks.com), Adams Media 'Junk Journal Stickers' (Books-A-Million, Walmart), Simon & Schuster sticker inspirations, Etsy/Payhip printables.
# How-to facts checked against Avery (printable DIY stickers, planner stickers), HP (print stickers at home), Archer and Olive (DIY journal
# stickers), Once Upon a Cheerio + Moms Who Save (DIY reusable sticker book with wax/parchment pages). Motifs are our own drawings.

def _stk_svg(step, label):
    if step == 1:
        s = (f'<rect x="70" y="24" width="140" height="150" rx="4" fill="#fffaf0" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<circle cx="{98 + (i % 3) * 42}" cy="{56 + (i // 3) * 42}" r="15" fill="{[_BERRY, _TEAL, _GOLD][i % 3]}"/>' for i in range(9))
             + f'<text x="140" y="192" {_T12} text-anchor="middle">print on sticker paper, best quality</text>')
    elif step == 2:
        s = (f'<circle cx="110" cy="96" r="38" fill="#fff" stroke="{_INK}" stroke-width="2" stroke-dasharray="5 4"/><circle cx="110" cy="96" r="30" fill="{_TEAL}"/>'
             f'<path d="M168 70 l46 -30 M168 70 l46 30" stroke="{_INK}" stroke-width="3"/><circle cx="164" cy="70" r="7" fill="none" stroke="{_INK}" stroke-width="3"/><circle cx="164" cy="98" r="7" fill="none" stroke="{_INK}" stroke-width="3"/>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">cut round the white border</text>')
    elif step == 3:
        s = (f'<rect x="60" y="40" width="160" height="110" rx="4" fill="#efe6d2" stroke="{_INK}" stroke-width="2"/>'
             f'<rect x="60" y="40" width="160" height="110" rx="4" fill="#fff" opacity=".55"/><path d="M60 52 H220" stroke="#c9c2b2" stroke-width="1.5"/>'
             f'<rect x="84" y="66" width="44" height="44" rx="6" fill="{_BERRY}"/><circle cx="168" cy="92" r="22" fill="{_GOLD}"/>'
             f'<text x="140" y="176" {_T12} text-anchor="middle">store them on parchment or wax paper</text>')
    else:
        s = (f'<rect x="64" y="30" width="72" height="130" rx="4" fill="#fffaf0" stroke="{_INK}" stroke-width="2"/><rect x="140" y="30" width="72" height="130" rx="4" fill="#fffaf0" stroke="{_INK}" stroke-width="2"/>'
             f'<path d="M138 30 V160" stroke="{_BERRY}" stroke-width="4"/>' + "".join(f'<circle cx="138" cy="{48 + i * 30}" r="4" fill="{_GOLD}"/>' for i in range(4))
             + f'<rect x="78" y="50" width="22" height="22" rx="3" fill="{_TEAL}"/><circle cx="182" cy="70" r="13" fill="{_BERRY}"/><path d="M160 112 h36" stroke="{_TEAL}" stroke-width="8" stroke-linecap="round"/>'
             f'<text x="140" y="188" {_T12} text-anchor="middle">bind the pages into a book</text>')
    return _svg12(s, label)


STK_STEPS = [(1, "1. Print the sheet", "Choose a theme below and print on full-sheet sticker paper at the best quality setting, with the paper type set to match (matte or glossy photo). Let the ink dry for a few minutes."),
             (2, "2. Cut them out", "Cut round each sticker, leaving the thin white border: it hides small wobbles. Small scissors are fine; a craft knife on a cutting mat is quicker for labels and stamps."),
             (3, "3. Keep them on release paper", "Peel stickers you don't use yet onto baking parchment or wax paper. The silicone or wax coating lets them peel off again later."),
             (4, "4. Make it a book", "Fold or punch parchment pages, add a card cover and bind with rings, ribbon or a few stitches. Sort the pages by theme so they're easy to find.")]

STK_THEMES = [("vintage", "Vintage ephemera (stamps, keys, tickets)"), ("botanical", "Botanical (leaves, flowers, mushrooms)"), ("christmas", "Christmas (holly, baubles, trees)"),
              ("celestial", "Celestial (moons, stars, suns)"), ("coquette", "Coquette (bows, hearts, pearls)"), ("winter", "Winter cottage (snowflakes, mittens, mugs)")]

stk = top("Free printable junk journal stickers (and how to make a sticker book)", "Junk journal sticker books are everywhere this season. Make your own: pick a theme, size and your own words, print the sheet on sticker paper or plain paper, then keep them in a home-made sticker book. Every sticker on the sheet is our own drawing, free for your personal journals.", "Junk journal stickers") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> to make junk journal stickers at home, <strong>print a sheet on full-sheet sticker paper</strong> (matte for a vintage look, or glossy for bright colours), let the ink dry, then <strong>cut round each sticker leaving a thin white border</strong>. No sticker paper? Print on plain paper and add a glue stick or double-sided tape. For a <strong>sticker book</strong>, store them on pages of baking parchment or wax paper bound with rings or ribbon, so they peel off again when you need them.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet" id="stk-form">
<h3 style="margin-top:0">Sticker sheet maker</h3>
<div class="row2"><div class="field"><label for="stk-th">Theme</label><select id="stk-th">{"".join(f'<option value="{k}"{" selected" if k == "vintage" else ""}>{e(n)}</option>' for k, n in STK_THEMES)}</select></div>
<div class="field"><label for="stk-sz">Sticker size</label><select id="stk-sz"><option value="1">Small, 1 in (2.5 cm)</option><option value="1.5" selected>Medium, 1.5 in (3.8 cm)</option><option value="2">Large, 2 in (5 cm)</option></select></div></div>
<div class="row2"><div class="field"><label for="stk-bd">Cut border</label><select id="stk-bd"><option value="white" selected>White border with a cut line</option><option value="none">No border (cut on the edge)</option></select></div>
<div class="field"><span class="label" id="stk-paper-l">Paper</span><div class="seg" role="group" aria-labelledby="stk-paper-l" id="stk-paper"><button type="button" data-v="letter" aria-pressed="true">US Letter</button><button type="button" data-v="a4" aria-pressed="false">A4</button></div></div></div>
<div class="field"><label for="stk-w">Word stickers (comma separated, optional)</label><input type="text" id="stk-w" maxlength="120" placeholder="e.g. memories, today, hello, 2027" autocomplete="off"></div>
<div class="btns"><button type="button" class="btn" id="stk-print">Print or save as PDF</button> <button type="button" class="btn ghost" id="stk-shuf">Shuffle</button></div>
<p class="sub" id="stk-sum"></p>
</div><div class="result" aria-live="polite"><h2>Preview</h2><div id="stk-out" class="stk-paper"></div></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to make junk journal stickers, step by step</h2>
<div class="gq-figs">{_cards27(_stk_svg, STK_STEPS)}</div>
<h2>Which paper to print stickers on</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Paper</th><th>Best for</th><th>Good to know</th></tr></thead><tbody>
<tr><td>Matte sticker paper</td><td>Vintage and botanical stickers, writing on them</td><td>Soft, papery look that suits junk journals; takes pen and pencil.</td></tr>
<tr><td>Glossy sticker paper</td><td>Bright Christmas or coquette stickers</td><td>Rich colour, but some ink smudges until dry and pens can skid.</td></tr>
<tr><td>Clear sticker paper</td><td>Words and small motifs over photos or patterned paper</td><td>White doesn't print, so light colours fade into the page.</td></tr>
<tr><td>Kraft sticker paper</td><td>Labels and tags</td><td>Brown base mutes colours for a rustic look.</td></tr>
<tr><td>Plain paper + glue</td><td>No sticker paper to hand</td><td>Print on 80 to 120 gsm paper and use a glue stick or double-sided tape. Free and very junk journal.</td></tr></tbody></table></div>
<p>Check the packet says inkjet or laser to match your printer: the coatings differ. Print a test page on plain paper first to check the size, and set the printer to "Actual size" (100%), not "Fit to page".</p>
<h2>How to make a junk journal sticker book</h2>
<ol><li><strong>Cut the pages.</strong> Cut baking parchment, wax paper or the shiny backing sheets left over from used sticker paper into pages, about 5 x 7 in (13 x 18 cm) or A5. Stickers peel off all three.</li>
<li><strong>Add card.</strong> Glue each release page to a sheet of thin card, or put card between every few pages, so the book doesn't flop.</li>
<li><strong>Make a cover.</strong> Use a cereal box, a vintage book cover or patterned paper over card. Our <a href="{href("how-to-make-a-junk-journal-cover.html")}">junk journal cover guide</a> has a size calculator.</li>
<li><strong>Bind it.</strong> Punch two or three holes and use binder rings or ribbon so you can add pages, or sew a simple pamphlet stitch. The <a href="{href("junk-journal-signature-calculator.html")}">signature calculator</a> spaces the sewing holes.</li>
<li><strong>Sort by theme.</strong> A page each for words, florals, ephemera and seasonal stickers, with a small tab on the edge, makes it quick to find the right one.</li></ol>
<h2>How to use stickers in a junk journal</h2>
<ul><li><strong>Anchor a cluster.</strong> Put three stickers of different sizes in a corner over a scrap of patterned paper: it's the quickest way to make a page look finished.</li>
<li><strong>Seal a pocket or tuck.</strong> A stamp or label sticker over the top of a <a href="{href("junk-journal-pockets.html")}">pocket</a> holds it shut and hides the glue.</li>
<li><strong>Decorate tags.</strong> Add a word sticker to a <a href="{href("junk-journal-tags.html")}">journal tag</a> with a bit of ribbon.</li>
<li><strong>Tea-stain the edges.</strong> For a vintage look, dab cut stickers with cold tea before you peel them. See <a href="{href("how-to-tea-stain-paper.html")}">how to tea stain paper</a>.</li>
<li><strong>Mix with ephemera.</strong> Stickers work best alongside real bits: tickets, receipts and stamps. Our <a href="{href("junk-journal-ephemera-ideas.html")}">62 ephemera ideas</a> list has a checklist.</li></ul>
<h2>Sticker problems</h2>
<ul><li><strong>The ink smudges:</strong> leave glossy sheets to dry longer, or use matte. A layer of clear packing tape or a laminating sheet over the printed sheet makes them water-resistant.</li>
<li><strong>Colours look dull:</strong> choose the photo or glossy paper type in the print settings so the printer puts down more ink.</li>
<li><strong>They won't peel off the book:</strong> some wax papers grip harder than parchment. Swap to silicone baking parchment or saved sticker backing sheets.</li>
<li><strong>Sizes come out wrong:</strong> turn off "Fit to page" or "Shrink to fit" and print at 100%.</li></ul>
<p class="note">Sticker drawings, sheet layouts and wording are our own and free for personal journals (please don't resell the printable). Paper and printing tips checked against Avery's printable sticker and planner sticker guides, HP's guide to printing stickers at home and Archer and Olive's DIY journal stickers; sticker book method checked against Once Upon a Cheerio and Moms Who Save DIY reusable sticker books (29 Nov 2026). Brand-name sticker books mentioned for context only.</p>
</div></div></section>'''
stk_faq = [
    ("How do you make junk journal stickers at home?", "Print stickers on full-sheet sticker paper at the best quality setting, let the ink dry, then cut round each one leaving a thin white border. Or print on plain paper and add a glue stick or double-sided tape."),
    ("What is a junk journal sticker book?", "A book of sticker sheets for junk journals, usually vintage ephemera, florals, labels and words. You can make your own by keeping stickers on parchment or wax paper pages bound into a little book."),
    ("What paper do you use for a DIY sticker book?", "Baking parchment, wax paper or the shiny backing sheets saved from used sticker paper. Their coating lets stickers peel off again."),
    ("Can I make stickers without sticker paper?", "Yes. Print on plain paper, cut them out and use a glue stick, double-sided tape or a tape runner. In a junk journal, paper cut-outs look just as good."),
    ("Is matte or glossy sticker paper better for journaling?", "Matte is usually better for junk journals: it has a softer, papery look and you can write on it. Glossy gives brighter colours but smudges more."),
    ("How do I print stickers at the right size?", "Print at Actual size or 100% and turn off Fit to page. Pick US Letter or A4 to match your paper before printing."),
    ("Are these printable stickers free?", "Yes, free for your own journals and gifts. Please don't sell the printable itself."),
]
SHOP_FOR["junk-journal-stickers.html"] = ["vintage-ephemera-pack", "junk-journal-mega-bundle", "winter-cottage-junk-journal-kit", "journaling-cards-3x4"]
page("junk-journal-stickers.html", "Free Printable Junk Journal Stickers + DIY Sticker Book",
     "Free printable junk journal stickers: a sticker sheet maker in 6 themes with your own words, plus how to print, cut and make a DIY junk journal sticker book.",
     stk, stk_faq, "Junk journal stickers", app_name="Junk journal sticker sheet maker")


# ======== 2027 BULLET JOURNAL SETUP + PRINTABLE SPREADS ========
# Demand: AF4/AG4 '2027 bullet journal setup ideas / yearly spread printable' (SERP 29 Nov: Masha Plans setups x6, Cloth and Paper 'How to start
# your 2027 setup now', Bookbinders Design ideas, Archer and Olive spreads, Adobe Express ideas, Etsy printables). Seasonal: New Year.
# Method basics (key, index, future log, monthly log, rapid logging) from bulletjournal.com; A5 / 5 mm dot grid from Leuchtturm1917 and
# Archer and Olive notebook specs. Layouts and wording our own; calendar computed in the browser.

BJ_PAGES = [("yag", "Year at a glance", True), ("fut", "Future log (2 pages, 6 months each)", True), ("goal", "Goals and word of the year", True),
            ("hab", "Yearly habit tracker", True), ("pix", "Year in pixels (mood)", False), ("read", "Books to read", False), ("shelf", "Reading goal bookshelf (colour a spine per book)", False), ("chal", "2027 reading challenge (24 prompts)", False), ("make", "Makes and projects (WIP tracker)", False)]

def _bj_svg(step, label):
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.2" fill="#c9c2b2"/>' for x in range(70, 216, 12) for y in range(30, 170, 12))
    if step == 1:
        s = (f'<rect x="64" y="24" width="152" height="150" rx="4" fill="#fffaf0" stroke="{_INK}" stroke-width="2"/>{dots}'
             f'<text x="80" y="50" {_T12}>Key</text>' + "".join(f'<text x="84" y="{70 + i * 18}" {_T12}>{m}</text><text x="104" y="{70 + i * 18}" {_T12}>{t}</text>' for i, (m, t) in enumerate([("•", "task"), ("x", "done"), (">", "moved"), ("o", "event"), ("–", "note")])))
    elif step == 2:
        s = (f'<rect x="64" y="24" width="152" height="150" rx="4" fill="#fffaf0" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<rect x="{74 + (i % 3) * 46}" y="{34 + (i // 3) * 34}" width="40" height="28" rx="2" fill="none" stroke="{[_BERRY, _TEAL, _GOLD][i % 3]}" stroke-width="2"/>' for i in range(12))
             + f'<text x="140" y="192" {_T12} text-anchor="middle">year at a glance: 12 mini months</text>')
    elif step == 3:
        s = (f'<rect x="64" y="24" width="152" height="150" rx="4" fill="#fffaf0" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<path d="M72 {34 + i * 23} H208" stroke="{_TEAL}" stroke-width="2"/><text x="74" y="{50 + i * 23}" {_T12}>{m}</text>' for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun"]))
             + f'<text x="140" y="192" {_T12} text-anchor="middle">future log: plans by month</text>')
    else:
        s = (f'<rect x="64" y="24" width="152" height="150" rx="4" fill="#fffaf0" stroke="{_INK}" stroke-width="2"/>'
             + "".join(f'<rect x="{74 + c * 11}" y="{36 + r * 11}" width="9" height="9" fill="{[_BERRY, _TEAL, _GOLD, "#efe6d2"][(r * 7 + c * 3) % 4]}"/>' for r in range(12) for c in range(12))
             + f'<text x="140" y="192" {_T12} text-anchor="middle">trackers: one square a day</text>')
    return _svg12(s, label)


BJ_STEPS = [(1, "1. Key and index", "On the first pages write a key (the symbols for tasks, events and notes) and leave two pages for an index you fill in as you go."),
            (2, "2. Year at a glance", "A mini calendar of all 12 months, so you can see dates at a glance. Print ours and stick it in, or copy it by hand."),
            (3, "3. Future log", "A space for each month to note birthdays, trips and deadlines before that month's pages exist. Move them across when you set up each month."),
            (4, "4. Goals and trackers", "Your goals for 2027, then trackers for habits or moods: one square for every day of the year, coloured in as you go.")]

bj = top("2027 bullet journal setup: ideas and free printable pages", "Setting up a new bullet journal for 2027? Here's the order to set it up in, plus a free printer for the yearly pages: a year at a glance, future log, goals page, yearly habit tracker, year in pixels, a reading goal bookshelf, a 2027 reading challenge and reading and making lists, all on dot grid, sized for A5, Letter or A4.", "2027 bullet journal setup") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> set up a 2027 bullet journal in this order: <strong>key</strong>, <strong>index</strong> (2 pages), <strong>year at a glance</strong>, <strong>future log</strong>, <strong>goals</strong>, then <strong>yearly trackers</strong> (habits, mood, books), and finally your <strong>January monthly log</strong>. Most bullet journals are A5 dot grid with 5 mm dot spacing. 2027 starts on a <strong>Friday</strong> and has 365 days. Print the yearly pages below on A5, Letter or A4 and stick them in, or use them as a guide to draw your own.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet" id="bj-form">
<h3 style="margin-top:0">2027 bullet journal page printer</h3>
<fieldset class="gpl-g"><legend>Pages to print</legend>
{"".join(f'<label class="chk"><input type="checkbox" id="bj-p-{k}"{" checked" if on else ""}> {e(n)}</label>' for k, n, on in BJ_PAGES)}
</fieldset>
<div class="row2"><div class="field"><label for="bj-sz">Page size</label><select id="bj-sz"><option value="a5" selected>A5 (fits most bullet journals)</option><option value="letter">US Letter</option><option value="a4">A4</option></select></div>
<div class="field"><label for="bj-wk">Week starts on</label><select id="bj-wk"><option value="1" selected>Monday</option><option value="0">Sunday</option></select></div></div>
<div class="row2"><div class="field"><label for="bj-bg">Background</label><select id="bj-bg"><option value="dot" selected>Dot grid (5 mm)</option><option value="plain">Plain</option></select></div>
<div class="field"><label for="bj-ac">Accent colour</label><select id="bj-ac"><option value="#b8326a" selected>Berry</option><option value="#2f8f8a">Teal</option><option value="#e39a14">Marigold</option><option value="#1f2a44">Navy</option><option value="#8a8a8a">Grey (save ink)</option></select></div></div>
<div class="row2"><div class="field"><label for="bj-h">Habits (comma separated)</label><input type="text" id="bj-h" maxlength="140" value="water, walk, read, craft, sleep 8h" autocomplete="off"></div>
<div class="field"><label for="bj-wd">Word of the year (optional)</label><input type="text" id="bj-wd" maxlength="24" autocomplete="off"></div></div>
<div class="row2"><div class="field"><label for="bj-rg">Reading goal for 2027 (books)</label><input type="number" id="bj-rg" value="24" min="6" max="104" step="1" inputmode="numeric"></div><div class="field"></div></div>
<div class="btns"><button type="button" class="btn" id="bj-print">Print or save as PDF</button></div>
<p class="sub" id="bj-sum"></p>
</div><div class="result" aria-live="polite"><h2>Preview</h2><div id="bj-out" class="bj-paper"></div></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>How to set up a bullet journal for 2027</h2>
<div class="gq-figs">{_cards27(_bj_svg, BJ_STEPS)}</div>
<p>Then set up January: a monthly log (the dates down one side, tasks on the other) and your first weekly or daily pages. Set up each month at the end of the one before, so you only draw what you'll use. The bullet journal method itself only needs the key, index, future log, monthly log and daily notes; everything else is optional.</p>
<h2>2027 bullet journal ideas</h2>
<ul><li><strong>Yearly habit tracker:</strong> pick three to six habits only. More than that and the grid becomes a chore.</li>
<li><strong>Year in pixels:</strong> colour one square a day for your mood, the weather or how much you crafted. By December it's a picture of your year.</li>
<li><strong>Books to read:</strong> a numbered list or a bookshelf drawing you colour in as you finish each book.</li>
<li><strong>Makes and projects:</strong> list your knitting, crochet or sewing plans with a start date and a done date. Pair it with our <a href="{href("crochet-project-planner.html")}">crochet project planner</a> for the details.</li>
<li><strong>Temperature blanket key:</strong> if you're making a <a href="{href("temperature-blanket-planner.html")}">2027 temperature blanket</a>, keep the colour key and the daily row log in your journal.</li>
<li><strong>Savings or no-spend tracker:</strong> a jar or a 52-week grid you fill in.</li>
<li><strong>Birthdays page:</strong> one list for the year, so the future log stays tidy.</li>
<li><strong>Memories page:</strong> one line a month, written at your monthly setup.</li></ul>
<h2 id="reading-journal">2027 reading journal pages</h2>
<p>Reading trackers are some of the most popular bullet journal pages in January, when people set a reading goal for the year. The printer above has three reading pages you can mix: a numbered <strong>books to read</strong> list with start, finish and star columns, a <strong>reading goal bookshelf</strong> with one blank spine for every book in your goal (set the number in the form, from 6 to 104), and a <strong>2027 reading challenge</strong> with 24 prompts to tick off. Print them on the same paper size as the rest of your journal, or tuck them into a junk journal pocket.</p>
<p>How to use them:</p>
<ul><li><strong>Pick a goal you can reach.</strong> One book a fortnight (26) or two a month (24) is a comfortable goal for most people; 52 is one a week. A goal you meet in November feels better than one you give up on in March.</li>
<li><strong>Colour the bookshelf as you go.</strong> When you finish a book, write the title down the spine and colour it in. Use one colour per genre, or the colour of the cover, and the shelf becomes a picture of your year.</li>
<li><strong>Let one book count for one prompt.</strong> Challenges stay fun when each book ticks off a single prompt. If you're stuck, the prompts "a book you own but have not read" and "a book from the library" cost nothing.</li>
<li><strong>Add a review line.</strong> Under the challenge prompts there's room for the title. Many readers add a page of one-line reviews at the back of the journal: title, stars and the one thing they'll remember.</li>
<li><strong>Count pages, not just books.</strong> If you read long books, a page count goal (say 8,000 pages) is fairer than a book count. Note the pages next to each title on the books to read list.</li></ul>
<h2>What notebook and pens to use</h2>
<p>An <strong>A5 dot grid notebook</strong> with 5 mm dot spacing is the usual choice: the dots guide lines and boxes without showing much. Look for paper of about 100 gsm or more if you use brush pens or watercolour, so it doesn't show through. A fine black pen (0.3 to 0.5 mm), a pencil, a ruler and one or two highlighters are all you need to start. No notebook yet? Print our free <a href="{href("dot-grid-paper.html")}">dot grid paper</a> and bind it into signatures with the <a href="{href("junk-journal-signature-calculator.html")}">signature calculator</a>.</p>
<h2>Bullet journal setup tips</h2>
<ul><li><strong>Start simple.</strong> Pages you don't use make you skip the journal. Add trackers in February if you miss them.</li>
<li><strong>Leave the index pages blank</strong> and number every page as you go.</li>
<li><strong>Test pens on the back page</strong> to see what bleeds before you draw a spread.</li>
<li><strong>Use printed pages for the fiddly grids.</strong> A 365-square tracker takes ages to draw; print it, trim it and glue it in.</li></ul>
<p>Need a full wall or desk calendar too? Print the free <a href="{href("2027-calendar-printable.html")}">2027 calendar</a>, and plan the year's goals in detail with the <a href="{href("2027-goal-planner-printable.html")}">2027 goal planner</a>. For reflection pages, try our <a href="{href("journal-prompts.html")}">New Year journal prompts</a>.</p>
<p class="note">Layouts and wording are our own; the calendar is worked out in your browser for 2027. The core method (key, index, future log, monthly log, rapid logging) is described at bulletjournal.com; notebook size and dot spacing match common A5 dot grid notebooks (Leuchtturm1917, Archer and Olive). Setup ideas compared with Masha Plans, Cloth and Paper and Bookbinders Design (29 Nov 2026).</p>
</div></div></section>'''
bj_faq = [
    ("How do I set up a bullet journal for 2027?", "Start with a key and a two-page index, then a year at a glance, a future log, a goals page and any yearly trackers, then set up January's monthly log. Set up each new month at the end of the one before."),
    ("What day does 2027 start on?", "1 January 2027 is a Friday. 2027 is not a leap year, so it has 365 days and February has 28."),
    ("What size is a bullet journal?", "Most are A5 (5.8 x 8.3 in, 148 x 210 mm) with a 5 mm dot grid. Our printable pages come in A5, US Letter and A4."),
    ("What goes in a bullet journal future log?", "Things that happen in later months: birthdays, holidays, trips, appointments and deadlines. When you set up each month, copy them into that month's log."),
    ("What is a year in pixels?", "A tracker with one small square for every day of the year. You colour each square for your mood, the weather or a habit, and by December it shows the whole year at a glance."),
    ("How many habits should I track?", "Three to six is plenty for a yearly tracker. Fewer habits means you'll actually fill it in."),
    ("How do I make a reading journal in a bullet journal?", "Use a books to read list (title, author, start and finish dates, stars), a bookshelf tracker with one spine per book in your yearly goal, and a reading challenge page. Our printer makes all three for 2027 in A5, Letter or A4, free."),
    ("What is a good reading goal for 2027?", "Something you can keep up: 12 books is one a month, 24 is two a month, 26 is one every fortnight and 52 is one a week. Set the number in the printer and it draws that many spines on the bookshelf."),
    ("Are these bullet journal printables free?", "Yes. Print them for your own journal or save them as a PDF. Nothing to sign up for."),
]
SHOP_FOR["bullet-journal-setup-2027.html"] = ["2027-reading-tracker-spreadsheet", "2027-habit-tracker-spreadsheet", "2027-printable-calendar", "journaling-cards-3x4"]  # reading tracker added 3 Dec run 43
page("bullet-journal-setup-2027.html", "2027 Bullet Journal Setup: Ideas + Free Printable Pages",
     "2027 bullet journal setup: what to set up first, ideas and free printable yearly pages (year at a glance, future log, habit tracker, reading log and 2027 reading challenge) in A5, Letter or A4.",
     bj, bj_faq, "2027 bullet journal setup", app_name="2027 bullet journal page printer")
