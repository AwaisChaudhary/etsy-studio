# ---------------- 30 Nov 2026 run 35: CHRISTMAS CRAFTS FOR KIDS (craft picker by age + printable cut-out templates) ----------------
# Executed from build.py after plan34.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13).
# Indexing-first rule (DEMAND.md 29 Nov): this is the run's only NEW page; the rest of the run improves existing pages
# (junk journal supplies-by-budget H2 on /junk-journal-supply-checklist, internal links from Christmas pages).
# Demand: R18 daily radar 30 Nov ('christmas crafts' autocomplete #1 for kids, #3 toddlers, #7 preschoolers, #8 easy) and SERP 30 Nov
# 'christmas crafts for kids easy toddlers preschool': The Bump, Gathered x4 (25 toddler crafts, 75+ easy kids crafts), Artful Parent x2,
# Happy Hooligans, Red Ted Art, Happiness Is Homemade 30+, PureWow, Little Bins for Little Hands, LoveCrafts 21 kids crafts, Mombrite,
# Easy Peasy and Fun, Twinkl, Messy Little Monster, Crafts on Sea. All are photo listicles: none filter by age, time and mess, scale a
# supply list for a group or classroom, or print matching cut-out templates. Ours does all three.
# Safety facts: small parts are a choking hazard for children under 3 (US CPSC small parts rule, 16 CFR 1501); ACMI "AP" seal marks art
# materials certified non-toxic; salt dough is high in salt and harmful if pets or children eat it (ASPCA / Pet Poison Helpline warn
# about salt dough ornaments). Salt dough ratio 2 flour : 1 salt : about 1 water and a low oven are the standard recipe found on many
# craft sites; times are estimates. Crafts, wording, templates and drawings are our own. JS in assets/app.js (kc-*).


def _kc_tree(x, y, s, col=_TEAL):
    return (f'<path d="M{x} {y - 34 * s:.1f} L{x + 26 * s:.1f} {y + 8 * s:.1f} L{x - 26 * s:.1f} {y + 8 * s:.1f}Z" fill="{col}" stroke="{_INK}" stroke-width="1.4"/>'
            f'<rect x="{x - 5 * s:.1f}" y="{y + 8 * s:.1f}" width="{10 * s:.1f}" height="{9 * s:.1f}" fill="{_WOOD}" stroke="{_INK}" stroke-width="1.2"/>')


def _kc_hero():
    g = ""
    # handprint tree
    for i, (dx, dy, r) in enumerate(((0, -30, 0), (-14, -12, -14), (14, -12, 14), (-24, 6, -24), (0, 6, 0), (24, 6, 24))):
        g += f'<ellipse cx="{60 + dx}" cy="{104 + dy}" rx="9" ry="15" transform="rotate({r} {60 + dx} {104 + dy})" fill="#3f9b5a" stroke="{_INK}" stroke-width="1"/>'
    g += f'<rect x="55" y="124" width="10" height="16" fill="{_WOOD}" stroke="{_INK}" stroke-width="1"/><circle cx="60" cy="64" r="5" fill="{_GOLD}"/>'
    # paper plate wreath
    g += f'<circle cx="140" cy="100" r="38" fill="#3f9b5a" stroke="{_INK}" stroke-width="1.4"/><circle cx="140" cy="100" r="18" fill="#f6f1e6" stroke="{_INK}" stroke-width="1.4"/>'
    g += "".join(f'<circle cx="{140 + 28 * c:.1f}" cy="{100 + 28 * s:.1f}" r="4" fill="{_BERRY}"/>' for c, s in ((1, 0), (0.5, 0.87), (-0.5, 0.87), (-1, 0), (-0.5, -0.87), (0.5, -0.87)))
    g += f'<path d="M132 134 l8 -6 l8 6 l-8 -2z" fill="{_BERRY}" stroke="{_INK}" stroke-width="1"/>'
    # paper chain
    g += "".join(f'<ellipse cx="{196 + i * 14}" cy="{70 + (i % 2) * 2}" rx="9" ry="6" fill="none" stroke="{(_BERRY, "#3f9b5a", _GOLD)[i % 3]}" stroke-width="4"/>' for i in range(5))
    # star ornament
    import math as _m
    p = " ".join(f'{230 + (22 if k % 2 == 0 else 9) * _m.cos(-_m.pi / 2 + k * _m.pi / 5):.1f},{125 + (22 if k % 2 == 0 else 9) * _m.sin(-_m.pi / 2 + k * _m.pi / 5):.1f}' for k in range(10))
    g += f'<path d="M230 84 V103" stroke="{_INK}" stroke-width="1"/><polygon points="{p}" fill="{_GOLD}" stroke="{_INK}" stroke-width="1.4"/>'
    return _svg12(g + f'<text x="140" y="188" {_T12} text-anchor="middle">handprint tree, plate wreath, paper chain, star</text>',
                  "Four easy kids' Christmas crafts drawn: a green handprint tree, a paper plate wreath with red berries, a paper chain and a gold card star ornament")


KC_AGES = [("Toddlers (1 to 3)", "Big movements and sensory play: tearing, sticking, stamping and painting with hands or sponges. Expect 5 to 15 minutes of focus.", "Handprint tree, sticker bauble, sponge-stamped wrapping paper, contact paper suncatcher star", "No small parts (beads, pom poms, googly eyes, buttons) and stay right beside them"),
           ("Preschool (3 to 5)", "Glue sticks, chunky crayons, safety scissors for snipping fringes, threading big beads on a pipe cleaner. 15 to 30 minutes.", "Paper plate wreath, beaded candy cane, paper bag reindeer, cotton ball Santa", "Adult cuts the shapes; watch beads with children who still mouth things"),
           ("Kids (5 to 8)", "Cutting on a line, simple folding, gluing small pieces, following 3 or 4 steps. 30 to 45 minutes.", "Paper chain countdown, craft stick star, pine cone tree, salt dough ornaments", "Adult handles the oven and hot glue"),
           ("Older kids (8 to 12)", "Fine cutting, sewing a running or blanket stitch, measuring, multi-step projects over a day. 45 to 90 minutes.", "Paper snowflakes, yarn-wrapped star, pom pom garland, sewn felt ornaments", "Teach needle and scissor safety; low-temp glue gun only with supervision")]
kc_age_rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in KC_AGES)

kc = top("Christmas crafts for kids (by age, with free templates)", "Easy Christmas crafts for toddlers, preschoolers and school-age kids. Pick the age, the time you have and how much mess you can face: the picker lists crafts that fit, with steps, a supply list for however many children, and free cut-out templates to print.", "Christmas crafts for kids") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> the easiest Christmas crafts for kids use paper, glue sticks and paint you already have. For <strong>toddlers (1 to 3)</strong>: a handprint Christmas tree, a sticker bauble or a sticky contact-paper star. For <strong>preschoolers (3 to 5)</strong>: a paper plate wreath, a beaded pipe cleaner candy cane or a paper bag reindeer. For <strong>kids 5 to 8</strong>: a paper chain countdown, a craft stick star or salt dough ornaments. For <strong>8 to 12</strong>: paper snowflakes, a yarn-wrapped star or a sewn felt ornament. Keep beads, pom poms and googly eyes away from children under 3, as small parts are a choking hazard.</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">Kids' Christmas craft picker</h3>
<div class="row2"><div class="field"><label for="kc-a">Age</label><select id="kc-a"><option value="1">Toddler (1 to 3)</option><option value="2" selected>Preschool (3 to 5)</option><option value="3">Kids (5 to 8)</option><option value="4">Older kids (8 to 12)</option></select></div>
<div class="field"><label for="kc-t">Time you have</label><select id="kc-t"><option value="15">About 15 minutes</option><option value="30" selected>About 30 minutes</option><option value="60">An hour or more</option></select></div></div>
<div class="row2"><div class="field"><label for="kc-m">Mess</label><select id="kc-m"><option value="1">Low mess only (no paint or glitter)</option><option value="2" selected>A little mess is fine</option><option value="3">Bring on the paint</option></select></div>
<div class="field"><label for="kc-n">How many children</label><input type="number" id="kc-n" value="1" min="1" max="40" step="1" inputmode="numeric"></div></div>
<div class="field"><span class="label" id="kc-p-l">Template paper</span><div class="seg" role="group" aria-labelledby="kc-p-l" id="kc-p"><button type="button" data-v="letter" aria-pressed="true">US Letter</button><button type="button" data-v="a4" aria-pressed="false">A4</button></div></div>
</div><div class="result" aria-live="polite" id="kc-out" data-links=\'{{"snow":"{href("how-to-make-paper-snowflakes.html")}","pom":"{href("how-to-make-a-pom-pom.html")}","sew":"{href("hand-sewing-stitches.html")}","col":"{href("christmas-coloring-pages.html")}","tags":"{href("christmas-crafts.html")}"}}\'></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<div class="gq-figs"><figure class="gq-fig"><div>{_kc_hero()}<figcaption><strong>Four of the crafts.</strong> Our own drawing: a handprint tree, a paper plate wreath, a paper chain and a card star ornament.</figcaption></div></figure></div>
<h2>Christmas crafts by age</h2>
<div class="tbl"><table class="mt"><thead><tr><th>Age</th><th>What they can do</th><th>Good crafts</th><th>Adult's job</th></tr></thead><tbody>{kc_age_rows}</tbody></table></div>
<p>Every child is different, so treat the ages as a starting point. A craft that's too easy is still fun; one that's too hard ends in tears, so pick down a level if you're not sure.</p>
<h2>Free printable cut-out templates</h2>
<p>The picker's <strong>Print templates</strong> button prints six simple shapes at a useful size: a star, a Christmas tree, a bauble, a gingerbread person, a mitten and a stocking. Use them to trace onto card, felt or wrapping paper, as stencils for sponge painting, or colour them in and hang them up. Print on card for ornaments; for little ones, cut the shapes out yourself first.</p>
<h2>Christmas crafts for toddlers: keeping it safe</h2>
<ul><li><strong>Small parts:</strong> in the US, toys with parts small enough to fit in a child's throat can't be sold for children under 3, because they're a choking hazard. Beads, pom poms, googly eyes, buttons, sequins and dry pasta all count. Use stickers, paint and big paper pieces instead.</li>
<li><strong>Non-toxic supplies:</strong> look for paints, crayons and glue labelled non-toxic, such as those carrying the ACMI "AP" seal, and washable for clothes.</li>
<li><strong>Salt dough:</strong> it's very salty, so don't let children or pets eat the dough or nibble a finished ornament; hang them out of a dog's reach.</li>
<li><strong>Scissors and glue guns:</strong> blunt safety scissors from about age 3 with help; hot glue is an adult job, and a low-temperature gun is the most you'd hand an older child.</li></ul>
<h2>Classroom and party crafts</h2>
<p>Put the number of children in the picker and the supply list multiplies for you, with a little spare. Prep before they arrive: cut the plate centres, the paper strips and the shapes, and set out each child's kit on a paper plate or in a cup. Choose a craft with no drying time if the crafts go home the same day (paper chains, sticker baubles, beaded candy canes), and write names on the back before you start.</p>
<h2>Low-mess Christmas crafts</h2>
<p>Pick "Low mess only" in the picker for crafts that use stickers, glue sticks, tape and paper: sticker baubles, paper chains, beaded candy canes, contact paper stars, paper bag reindeer and coloring pages. Our 12 free <a href="{href("christmas-coloring-pages.html")}">Christmas coloring pages</a> have a simple big-shape version made for little hands (for non-Christmas days, try our <a href="{href("coloring-pages-for-kids.html")}">coloring pages for kids</a> with words to trace), and older kids can fold <a href="{href("how-to-make-paper-snowflakes.html")}">paper snowflakes</a> from printable templates.</p>
<h2>Crafts kids can give as gifts</h2>
<ul><li><strong>Salt dough handprint ornament:</strong> press a hand or a thumbprint into a dough circle; grandparents love them. Write the year on the back with a marker once dry.</li>
<li><strong>Decorated gift tags:</strong> colour and cut out our free printable <a href="{href("christmas-crafts.html")}">Christmas gift tags</a>, then punch a hole for ribbon.</li>
<li><strong>A jar of lucky stars:</strong> children from about 7 or 8 can fold puffy paper stars from wide strips; print coloured strips with our <a href="{href("how-to-make-lucky-stars.html")}">lucky star calculator</a> and fill a small jar for a grandparent.</li>
<li><strong>Pom pom garland:</strong> older kids can wind pom poms with a fork or card ring; see <a href="{href("how-to-make-a-pom-pom.html")}">how to make a pom pom</a>.</li>
<li><strong>Felt ornament:</strong> trace a template onto felt twice, sew round the edge with a blanket stitch and stuff lightly. Our <a href="{href("hand-sewing-stitches.html")}">hand sewing stitches</a> guide shows the stitch.</li></ul>
<p>More for the season: <a href="{href("advent-calendar-ideas.html")}">advent calendar ideas</a>, <a href="{href("christmas-crafts.html")}">Christmas crafts in paper and yarn</a> for grown-ups, and an easy <a href="{href("crochet-snowman-pattern.html")}">crochet snowman</a> if you'd like to make something while they craft. Crafting for a fair or school sale? See <a href="{href("christmas-crafts-to-sell.html")}">Christmas crafts to make and sell</a>.</p>
<p class="note">Crafts, steps, templates and drawings are our own (30 Nov 2026). Choking-hazard guidance follows the US Consumer Product Safety Commission small parts rule for children under 3; the AP non-toxic seal is from the Art and Creative Materials Institute; the salt dough warning follows ASPCA and Pet Poison Helpline advice. Salt dough uses the common 2 parts flour to 1 part salt recipe; oven times and craft times are estimates.</p>
</div></div></section>'''
kc_faq = [
    ("What are easy Christmas crafts for toddlers?", "A handprint or sponge-painted Christmas tree, a sticker bauble on a paper circle, a contact-paper star with tissue paper squares, and stamped wrapping paper. Keep them short (5 to 15 minutes) and avoid small parts such as beads and pom poms for children under 3."),
    ("What Christmas crafts can preschoolers make?", "Paper plate wreaths, pipe cleaner candy canes with red and white beads, paper bag reindeer puppets, cotton ball Santa beards and paper chains. An adult cuts the shapes; the child sticks, threads and decorates."),
    ("How do you make salt dough ornaments?", "Mix 2 cups of plain flour, 1 cup of salt and about 3/4 to 1 cup of water into a firm dough. Roll it 1/4 in thick, cut shapes, poke a hole for ribbon and bake on a low oven (about 250 F / 120 C) for 2 to 3 hours until hard, or air-dry for 2 to 3 days. Paint when cool. Don't let children or pets eat it: it's very salty."),
    ("What Christmas crafts can you do with a class of kids?", "Choose a craft with no drying time and cheap supplies: paper chains, sticker baubles, beaded candy canes, paper plate wreaths or coloring pages. Pre-cut everything and set out one kit per child. The picker on this page multiplies the supply list for your class size."),
    ("What are no-mess Christmas crafts for kids?", "Sticker crafts, paper chains with glue sticks or tape, beaded pipe cleaners, contact-paper suncatchers, paper bag puppets and coloring pages. Choose 'Low mess only' in the picker."),
    ("What Christmas crafts can kids make as gifts?", "Salt dough handprint ornaments, decorated gift tags, a pom pom garland, a felt ornament, or a framed coloring page. Write the child's name and the year on the back."),
]
SHOP_FOR["christmas-crafts-for-kids.html"] = ["kids-christmas-activity-pack", "family-advent-activity-calendar", "letter-from-santa-kit", "christmas-gift-tags"]
page("christmas-crafts-for-kids.html", "Christmas Crafts for Kids: Easy Ideas by Age, Free Templates",
     "Easy Christmas crafts for toddlers, preschoolers and kids: a picker by age, time and mess with steps, a class supply list and free printable templates.",
     kc, kc_faq, "Christmas crafts for kids", app_name="Kids' Christmas craft picker")
