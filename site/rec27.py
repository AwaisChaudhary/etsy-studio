# 22 Dec 2026 RECOVERY run 27: new blocks for /how-to-tea-stain-paper (TS27_*) and /macrame-cord-calculator (MC27_*).
# Executed from build.py just before the tea staining page; the macrame names are used later by crafts.py.
# All drawings are our own SVG. Sources (read 22 Dec 2026):
# Old maps: Imagining History "How to make paper look old" (permanent pen first, scrunch a couple of times, tear edges, tea brewed dark brown,
#   pat dry, a few hours or a hair dryer; burning edges only with an adult, over a sink of water), Nat Geo Kids "How to make a treasure map"
#   (sponge tea/coffee on, dry, scrunch and tear edges, flick specks), KiwiCo "Tea-stained treasure maps" (card stock, drip tea, press bags,
#   crinkle once dry). Batch amounts: this page's own estimates (3 bags in half a cup brushes about 8-10 sheets).
# Feathers: Gina Michele "How to make macrame feathers" (3 mm; large about 9 in: 1x20, 10x12, 10x10, 10x8 in; small about 6 in: 1x12, 6x6,
#   6x4.5, 6x3.5 in), Honestly WTF "DIY macrame feathers" (5 mm; 1x32, 12x14, 10x12, 8x10 in; dry a couple of hours), Ganxxet "Macrame
#   feather" (2 mm; 1x20 and 24x8 in, square knots), Marching North "Macrame feathers" (4 mm; pet slicker brush, stiffener, trim to a template).
#   Totals and feathers per spool are our maths with 10% spare. Shaped-bottom cut lists: our maths with the page's 4x rule.

# ---------------- TEA: batch planner + old map ----------------
TS27_BATCH = '''<h2 id="batch">How much tea do I need for a batch?</h2>
<p>Put in how many sheets you want to stain. The planner works out the tea bags, the water and roughly how long it will take, from the same recipe as the rest of this page.</p>
<div class="tool"><div class="sheet" id="tsb-form">
<div class="row2"><div class="field"><label for="tsb-n">Sheets to stain</label><input type="number" id="tsb-n" value="20" min="1" max="500" step="1" inputmode="numeric"></div>
<div class="field"><label for="tsb-sz">Size</label><select id="tsb-sz"><option value="1" selected>Letter or A4</option><option value="0.5">Half letter or A5</option><option value="0.3">Tags or envelopes</option><option value="2">Tabloid or A3</option></select></div></div>
<div class="row2"><div class="field"><label for="tsb-m">How you apply it</label><select id="tsb-m"><option value="brush" selected>Brush, sponge or dab</option><option value="dip">Dip in a tray</option></select></div>
<div class="field"><label for="tsb-s">Strength</label><select id="tsb-s"><option value="0.67">Light</option><option value="1" selected>Medium</option><option value="1.67">Strong</option></select></div></div>
<div class="field"><label for="tsb-d">How you'll dry it</label><select id="tsb-d"><option value="air" selected>Air dry, then press under books</option><option value="oven">Low oven, 2 sheets a tray</option><option value="hair">Hair dryer</option></select></div>
</div><div class="result" aria-live="polite" id="tsb-out"></div></div>
<p class="note" style="margin-top:12px">Our estimates. Brushing: 3 bags in half a cup of water covers about 9 letter sheets at medium strength. Dipping: a tray takes at least 2 cups and 7 bags, plus a top-up of about a cup and 3 bags for every further 10 sheets, because each sheet soaks some up. Brew a little extra rather than mixing a second batch that doesn't match.</p>'''


def _ts27svg():
    edge = "M40 34 L70 30 L84 38 L120 28 L150 36 L190 27 L222 35 L262 28 L300 33 L320 44 L314 80 L322 112 L312 150 L320 186 L306 204 L270 198 L236 206 L196 199 L160 207 L120 200 L84 206 L50 198 L34 186 L42 150 L32 116 L42 82 L34 52 Z"
    return ('<figure class="ts-fig"><svg viewBox="0 0 360 236" role="img" aria-label="Drawing of a home-made treasure map on tea-stained paper with torn edges, a dotted path and an X marking the treasure">'
            f'<path d="{edge}" fill="#e7c98f" stroke="#a47a3c" stroke-width="3"/>'
            '<ellipse cx="110" cy="80" rx="34" ry="18" fill="#d6ae6a" opacity=".7"/><ellipse cx="250" cy="160" rx="40" ry="20" fill="#d6ae6a" opacity=".6"/>'
            '<circle cx="292" cy="62" r="14" fill="none" stroke="#a47a3c" stroke-width="2" opacity=".7"/>'
            '<path d="M70 168c30-10 40-40 80-44s60 30 90-6 40-38 46-50" fill="none" stroke="#1f2a44" stroke-width="2.5" stroke-dasharray="6 6"/>'
            '<path d="M276 58l20 20M296 58l-20 20" stroke="#b8326a" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M90 150l10-22 10 22zM112 150l10-26 10 26z" fill="#2f8f8a"/><path d="M180 108c8-14 22-14 30 0" fill="none" stroke="#2f8f8a" stroke-width="3"/>'
            '<g transform="translate(70 70)"><circle r="16" fill="none" stroke="#1f2a44" stroke-width="1.6"/><path d="M0-22V22M-22 0H22" stroke="#1f2a44" stroke-width="1.6"/><text y="-25" text-anchor="middle" font-size="10" fill="#1f2a44">N</text></g>'
            '<text x="180" y="226" text-anchor="middle" font-size="12" fill="#1f2a44">Torn edges, tea spots, a creased page and an X</text>'
            '</svg><figcaption class="note">Our drawing. Draw the map before you stain, with a waterproof pen.</figcaption></figure>')


TS27_MAP = f'''<h2 id="map">How to make an old treasure map or scroll</h2>
<p>Draw the map first, crumple the paper, tear the edges, then stain it with <strong>dark tea</strong> and let it dry. It's a good rainy-day or school project: the hot tea and any flame are the grown-up jobs.</p>
{_ts27svg()}
<ol><li><strong>Draw or write it first</strong> with a waterproof (permanent) pen, or a laser print, so the lines don't run. Pencil a rough plan first if you like.</li>
<li><strong>Crumple and flatten</strong> the sheet two or three times. More creases look older, and tea collects in the folds.</li>
<li><strong>Tear the edges</strong> in small bites, with your fingers close to the tear, and tear off the corners.</li>
<li><strong>Stain it.</strong> Brew a few bags until the tea is dark brown, let it cool, and brush or sponge it over the sheet on a tray. Press a wet tea bag on a few spots for darker patches; a split bag leaves grains that look like dirt.</li>
<li><strong>Dry it</strong> on kitchen paper, then leave it a few hours or use a hair dryer on low. Roll it up and tie it with string once it's completely dry.</li></ol>
<div class="callout"><strong>Burnt edges are an adult-only step.</strong> If you want them, do it once the paper is completely dry and the edges are already torn, standing over a sink with water in it. Burn a little at a time, blow it out straight away, and drop the sheet in the water if it won't go out. A brown ink pad or a sponge of strong coffee rubbed along the torn edge gives a scorched look with no flame at all.</div>
<p>Making it for a class? Check the rules first: some schools don't allow anything burnt. Card stock or watercolour paper survives the tea and the handling best.</p>'''

TS27_FAQ = [
    ("How do you make a treasure map look old?", "Draw the map in waterproof pen, crumple and flatten the paper a few times, tear the edges, then brush on cooled dark tea and dab a wet tea bag on a few spots. Dry it flat or with a hair dryer and roll it up."),
    ("How do you burn the edges of paper safely?", "Only an adult should do it. Wait until the paper is completely dry, tear the edges first, and work over a sink with water in it, burning a little at a time and blowing it out straight away. For no flame at all, rub a brown ink pad or strong coffee along the torn edge."),
    ("How many tea bags do I need to stain 20 pages?", "About 7 bags in a cup and a quarter of water brushes 20 letter or A4 sheets at medium strength (our estimate). Dipping them in a tray takes more: about 10 bags and 3 cups."),
]

# ---------------- MACRAME: feathers + shaped bottoms ----------------
_MC27F = [  # name, size note, cord, spine in, [(count, in)], source
    ("Small feather", "about 6 in long", "3 mm", 12, [(6, 6), (6, 4.5), (6, 3.5)], "Gina Michele"),
    ("Beginner feather", "square knots", "2 mm", 20, [(24, 8)], "Ganxxet"),
    ("Large feather", "about 9 in long", "3 mm", 20, [(10, 12), (10, 10), (10, 8)], "Gina Michele"),
    ("Big, fluffy feather", "thick cord", "5 mm", 32, [(12, 14), (10, 12), (8, 10)], "Honestly WTF"),
]


def _mc27_tot(sp, rows): return sp + sum(c * l for c, l in rows)


def _mc27_rows():
    out = ""
    for n, sz, cord, sp, rows, src in _MC27F:
        t = _mc27_tot(sp, rows); m = t * 0.0254
        cuts = f"1 × {sp} in spine, " + ", ".join(f"{c} × {str(l).rstrip('0').rstrip('.') if isinstance(l, float) else l} in" for c, l in rows)
        out += (f'<tr><th scope="row">{n}<br><span class="muted">{sz}, {cord} cord ({src})</span></th><td>{cuts}</td>'
                f'<td>{t} in ({m:.1f} m)</td><td>about {int(100 / (m * 1.1))}</td></tr>')
    return out


import math

def _mc27svg():
    sp = '<path d="M180 22V214" stroke="#8a6a3a" stroke-width="5" stroke-linecap="round"/><path d="M172 22q8-14 16 0" fill="none" stroke="#8a6a3a" stroke-width="5"/>'
    br = ""
    for i in range(16):
        y = 40 + i * 10.5
        half = 24 + 92 * math.sin(math.pi * (i + 1) / 17) ** 0.8
        for s in (-1, 1):
            for j in range(4):
                x2 = 180 + s * half * (0.7 + j * 0.1); y2 = y + 18 + j * 3
                br += f'<path d="M180 {y:.0f}Q{180 + s * half * 0.4:.0f} {y + 4:.0f} {x2:.0f} {y2:.0f}" fill="none" stroke="#e7dcc7" stroke-width="2.4" stroke-linecap="round"/>'
    return ('<figure class="ts-fig mc-fig"><svg viewBox="0 0 360 236" role="img" aria-label="Drawing of a brushed macrame feather: a folded spine cord with short cords knotted on in pairs, brushed out and trimmed into a leaf shape, longest near the top">'
            '<rect width="360" height="236" rx="12" fill="#1f2a44"/>' + br + sp
            + '<text x="18" y="30" font-size="11.5" fill="#f4a823">spine: 1 long cord,</text><text x="18" y="44" font-size="11.5" fill="#f4a823">folded in half</text>'
            + '<text x="18" y="200" font-size="11.5" fill="#f4a823">short cords,</text><text x="18" y="214" font-size="11.5" fill="#f4a823">brushed out</text>'
            + '</svg><figcaption class="note">Our drawing. Brushed out and trimmed, the short cords make the feather\'s vane.</figcaption></figure>')


MC27_FEATHER = f'''<h2 id="feather">How much cord do I need for a macrame feather?</h2>
<p>A feather is one <strong>spine cord</strong>, folded in half, with short cords knotted on in pairs, longest near the top. A 6 in feather takes about 2.5 m of 3 mm cord and a 9 in one about 8 m, so <strong>one 100 m spool makes about 8 to 37 feathers</strong>, depending on size.</p>
{_mc27svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Feather</th><th scope="col">Cut</th><th scope="col">Total cord</th><th scope="col">From a 100 m spool</th></tr></thead><tbody>{_mc27_rows()}</tbody></table></div>
<p class="note">Cut lists from the tutorials named; totals and the spool column are our maths with 10% spare. The cord counts are generous: if your feather looks thin, add a few more short cords rather than making them longer.</p>
<ol><li><strong>Use single-strand cotton.</strong> It brushes out into soft fluff; 3-ply rope gives a wavy look.</li>
<li><strong>Knot the short cords on in pairs</strong>, longest first: fold one under the spine, lay a second folded cord over it, thread the ends through the loops and pull tight. Swap the starting side each time.</li>
<li><strong>Rough-trim, then brush</strong> with a pet slicker brush or a fine comb, holding the spine so cords don't pull out.</li>
<li><strong>Stiffen</strong> with fabric stiffener or spray starch, let it dry for a couple of hours, then trim to shape. A paper template makes matching feathers easy.</li></ol>'''

MC27_SHAPE = '''<h2 id="shape">How long to cut cords for a V-shaped or curved bottom</h2>
<p>When the bottom of a wall hanging is a V, a curve or a slant, the cords don't all need the same length. Start from the straight cut length the calculator gives you, choose the shape and how much deeper it goes, and get a cut list.</p>
<div class="tool"><div class="sheet" id="mcs-form">
<div class="row2"><div class="field"><label for="mcs-n">Folded cords</label><input type="number" id="mcs-n" value="18" min="1" max="80" step="1" inputmode="numeric"></div>
<div class="field"><label for="mcs-b">Cut length for a straight bottom</label><input type="number" id="mcs-b" value="156" min="1" step="1" inputmode="decimal"><span class="note">From the calculator at the top.</span></div></div>
<div class="row2"><div class="field"><label for="mcs-sh">Bottom shape</label><select id="mcs-sh"><option value="v" selected>V, deepest in the middle</option><option value="u">Rounded, deepest in the middle</option><option value="a">Upside-down V, sides longest</option><option value="s">Slant, one side longest</option></select></div>
<div class="field"><label for="mcs-d">Extra depth at the deepest point</label><input type="number" id="mcs-d" value="6" min="0" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="mcs-k">What goes lower</label><select id="mcs-k"><option value="1" selected>Only the fringe</option><option value="4">The knots follow the shape</option></select></div>
<div class="field"><label for="mcs-u">Units</label><select id="mcs-u"><option value="in">inches</option><option value="cm">cm</option></select></div></div>
</div><div class="result" aria-live="polite" id="mcs-out"></div></div>
<p class="note" style="margin-top:12px">Our maths. Each folded cord hangs as 2 strands, so a fringe that drops 1 in lower adds 2 in to the cut; if the knots carry on lower, every extra inch takes about 4 in of each strand (8 in of cut cord). Many makers simply cut every cord to the longest length and trim the shape at the end: easier, but it uses more cord.</p>'''

MC27_FAQ = [
    ("How much cord do I need for a macrame feather?", "About 2.5 m (96 in) of 3 mm cord for a 6 in feather and about 8 m for a 9 in one: one folded spine cord plus 18 to 30 short cords. A 100 m spool makes roughly 8 to 37 feathers, depending on size."),
    ("How do you stiffen a macrame feather?", "Brush it out, then spray it with fabric stiffener or spray starch, let it dry for a couple of hours and trim it to shape. Spray both sides and keep it flat while it dries so it doesn't curl."),
    ("How long do I cut the cords for a V-shaped macrame wall hanging?", "Start from the straight cut length, then add twice the extra drop for each folded cord if only the fringe goes lower, or about 8 times the drop if the knots follow the V. The middle cords are longest. The cut-list tool on this page does it for every cord."),
]
