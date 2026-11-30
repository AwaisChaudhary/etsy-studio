# ---------------- 30 Nov 2026 run 37: FREE AMIGURUMI PATTERNS (hub + finder + 3 new beginner patterns + size helper) ----------------
# Executed from build.py after plan36.py (shares page(), top(), href(), e(), SHOP_FOR, _svg12, _T12, colours from plan13, _ring27).
# Indexing-first rule (DEMAND.md 29 Nov): this is the run's only NEW page; the rest of the run improves existing pages
# (quick-gift pattern links on the gift planner, a ball winder vs swift H2 on how-to-wind-a-ball-of-yarn, candle spreadsheet shop box).
# Demand: R20 daily radar 30 Nov ('amigurumi' autocomplete #1 'amigurumi patterns free' and #3 'amigurumi for beginners'; we had 2 pages
# and no hub). SERP 30 Nov 'free amigurumi patterns for beginners easy': LoveCrafts 15 free beginner patterns (en-gb/en-us/en-au),
# Make and Do Crew easy amigurumi + crochet animals, Hobbii free beginner collection, EasyCrochet 21 beginner-friendly, Skillshare blog,
# The Woobles free patterns, Ribblr beginner amigurumi, The Nicole Chase 40+, Mariska Vos, Marly Bird 'what is easy amigurumi',
# AllFreeCrochet 20+. All are link roundups to other sites; none filters by time/skill, and none rescales a pattern for your yarn.
# Ours: a finder over our own patterns, three new complete patterns (chick, whale, octopus) and a size/yarn helper for them.
# Construction: standard amigurumi sphere (6 sts added per round, plain rounds, 6 decreased per round) in continuous rounds. Gauges and
# yarn per 36 sc match our other amigurumi writers (CYC crochet ranges, firm end). Sizes, yarn and times are our estimates.
# JS in assets/app.js (fa-*).

_YEL37, _ORG37, _BLU37, _PUR37 = "#f6c945", "#e8742a", "#5b8fd6", "#9b6bc9"


def _eye37(x, y, r=3.2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#20242e"/><circle cx="{x + r * 0.35:.1f}" cy="{y - r * 0.35:.1f}" r="{r * 0.3:.1f}" fill="#fff"/>'


def _chick37(cx, cy, s=1.0):
    r = 44 * s
    return (f'<ellipse cx="{cx}" cy="{cy + r + 2}" rx="{r * 0.8:.1f}" ry="{5 * s:.1f}" fill="#000" opacity=".08"/>'
            f'<path d="M{cx - 4 * s:.1f} {cy - r + 2:.1f} q-6 -14 -2 -16 q4 6 4 14 q2 -12 8 -12 q-2 8 -6 14" fill="{_YEL37}" stroke="{_INK}" stroke-width="1.2"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{_YEL37}" stroke="{_INK}" stroke-width="1.8"/>'
            f'<ellipse cx="{cx - r * 0.95:.1f}" cy="{cy + 8 * s:.1f}" rx="{9 * s:.1f}" ry="{16 * s:.1f}" fill="#f0b92e" stroke="{_INK}" stroke-width="1.3" transform="rotate(18 {cx - r * 0.95:.1f} {cy + 8 * s:.1f})"/>'
            f'<ellipse cx="{cx + r * 0.95:.1f}" cy="{cy + 8 * s:.1f}" rx="{9 * s:.1f}" ry="{16 * s:.1f}" fill="#f0b92e" stroke="{_INK}" stroke-width="1.3" transform="rotate(-18 {cx + r * 0.95:.1f} {cy + 8 * s:.1f})"/>'
            + _eye37(cx - 13 * s, cy - 8 * s, 4 * s) + _eye37(cx + 13 * s, cy - 8 * s, 4 * s)
            + f'<path d="M{cx - 6 * s:.1f} {cy + 2 * s:.1f} L{cx + 6 * s:.1f} {cy + 2 * s:.1f} L{cx} {cy + 11 * s:.1f}Z" fill="{_ORG37}" stroke="{_INK}" stroke-width="1"/>'
            f'<circle cx="{cx - 24 * s:.1f}" cy="{cy + 6 * s:.1f}" r="{5 * s:.1f}" fill="#f29bb0" opacity=".6"/><circle cx="{cx + 24 * s:.1f}" cy="{cy + 6 * s:.1f}" r="{5 * s:.1f}" fill="#f29bb0" opacity=".6"/>')


def _whale37(cx, cy, s=1.0):
    return (f'<ellipse cx="{cx}" cy="{cy + 40 * s:.1f}" rx="{60 * s:.1f}" ry="{5 * s:.1f}" fill="#000" opacity=".08"/>'
            f'<path d="M{cx + 40 * s:.1f} {cy + 10 * s:.1f} Q{cx + 64 * s:.1f} {cy + 4 * s:.1f} {cx + 66 * s:.1f} {cy - 12 * s:.1f}" fill="none" stroke="{_BLU37}" stroke-width="{12 * s:.1f}" stroke-linecap="round"/>'
            f'<ellipse cx="{cx + 60 * s:.1f}" cy="{cy - 22 * s:.1f}" rx="{14 * s:.1f}" ry="{7 * s:.1f}" fill="{_BLU37}" stroke="{_INK}" stroke-width="1.3" transform="rotate(-35 {cx + 60 * s:.1f} {cy - 22 * s:.1f})"/>'
            f'<ellipse cx="{cx + 78 * s:.1f}" cy="{cy - 16 * s:.1f}" rx="{14 * s:.1f}" ry="{7 * s:.1f}" fill="{_BLU37}" stroke="{_INK}" stroke-width="1.3" transform="rotate(20 {cx + 78 * s:.1f} {cy - 16 * s:.1f})"/>'
            f'<ellipse cx="{cx - 6 * s:.1f}" cy="{cy}" rx="{52 * s:.1f}" ry="{38 * s:.1f}" fill="{_BLU37}" stroke="{_INK}" stroke-width="1.8"/>'
            f'<ellipse cx="{cx - 8 * s:.1f}" cy="{cy + 22 * s:.1f}" rx="{12 * s:.1f}" ry="{6 * s:.1f}" fill="#4a7cc0" stroke="{_INK}" stroke-width="1.2" transform="rotate(25 {cx - 8 * s:.1f} {cy + 22 * s:.1f})"/>'
            + _eye37(cx - 30 * s, cy - 4 * s, 4 * s)
            + f'<path d="M{cx - 40 * s:.1f} {cy + 10 * s:.1f} q8 6 16 0" fill="none" stroke="{_INK}" stroke-width="1.4" stroke-linecap="round"/>'
            f'<path d="M{cx - 14 * s:.1f} {cy - 38 * s:.1f} q-2 -14 -10 -18 M{cx - 14 * s:.1f} {cy - 38 * s:.1f} q0 -16 2 -22 M{cx - 14 * s:.1f} {cy - 38 * s:.1f} q4 -14 12 -16" fill="none" stroke="#8fc2e8" stroke-width="3" stroke-linecap="round"/>')


def _octo37(cx, cy, s=1.0):
    legs = ""
    for i, dx in enumerate((-34, -22, -10, 2, 14, 26, 38, -44)):
        if i == 7:
            continue
        x = cx + dx * s
        legs += f'<path d="M{x:.1f} {cy + 22 * s:.1f} q{-4 * s:.1f} {14 * s:.1f} {2 * s:.1f} {22 * s:.1f} q{8 * s:.1f} {6 * s:.1f} {4 * s:.1f} {12 * s:.1f}" fill="none" stroke="{_PUR37}" stroke-width="{8 * s:.1f}" stroke-linecap="round"/>'
    return (f'<ellipse cx="{cx}" cy="{cy + 60 * s:.1f}" rx="{50 * s:.1f}" ry="{5 * s:.1f}" fill="#000" opacity=".08"/>' + legs
            + f'<path d="M{cx - 44 * s:.1f} {cy + 24 * s:.1f} Q{cx - 50 * s:.1f} {cy - 46 * s:.1f} {cx} {cy - 48 * s:.1f} Q{cx + 50 * s:.1f} {cy - 46 * s:.1f} {cx + 44 * s:.1f} {cy + 24 * s:.1f} Q{cx} {cy + 34 * s:.1f} {cx - 44 * s:.1f} {cy + 24 * s:.1f}Z" fill="{_PUR37}" stroke="{_INK}" stroke-width="1.8"/>'
            + _eye37(cx - 14 * s, cy - 2 * s, 4.4 * s) + _eye37(cx + 14 * s, cy - 2 * s, 4.4 * s)
            + f'<path d="M{cx - 6 * s:.1f} {cy + 9 * s:.1f} q6 6 12 0" fill="none" stroke="{_INK}" stroke-width="1.4" stroke-linecap="round"/>'
            f'<circle cx="{cx - 26 * s:.1f}" cy="{cy + 8 * s:.1f}" r="{5 * s:.1f}" fill="#f29bb0" opacity=".6"/><circle cx="{cx + 26 * s:.1f}" cy="{cy + 8 * s:.1f}" r="{5 * s:.1f}" fill="#f29bb0" opacity=".6"/>')


def _icon37(k):
    """Small card icons (viewBox 0 0 120 90) for the pattern finder. Our own simple drawings."""
    B = '<rect width="120" height="90" rx="10" fill="#f6f1e6"/>'
    if k == "chick":
        g = _chick37(60, 46, 0.62)
    elif k == "whale":
        g = _whale37(50, 44, 0.62)
    elif k == "octopus":
        g = _octo37(60, 38, 0.62)
    elif k == "ball":
        g = f'<circle cx="60" cy="45" r="30" fill="{_TEAL}" stroke="{_INK}" stroke-width="1.6"/>' + _ring27(60, 45, 10, 6, "#ffffff", 3) + _ring27(60, 45, 20, 12, "#bfe3df", 3)
    elif k == "sheep":
        g = ("".join(f'<circle cx="{60 + dx}" cy="{44 + dy}" r="13" fill="#fff" stroke="{_INK}" stroke-width="1.2"/>' for dx, dy in ((-18, -6), (0, -12), (18, -6), (-18, 8), (0, 10), (18, 8)))
             + f'<ellipse cx="34" cy="44" rx="11" ry="13" fill="#3b3640"/>' + _eye37(31, 41, 2) + _eye37(39, 41, 2)
             + f'<rect x="44" y="60" width="6" height="14" rx="3" fill="#3b3640"/><rect x="70" y="60" width="6" height="14" rx="3" fill="#3b3640"/>')
    elif k == "gnome":
        g = (f'<path d="M40 52 L60 8 L80 52Z" fill="{_BERRY}" stroke="{_INK}" stroke-width="1.4"/><circle cx="60" cy="54" r="7" fill="#f2c9a5" stroke="{_INK}"/>'
             f'<path d="M42 56 Q60 92 78 56 Q60 66 42 56Z" fill="#fff" stroke="{_INK}" stroke-width="1.2"/><ellipse cx="60" cy="80" rx="22" ry="6" fill="{_TEAL}"/>')
    elif k == "snowman":
        g = (f'<circle cx="60" cy="62" r="20" fill="#fff" stroke="{_INK}" stroke-width="1.4"/><circle cx="60" cy="32" r="14" fill="#fff" stroke="{_INK}" stroke-width="1.4"/>'
             f'<rect x="48" y="12" width="24" height="5" fill="#2a2a33"/><rect x="52" y="0" width="16" height="13" fill="#2a2a33"/>' + _eye37(55, 29, 1.8) + _eye37(65, 29, 1.8)
             + f'<path d="M60 33 l9 2 l-9 2z" fill="{_ORG37}"/><path d="M47 44 Q60 50 73 44 L73 48 Q60 54 47 48Z" fill="{_BERRY}"/>')
    elif k == "bauble":
        g = (f'<rect x="54" y="10" width="12" height="9" rx="2" fill="{_GOLD}" stroke="{_INK}"/><circle cx="60" cy="50" r="30" fill="{_BERRY}" stroke="{_INK}" stroke-width="1.6"/>'
             f'<path d="M32 44 Q60 54 88 44" fill="none" stroke="#fff" stroke-width="4"/><path d="M33 58 Q60 68 87 58" fill="none" stroke="{_GOLD}" stroke-width="4"/>')
    elif k == "angel":
        g = (f'<ellipse cx="42" cy="46" rx="16" ry="10" fill="#fff" stroke="{_INK}" transform="rotate(-25 42 46)"/><ellipse cx="78" cy="46" rx="16" ry="10" fill="#fff" stroke="{_INK}" transform="rotate(25 78 46)"/>'
             f'<path d="M46 84 L60 40 L74 84Z" fill="#fff" stroke="{_INK}" stroke-width="1.4"/><circle cx="60" cy="32" r="11" fill="#f2c9a5" stroke="{_INK}"/>'
             f'<ellipse cx="60" cy="16" rx="12" ry="3.5" fill="none" stroke="{_GOLD}" stroke-width="2.5"/>')
    elif k == "star":
        import math as _mm
        pts = " ".join(f'{60 + (30 if i % 2 == 0 else 13) * _mm.cos(_mm.pi * i / 5 - _mm.pi / 2):.1f},{48 + (30 if i % 2 == 0 else 13) * _mm.sin(_mm.pi * i / 5 - _mm.pi / 2):.1f}' for i in range(10))
        g = f'<polygon points="{pts}" fill="{_GOLD}" stroke="{_INK}" stroke-width="1.6" stroke-linejoin="round"/>'
    else:  # candy cane
        g = (f'<path d="M66 82 L66 34 Q66 14 50 14 Q36 14 36 30" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M66 82 L66 34 Q66 14 50 14 Q36 14 36 30" fill="none" stroke="{_BERRY}" stroke-width="12" stroke-dasharray="7 7" stroke-linecap="butt"/>'
             f'<path d="M66 82 L66 34 Q66 14 50 14 Q36 14 36 30" fill="none" stroke="{_INK}" stroke-width="0.8"/>')
    return f'<svg viewBox="0 0 120 90" role="img" aria-hidden="true">{B}{g}</svg>'


# ---- the finder: (link, name, icon, skill, hours label, time bucket, theme, line) ----
FA_LIST = [
    ("#chick", "Round chick", "chick", "first", "1 to 1.5 hours", "1", "animal", "One ball, two wings and a beak: the easiest first amigurumi there is."),
    (href("amigurumi.html"), "Amigurumi ball (any size)", "ball", "first", "under 1 hour", "1", "basic", "The shape every toy starts from. Type the size you want and get every round."),
    (href("crochet-christmas-ornament-pattern.html"), "Christmas bauble ornament", "bauble", "first", "15 to 60 minutes", "1", "xmas", "A stuffed ball with a hanging loop, in 4 sizes, with tick boxes for every round."),
    (href("crochet-christmas-ornament-pattern.html") + "#candy-cane", "Candy cane", "cane", "first", "about 30 minutes", "1", "xmas", "A spiral-striped tube: no shaping, just rounds and two colours."),
    ("#whale", "Little whale", "whale", "easy", "about 2 hours", "3", "animal", "A ball body that narrows into a tail, plus flukes, fins and a spout."),
    ("#octopus", "Curly octopus", "octopus", "easy", "2 to 3 hours", "3", "animal", "A round head and eight legs that curl all by themselves."),
    (href("crochet-snowman-pattern.html"), "Snowman", "snowman", "easy", "1 to 4 hours", "3", "xmas", "Two or three stacked balls, a carrot nose, a scarf and a hat, from ornament to jumbo."),
    (href("crochet-christmas-ornament-pattern.html") + "#star", "Puffy star", "star", "easy", "about 45 minutes", "1", "xmas", "A five-point star; make two and stuff them for a puffy one."),
    (href("crochet-gnome-pattern.html"), "Gnome", "gnome", "easy", "2 to 4 hours", "3", "xmas", "A cone hat, a beard and a round body; the writer sizes it from ornament to shelf gnome."),
    (href("crochet-christmas-ornament-pattern.html") + "#angel", "Angel ornament", "angel", "easy", "about 1 hour", "1", "xmas", "A ball head, a cone dress and fan wings."),
    (href("crochet-sheep-pattern.html"), "Sheep", "sheep", "next", "3 to 4 hours", "w", "animal", "A body, head, ears and four legs: your first toy with several parts to sew on."),
]
_fa_skill = {"first": "Very first project", "easy": "Easy", "next": "Confident beginner"}
_fa_theme = {"animal": "Animals", "xmas": "Christmas", "basic": "Basic shape"}
_fa_cards = "".join(
    f'<a class="fa-card" href="{h}" data-s="{sk}" data-t="{tb}" data-h="{th}"><span class="fa-img">{_icon37(ic)}</span>'
    f'<span class="fa-b"><strong>{e(n)}</strong><span class="fa-meta">{e(_fa_skill[sk])} · {e(hr)}</span><span class="fa-d">{e(d)}</span></span></a>'
    for h, n, ic, sk, hr, tb, th, d in FA_LIST)


def _seg37(id_, label, opts):
    return (f'<div class="field"><span class="label" id="{id_}-l">{label}</span><div class="seg" role="group" aria-labelledby="{id_}-l" id="{id_}">'
            + "".join(f'<button type="button" data-v="{v}" aria-pressed="{"true" if i == 0 else "false"}">{e(t)}</button>' for i, (v, t) in enumerate(opts)) + '</div></div>')


# ---- the three new patterns (US terms; worsted, 3.5 mm hook, continuous rounds) ----
def _r(lbl, txt, n=None):
    return (lbl, txt, n)


SPH = lambda k: [_r("R1", "6 sc in a magic ring", 6), _r("R2", "inc in each st around", 12)] + [_r(f"R{i}", f"(sc {i - 2}, inc) x 6", 6 * i) for i in range(3, k + 1)]

FA_PAT = {
 "chick": ("Round chick", "yellow, with a little orange", [
    ("Body (yellow)", SPH(4) + [_r("R5-R9", "sc in each st around (5 rounds)", 24),
        _r("R10", "(sc 2, dec) x 6. Fit 6 mm safety eyes between rounds 6 and 7, about 4 stitches apart", 18),
        _r("R11", "(sc 1, dec) x 6. Stuff firmly", 12), _r("R12", "dec x 6", 6)],
     "Fasten off, thread the tail through the front loops of the last 6 stitches, pull closed and hide the end inside."),
    ("Beak (orange)", [_r("R1", "4 sc in a magic ring", 4), _r("R2", "(sc 1, inc) x 2", 6)],
     "Fasten off with a tail. Don't stuff. Sew it on just below and between the eyes."),
    ("Wings (yellow, make 2)", [_r("R1", "6 sc in a magic ring", 6), _r("R2", "(sc 1, inc) x 3", 9), _r("R3-R4", "sc in each st around (2 rounds)", 9)],
     "Don't stuff. Flatten, sew the open edge closed and sew one to each side, level with round 8."),
    ("Finishing", [], "Cut three 2 in strands of yellow, fold them through a stitch at the top of the head with a crochet hook, knot and trim to make a tuft. Brush on pink cheeks with a dry blusher brush or stitch them in pink yarn."),
 ]),
 "whale": ("Little whale", "blue, plus a scrap of white for the spout", [
    ("Body (blue)", SPH(5) + [_r("R6-R12", "sc in each st around (7 rounds)", 30),
        _r("R13", "(sc 3, dec) x 6", 24),
        _r("R14", "(sc 2, dec) x 6. Fit 6 mm safety eyes between rounds 9 and 10, about 14 stitches apart (one on each side), and stuff", 18),
        _r("R15", "(sc 1, dec) x 6. Stuff the rest of the body", 12), _r("R16", "(sc 1, dec) x 4. Push in a little more stuffing", 8),
        _r("R17-R18", "sc in each st around (2 rounds): the tail stem", 8)],
     "Flatten the tail stem and sc 4 across through both layers to close it. Fasten off."),
    ("Tail flukes (blue, make 2)", [_r("R1", "6 sc in a magic ring", 6), _r("R2", "(sc 1, inc) x 3", 9), _r("R3-R4", "sc in each st around (2 rounds)", 9)],
     "Don't stuff. Flatten and sew one to each side of the closed tail end, angled up into a V."),
    ("Fins (blue, make 2)", [_r("R1", "6 sc in a magic ring", 6), _r("R2", "(sc 1, inc) x 3", 9), _r("R3", "sc in each st around", 9)],
     "Flatten and sew one low on each side, around rounds 10 and 11, pointing back."),
    ("Spout and smile", [], "Join white at the top of the head, between rounds 4 and 5. Ch 6, sl st back into the same stitch; repeat twice more for three little loops. Stitch a smile with black or dark blue yarn below the eyes."),
 ]),
 "octopus": ("Curly octopus", "one colour, any you like", [
    ("Head (main colour)", SPH(5) + [_r("R6-R12", "sc in each st around (7 rounds)", 30),
        _r("R13", "(sc 3, dec) x 6. Fit 8 mm safety eyes between rounds 10 and 11, about 6 stitches apart", 24),
        _r("R14", "(sc 2, dec) x 6. Stuff firmly", 18), _r("R15", "(sc 1, dec) x 6. Top up the stuffing", 12), _r("R16", "dec x 6", 6)],
     "Fasten off, pull the last 6 stitches closed and keep the tail for sewing."),
    ("Legs (main colour, make 8)", [_r("Row 1", "ch 13. Starting in the 2nd ch from the hook, work 2 sc in each ch across", 24)],
     "Fasten off with a long tail. The leg twists into a corkscrew by itself; give it a gentle twirl to help."),
    ("Finishing", [], "Sew the 8 legs evenly round round 14, under the head, spacing them about 2 stitches apart. Stitch a small smile between the eyes and add pink cheeks."),
 ]),
}


def _fa_pat_html(k):
    name, cols, parts = FA_PAT[k]
    out, n = "", 0
    for title, rows, note in parts:
        out += f"<h4>{e(title)}</h4>"
        if rows:
            out += '<ul class="shp-list">'
            for lbl, txt, c in rows:
                n += 1
                out += f'<li><label class="chk"><input type="checkbox"> <span><strong>{e(lbl)}:</strong> {e(txt)}' + (f' <em>({c})</em>' if c else "") + '</span></label></li>'
            out += "</ul>"
        out += f'<p class="shp-note" style="margin-left:0">{e(note)}</p>'
    return out


def _fa_sts(k):
    """Single-crochet-equivalent stitches per pattern (for the yarn and time helper). Multiples counted from FA_PAT."""
    tot = 0
    mult = {"Wings (yellow, make 2)": 2, "Tail flukes (blue, make 2)": 2, "Fins (blue, make 2)": 2, "Legs (main colour, make 8)": 8}
    for title, rows, _ in FA_PAT[k][2]:
        m = mult.get(title, 1)
        for lbl, _t, c in rows:
            if not c:
                continue
            reps = 1
            if "-" in lbl and lbl.startswith("R"):
                a, b = lbl[1:].split("-R"); reps = int(b) - int(a) + 1
            tot += m * c * reps
    if k == "octopus":
        tot += 8 * 13 // 2   # the 13 chains of each leg, counted as half a stitch
    if k == "whale":
        tot += 4 + 18 // 2   # closing row + spout chains
    return tot


# base size in worsted (in): width, height/length; extra yarn colours (yd at worsted)
FA_SIZE = {"chick": {"w": 1.8, "h": 2.2, "dim": "tall", "acc": "orange: about 1 yd", "base_eye": 6},
           "whale": {"w": 2.1, "h": 4.2, "dim": "long", "acc": "white: about 1 yd", "base_eye": 6},
           "octopus": {"w": 2.1, "h": 4.0, "dim": "tall with the legs", "acc": "", "base_eye": 8}}
FA_JS = {k: dict(FA_SIZE[k], sts=_fa_sts(k), name=FA_PAT[k][0]) for k in FA_PAT}

_fa_figs = (f'<div class="gq-figs">'
            f'<figure class="gq-fig" id="chick"><div>{_svg12(_chick37(140, 104, 1.25), "Our drawing of a round yellow crochet chick with two small wings, an orange beak, black safety eyes and a little tuft on top")}<figcaption><strong>Round chick.</strong> About 2 in tall in worsted yarn.</figcaption></div></figure>'
            f'<figure class="gq-fig" id="whale"><div>{_svg12(_whale37(120, 104, 1.3), "Our drawing of a blue crochet whale with a fin, a curled tail with two flukes and a white spout")}<figcaption><strong>Little whale.</strong> About 4 in long in worsted yarn.</figcaption></div></figure>'
            f'<figure class="gq-fig" id="octopus"><div>{_svg12(_octo37(140, 88, 1.25), "Our drawing of a purple crochet octopus with a round head, two eyes, pink cheeks and curly legs")}<figcaption><strong>Curly octopus.</strong> About 4 in tall in worsted yarn.</figcaption></div></figure></div>')

fa_opts = "".join(f'<option value="{k}">{e(FA_PAT[k][0])}</option>' for k in ("chick", "whale", "octopus"))

fa = top("Free amigurumi patterns for beginners", "Easy crochet toys you can finish in an evening: find one by time and skill, follow three complete beginner patterns (a chick, a whale and an octopus), and see how big each one comes out in your yarn.", "Free amigurumi patterns") + f'''
<section style="padding-top:10px"><div class="wrap"><div class="quick"><strong>Quick answer:</strong> the easiest amigurumi for beginners are <strong>round, one-piece toys</strong> such as a ball, a chick or a bauble: a magic ring, increase rounds, plain rounds and decrease rounds, with almost nothing to sew on. Use <strong>worsted (medium #4) cotton or acrylic</strong> with a <strong>smaller hook than the label says, about 3.5 mm (E-4)</strong>, so the stitches are tight and the stuffing doesn't show. Work in continuous rounds with a stitch marker, and stuff firmly before the last decreases. Below are 11 free patterns sorted by skill and time, three of them written out in full on this page.</div></div></section>
<style>.fa-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin-top:14px}}.fa-card{{display:flex;flex-direction:column;background:var(--sheet);border:1px solid var(--line);border-radius:var(--r,12px);box-shadow:var(--shadow);color:inherit;text-decoration:none;overflow:hidden}}.fa-card:hover{{border-color:{_BERRY}}}.fa-card[hidden]{{display:none}}.fa-img svg{{display:block;width:100%;height:auto}}.fa-b{{display:flex;flex-direction:column;gap:4px;padding:10px 12px 14px}}.fa-meta{{font-size:.85rem;color:{_TEAL};font-weight:600}}.fa-d{{font-size:.9rem;color:var(--muted,#555)}}.fa-pat{{background:var(--sheet);border:1px solid var(--line);border-radius:12px;padding:6px 16px 12px;margin:14px 0}}</style>
<section style="padding-top:0"><div class="wrap"><div class="sheet">
<h2 style="margin-top:0">Find a free amigurumi pattern</h2>
<div class="row2">{_seg37("fa-s", "Your skill", [("all", "Any"), ("first", "Very first project"), ("easy", "Easy"), ("next", "Confident beginner")])}
{_seg37("fa-t", "Time you have", [("all", "Any"), ("1", "About an hour"), ("3", "An evening"), ("w", "A weekend")])}</div>
{_seg37("fa-h", "Theme", [("all", "All"), ("animal", "Animals"), ("xmas", "Christmas"), ("basic", "Basic shape")])}
<p class="hint" id="fa-count" aria-live="polite"></p>
<div class="fa-grid" id="fa-grid">{_fa_cards}</div>
<p class="ag-none" id="fa-none" hidden>Nothing matches all three. Try "Any" for time or theme.</p>
</div></div></section>
<section style="padding-top:0"><div class="wrap tool"><div class="sheet">
<h3 style="margin-top:0">How big will it be in my yarn?</h3>
<div class="row2"><div class="field"><label for="fa-p">Pattern</label><select id="fa-p">{fa_opts}</select></div>
<div class="field"><label for="fa-y">Yarn</label><select id="fa-y"><option value="dk">DK / light #3 (3 mm hook)</option><option value="w" selected>Worsted / medium #4 (3.5 mm hook)</option><option value="ch">Chunky / bulky #5 (5 mm hook)</option><option value="sb">Plush chenille / super bulky #6 (6 mm hook)</option></select></div></div>
<div class="field"><label for="fa-n">How many?</label><input id="fa-n" type="number" min="1" max="50" value="1" inputmode="numeric"></div>
<p class="hint">Same pattern, same stitch counts: thicker yarn simply makes a bigger toy. Sizes, yarn and time are our estimates for tight amigurumi stitches.</p>
</div><div class="result" aria-live="polite" id="fa-out" data-eyes="{href("safety-eyes-size-chart.html")}"></div></div></section>
<section><div class="wrap"><div class="narrow prose">
<h2>Three complete beginner amigurumi patterns</h2>
<p>All three use US terms, worsted yarn, a 3.5 mm (E-4) hook, 6 mm or 8 mm safety eyes and a handful of toy stuffing. Work in continuous rounds (don't join or turn) and move your stitch marker up at the start of every round. Tick each round off as you go. Numbers in brackets are the stitches you should have at the end of the round.</p>
{_fa_figs}
<p><strong>Abbreviations:</strong> sc = single crochet; inc = 2 sc in the same stitch; dec = single crochet 2 together (the invisible decrease, through the front loops, looks neatest); ch = chain; sl st = slip stitch; (…) x 6 = repeat the part in brackets 6 times. UK crocheters: sc is a UK double crochet (dc). New to the magic ring? See <a href="{href("how-to-crochet-magic-ring.html")}">how to crochet a magic ring</a>, and <a href="{href("how-to-crochet-decrease.html")}">how to decrease in crochet</a> for the invisible decrease.</p>
<div class="fa-pat"><h3 id="chick-pattern">Round chick pattern (1 to 1.5 hours)</h3><p>Yarn: worsted in yellow, with a little orange. It's one ball with tiny extras, so it's the best first amigurumi.</p>{_fa_pat_html("chick")}</div>
<div class="fa-pat"><h3 id="whale-pattern">Little whale pattern (about 2 hours)</h3><p>Yarn: worsted in blue, plus a scrap of white. The body is a ball that keeps narrowing into a tail, so you learn decreases with a real purpose.</p>{_fa_pat_html("whale")}</div>
<div class="fa-pat"><h3 id="octopus-pattern">Curly octopus pattern (2 to 3 hours)</h3><p>Yarn: worsted in any one colour. The legs are just chains with 2 sc in each one: the extra stitches make them curl into corkscrews without any shaping.</p>{_fa_pat_html("octopus")}</div>
<h2>What makes an amigurumi pattern easy?</h2>
<ul><li><strong>One main piece.</strong> Balls and egg shapes are the same three steps every time: increase 6 stitches a round, work plain rounds, then decrease 6 a round.</li>
<li><strong>Few parts to sew on.</strong> Every extra part (ears, arms, legs) is more sewing and more chances for a wonky face. Start with one or two small parts.</li>
<li><strong>One colour.</strong> Colour changes in the round leave a little jog; skip them until your second or third toy (then see <a href="{href("how-to-change-colors-in-crochet.html")}">how to change colours in crochet</a>).</li>
<li><strong>Smooth, light yarn.</strong> You can see every stitch in light-coloured cotton or acrylic. Dark, fluffy and chenille yarns hide stitches and make counting hard.</li></ul>
<h2>What you need to start</h2>
<ul><li><strong>Yarn:</strong> worsted weight cotton or acrylic. A whole toy on this page uses less than 40 yd, so stash scraps are perfect.</li>
<li><strong>Hook:</strong> a size or two smaller than the yarn label suggests, usually 3 to 3.5 mm for worsted. See the <a href="{href("hook-needle-sizes.html")}">hook size chart</a>.</li>
<li><strong>Stitch marker</strong>, a <strong>tapestry needle</strong>, <strong>toy stuffing</strong> (polyester fibrefill) and <strong>safety eyes</strong> or black yarn. Match eye size to the head with our <a href="{href("safety-eyes-size-chart.html")}">safety eyes size chart</a>.</li></ul>
<h2>Amigurumi tips that make the biggest difference</h2>
<ul><li><strong>Hook the yarn over, not under</strong> (the "yarn under" sc) if your toy looks holey: it makes smaller, tighter X-shaped stitches.</li>
<li><strong>Fit safety eyes before you close the piece</strong>, once the decreases start; the washers can't go on afterwards.</li>
<li><strong>Stuff more than you think</strong>, in small pieces, so the shape is firm and smooth. Push it into the edges with the back of a pencil.</li>
<li><strong>For babies and children under 3</strong>, embroider the eyes with yarn instead of using safety eyes, and sew every part on very securely.</li>
<li><strong>Making several to sell?</strong> Time your first one, then price it with the <a href="{href("how-to-price-amigurumi.html")}">amigurumi price calculator</a>.</li></ul>
<h2>More free amigurumi patterns on this site</h2>
<p>For bigger or more detailed toys, the <a href="{href("amigurumi.html")}">amigurumi ball calculator</a> writes a sphere of any size for your gauge, the <a href="{href("crochet-gnome-pattern.html")}">gnome pattern</a> and <a href="{href("crochet-snowman-pattern.html")}">snowman pattern</a> each size themselves from ornament to shelf decoration, and the <a href="{href("crochet-sheep-pattern.html")}">sheep</a> is a good next step with legs and ears. For Christmas, try the <a href="{href("crochet-christmas-ornament-pattern.html")}">bauble, star, candy cane and angel ornaments</a>. Making toys as gifts this month? Check they'll be ready in time with the <a href="{href("crochet-knitting-gift-planner.html")}">handmade gift planner</a>.</p>
<p class="note">Patterns, drawings and wording are our own (30 Nov 2026). The round-by-round sphere method (6 stitches added per round, plain rounds, 6 decreased per round) is standard amigurumi technique used by every pattern publisher. Finished sizes, yarn amounts and times are our estimates for tight single crochet; your toy may be a little bigger or smaller.</p>
</div></div></section>'''

fa_faq = [
    ("What is the easiest amigurumi for a beginner?", "A ball or a round one-piece animal like a chick: a magic ring, increase rounds, plain rounds and decrease rounds, with only a beak and two wings to sew on. Most beginners finish one in an hour or so."),
    ("What yarn is best for amigurumi beginners?", "Worsted weight (medium #4) cotton or acrylic in a light, smooth colour, so you can see and count every stitch. Avoid fluffy, dark and chenille yarns for your first toy."),
    ("What hook size do you use for amigurumi?", "A size or two smaller than the yarn label says, so the stitches are tight and the stuffing doesn't show. For worsted yarn that is usually 3 to 3.5 mm (D-3 or E-4)."),
    ("Do you join rounds in amigurumi?", "No. Most amigurumi is worked in continuous spiral rounds. Put a stitch marker in the first stitch of each round so you know where it starts."),
    ("How long does it take to crochet an amigurumi?", "A small one-piece toy like a chick or a bauble takes an hour or so; a whale or an octopus takes 2 to 3 hours; a toy with legs, arms and ears takes a weekend for most beginners."),
    ("Are safety eyes safe for babies?", "Safety eyes lock on with a washer, but for babies and children under 3 it's safest to embroider the eyes with yarn and sew every part on very securely."),
    ("Can I make these patterns bigger?", "Yes. Use thicker yarn and a bigger hook: the same pattern in chunky yarn comes out about 40 percent bigger, and in plush super bulky yarn about twice the size. The helper on this page shows the size, yarn and eyes for each."),
]
SHOP_FOR["free-amigurumi-patterns.html"] = ["crochet-knitting-pricing-calculator", "2027-crochet-knitting-planner", "yarn-stash-tracker", "christmas-gift-tags"]
page("free-amigurumi-patterns.html", "Free Amigurumi Patterns for Beginners: 11 Easy Crochet Toys",
     "Free easy amigurumi patterns for beginners: a finder by skill and time, three complete patterns (chick, whale, octopus) with tick boxes, and a size and yarn helper.",
     fa, fa_faq, "Free amigurumi patterns", scripts=f"<script>window.FA={json.dumps(FA_JS)};</script>", app_name="Amigurumi pattern finder and size helper")
