"""Kids Valentine's Day Activity Pack printable (batch 13, lanes h + d): 60 pages, US Letter + A4, ages 4-9, classroom + home.
12 colouring pages, 4 word searches, 3 mazes, 2 word scrambles, Valentine bingo (12 unique cards + calling cards), I spy & count,
2 colour-by-number pages, 2 dot-to-dots, 2 tracing pages, 5 writing / drawing prompts (incl. 14 days of kindness), 3 maths pages,
8 colour-in Valentine cards, 4 bookmarks, crown, card-box decorations, tic-tac-toe, roll-a-love-monster, draw the other half,
would you rather, certificate + 8 answer pages. All artwork is original, drawn here as SVG; puzzles are generated (seeded) and checked."""
import math, random, sys
sys.path.insert(0, ".")
from render import render
from b3_kids import wordsearch, maze

K = "#3a2733"
PAL = dict(pink="#f48fb1", red="#e0475b", rose="#f7c6d4", purple="#a585d6", teal="#4fb8aa", gold="#f5b942", brown="#b9825a", tan="#e9c39b",
           white="#ffffff", sky="#9fd3ef", green="#7cc576", orange="#f39a5a", grey="#c9c3cc", dark="#3a2733", cream="#fff6ec")
LINE = {k: "#fff" for k in PAL}; LINE["dark"] = K
FOOT = "Purl &amp; Paper · Kids Valentine's Activity Pack"
CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Poppins, sans-serif; color: #3a2733; }
.page { width: var(--pw); height: var(--ph); position: relative; overflow: hidden; page-break-after: always; background: #fff; contain: strict; }
.t { position: absolute; left: 0.5in; right: 0.5in; top: 0.42in; text-align: center; }
.t h1 { font: 700 29pt/1.05 Poppins; letter-spacing: -.01em; color: #e0475b; }
.t p { font: 10.5pt/1.4 Poppins; color: #6d5a66; margin-top: 0.04in; }
.box { position: absolute; left: 0.5in; right: 0.5in; top: 1.5in; bottom: 0.55in; display: flex; align-items: center; justify-content: center; }
.foot { position: absolute; bottom: 0.22in; left: 0; right: 0; text-align: center; font: 7pt Poppins; color: #b9a9b3; }
.name { position: absolute; right: 0.55in; top: 0.18in; font: 9pt Poppins; color: #9b8893; }
.ln { border-bottom: 1.5px solid #e3cbd5; height: 0.42in; }
svg { display: block; }
svg .o * { vector-effect: non-scaling-stroke; }
.cut { outline: 1.5px dashed rgba(0,0,0,.35); }
"""


def H(cx, cy, s, fill, sw=3, stroke=K, extra=""):
    return (f'<path d="M0,0.95 C-1.25,0.1 -1.05,-1 -0.5,-1 C-0.2,-1 0,-0.78 0,-0.62 C0,-0.78 0.2,-1 0.5,-1 C1.05,-1 1.25,0.1 0,0.95 Z" '
            f'transform="translate({cx},{cy}) scale({s})" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" vector-effect="non-scaling-stroke" {extra}/>')


# ---------------- icons: 100 x 100 box, f = palette (colour or line mode) ----------------
def i_heart(f): return H(50, 52, 42, f["red"]) + f'<ellipse cx="33" cy="33" rx="8" ry="5" fill="#fff" opacity=".6" transform="rotate(-30 33 33)"/>'
def i_envelope(f): return (f'<rect x="10" y="26" width="80" height="54" rx="5" fill="{f["cream"]}" stroke="{K}" stroke-width="3"/><path d="M10,30 L50,58 L90,30" fill="none" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' + H(50, 58, 11, f["red"]))
def i_rose(f): return (f'<path d="M50,58 C50,72 50,82 50,94" stroke="{K}" stroke-width="3"/><path d="M50,78 C36,70 28,76 26,80 C36,86 44,84 50,78Z" fill="{f["green"]}" stroke="{K}" stroke-width="3"/>'
                      f'<path d="M30,30 C30,12 70,12 70,30 C70,48 60,60 50,60 C40,60 30,48 30,30Z" fill="{f["red"]}" stroke="{K}" stroke-width="3"/><path d="M40,28 C44,20 56,20 60,28 C56,36 44,38 42,30 M50,24 C54,30 52,40 44,44" fill="none" stroke="{K}" stroke-width="2.5"/>')
def i_cupcake(f): return (f'<path d="M24,56 L32,92 L68,92 L76,56Z" fill="{f["purple"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M38,58 L42,90 M50,58 L50,90 M62,58 L58,90" stroke="{K}" stroke-width="2"/>'
                         f'<path d="M18,58 C14,42 30,34 36,38 C38,24 62,24 64,38 C72,34 86,42 82,58Z" fill="{f["rose"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' + H(50, 24, 11, f["red"]))
def i_teddy(f): return (f'<circle cx="26" cy="26" r="11" fill="{f["brown"]}" stroke="{K}" stroke-width="3"/><circle cx="74" cy="26" r="11" fill="{f["brown"]}" stroke="{K}" stroke-width="3"/>'
                       f'<circle cx="50" cy="52" r="34" fill="{f["brown"]}" stroke="{K}" stroke-width="3"/><ellipse cx="50" cy="64" rx="15" ry="11" fill="{f["tan"]}" stroke="{K}" stroke-width="3"/>'
                       f'<circle cx="38" cy="46" r="4" fill="{K}"/><circle cx="62" cy="46" r="4" fill="{K}"/><ellipse cx="50" cy="59" rx="5" ry="3.5" fill="{K}"/><path d="M44,68 Q50,73 56,68" fill="none" stroke="{K}" stroke-width="2.5"/>')
def i_candy(f): return (f'<path d="M28,50 L10,36 L12,64Z M72,50 L90,36 L88,64Z" fill="{f["teal"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="50" cy="50" r="23" fill="{f["pink"]}" stroke="{K}" stroke-width="3"/>'
                       f'<path d="M36,40 Q50,52 40,64 M50,28 Q62,46 52,72 M62,34 Q70,50 64,66" fill="none" stroke="{K}" stroke-width="2"/>')
def i_balloon(f): return (H(50, 42, 34, f["pink"]) + f'<path d="M50,74 L45,82 L55,82Z" fill="{f["pink"]}" stroke="{K}" stroke-width="2.5"/><path d="M50,82 C42,88 58,92 50,99" fill="none" stroke="{K}" stroke-width="2.5"/>'
                         f'<ellipse cx="36" cy="30" rx="6" ry="4" fill="#fff" opacity=".7" transform="rotate(-30 36 30)"/>')
def i_lollipop(f): return (f'<rect x="47" y="50" width="6" height="46" rx="3" fill="{f["white"]}" stroke="{K}" stroke-width="2.5"/><circle cx="50" cy="34" r="27" fill="{f["purple"]}" stroke="{K}" stroke-width="3"/>'
                          f'<path d="M50,34 m-4,0 a4,4 0 1,1 8,0 a9,9 0 1,1 -18,0 a14,14 0 1,1 28,0 a19,19 0 1,1 -38,2" fill="none" stroke="{K}" stroke-width="2.4"/>')
def i_cookie(f): return (f'<circle cx="50" cy="50" r="38" fill="{f["tan"]}" stroke="{K}" stroke-width="3"/>' + H(50, 50, 22, f["pink"]) + "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{K}"/>' for x, y in [(26, 34), (74, 36), (28, 66), (72, 70), (50, 82), (50, 20)]))
def i_gift(f): return (f'<rect x="16" y="40" width="68" height="50" rx="4" fill="{f["teal"]}" stroke="{K}" stroke-width="3"/><rect x="12" y="30" width="76" height="14" rx="3" fill="{f["teal"]}" stroke="{K}" stroke-width="3"/>'
                      f'<rect x="44" y="30" width="12" height="60" fill="{f["red"]}" stroke="{K}" stroke-width="3"/><path d="M50,30 C36,10 22,24 50,30 C78,24 64,10 50,30Z" fill="{f["red"]}" stroke="{K}" stroke-width="3"/>')
def i_star(f):
    p = " ".join(f"{50 + (40 if i % 2 == 0 else 17) * math.cos(-math.pi / 2 + i * math.pi / 5):.1f},{52 + (40 if i % 2 == 0 else 17) * math.sin(-math.pi / 2 + i * math.pi / 5):.1f}" for i in range(10))
    return f'<polygon points="{p}" fill="{f["gold"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="43" cy="52" r="2.8" fill="{K}"/><circle cx="57" cy="52" r="2.8" fill="{K}"/><path d="M45,59 Q50,63 55,59" fill="none" stroke="{K}" stroke-width="2.2"/>'
def i_bee(f): return (f'<ellipse cx="38" cy="30" rx="13" ry="17" fill="{f["sky"]}" stroke="{K}" stroke-width="3" transform="rotate(-25 38 30)"/><ellipse cx="62" cy="30" rx="13" ry="17" fill="{f["sky"]}" stroke="{K}" stroke-width="3" transform="rotate(25 62 30)"/>'
                     f'<ellipse cx="50" cy="60" rx="32" ry="25" fill="{f["gold"]}" stroke="{K}" stroke-width="3"/><path d="M40,37 Q36,60 40,84 M58,36 Q62,60 58,84" fill="none" stroke="{K}" stroke-width="7"/>'
                     f'<circle cx="74" cy="56" r="3.5" fill="{K}"/><path d="M18,62 L8,60" stroke="{K}" stroke-width="3"/>')
def i_ladybug(f): return (f'<circle cx="50" cy="24" r="14" fill="{f["dark"]}" stroke="{K}" stroke-width="3"/><path d="M42,12 Q36,2 30,6 M58,12 Q64,2 70,6" fill="none" stroke="{K}" stroke-width="2.5"/>'
                         f'<ellipse cx="50" cy="60" rx="34" ry="32" fill="{f["red"]}" stroke="{K}" stroke-width="3"/><path d="M50,28 L50,92" stroke="{K}" stroke-width="3"/>'
                         + H(34, 54, 7, f["dark"], 2) + H(66, 54, 7, f["dark"], 2) + H(36, 76, 6, f["dark"], 2) + H(64, 76, 6, f["dark"], 2))
def i_owl(f): return (f'<path d="M20,30 L28,8 L42,22 L58,22 L72,8 L80,30 C88,60 80,92 50,92 C20,92 12,60 20,30Z" fill="{f["purple"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
                     f'<circle cx="36" cy="40" r="13" fill="#fff" stroke="{K}" stroke-width="3"/><circle cx="64" cy="40" r="13" fill="#fff" stroke="{K}" stroke-width="3"/><circle cx="37" cy="41" r="5" fill="{K}"/><circle cx="63" cy="41" r="5" fill="{K}"/>'
                     f'<path d="M45,52 L55,52 L50,60Z" fill="{f["gold"]}" stroke="{K}" stroke-width="2.5" stroke-linejoin="round"/>' + H(50, 75, 12, f["pink"], 2.5))
def i_cat(f): return (f'<path d="M18,40 L22,8 L42,26 L58,26 L78,8 L82,40 C88,74 72,92 50,92 C28,92 12,74 18,40Z" fill="{f["orange"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
                     f'<circle cx="37" cy="52" r="4.5" fill="{K}"/><circle cx="63" cy="52" r="4.5" fill="{K}"/>' + H(50, 62, 5, f["pink"], 2) +
                     f'<path d="M44,70 Q50,75 56,70 M8,56 L30,60 M8,68 L30,66 M92,56 L70,60 M92,68 L70,66" fill="none" stroke="{K}" stroke-width="2.2"/>')
def i_puppy(f): return (f'<ellipse cx="50" cy="54" rx="32" ry="34" fill="{f["white"]}" stroke="{K}" stroke-width="3"/><path d="M22,28 C6,30 6,62 16,70 C24,62 26,46 26,36Z M78,28 C94,30 94,62 84,70 C76,62 74,46 74,36Z" fill="{f["brown"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
                       f'<circle cx="62" cy="44" r="10" fill="{f["tan"]}"/><circle cx="38" cy="48" r="4.5" fill="{K}"/><circle cx="62" cy="48" r="4.5" fill="{K}"/><ellipse cx="50" cy="64" rx="7" ry="5" fill="{K}"/>'
                       f'<path d="M50,69 L50,74 M42,75 Q50,82 58,75" fill="none" stroke="{K}" stroke-width="2.5"/>')
def i_crown(f): return (f'<path d="M14,78 L10,30 L32,50 L50,20 L68,50 L90,30 L86,78Z" fill="{f["gold"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><rect x="14" y="74" width="72" height="12" rx="3" fill="{f["gold"]}" stroke="{K}" stroke-width="3"/>'
                       + H(50, 58, 9, f["red"], 2.5) + f'<circle cx="10" cy="28" r="5" fill="{f["pink"]}" stroke="{K}" stroke-width="2.5"/><circle cx="90" cy="28" r="5" fill="{f["pink"]}" stroke="{K}" stroke-width="2.5"/><circle cx="50" cy="17" r="5" fill="{f["pink"]}" stroke="{K}" stroke-width="2.5"/>')
def i_rainbow(f):
    arcs = "".join(f'<path d="M{50 - r},74 A{r},{r} 0 0,1 {50 + r},74" fill="none" stroke="{K}" stroke-width="{w + 5}"/><path d="M{50 - r},74 A{r},{r} 0 0,1 {50 + r},74" fill="none" stroke="{c}" stroke-width="{w}"/>'
                   for r, w, c in [(38, 9, f["red"]), (29, 9, f["gold"]), (20, 9, f["teal"])])
    return arcs + f'<path d="M4,78 C4,66 18,62 22,68 C26,60 40,64 38,76 C38,82 30,84 22,84 L12,84 C6,84 4,82 4,78Z" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M62,78 C62,66 76,62 80,68 C84,60 98,64 96,76 C96,82 88,84 80,84 L70,84 C64,84 62,82 62,78Z" fill="#fff" stroke="{K}" stroke-width="3"/>'
def i_strawberry(f): return (f'<path d="M50,92 C20,72 16,40 30,30 C40,24 60,24 70,30 C84,40 80,72 50,92Z" fill="{f["red"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
                             f'<path d="M30,30 L36,16 L44,26 L50,10 L56,26 L64,16 L70,30 Q50,38 30,30Z" fill="{f["green"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
                             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="1.8" ry="3" fill="#fff" stroke="{K}" stroke-width="1"/>' for x, y in [(38, 46), (50, 50), (62, 46), (42, 62), (58, 62), (50, 74), (34, 58), (66, 58)]))
def i_butterfly(f): return (f'<path d="M50,50 C30,10 4,20 12,42 C16,52 34,54 50,50Z M50,50 C70,10 96,20 88,42 C84,52 66,54 50,50Z" fill="{f["purple"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
                            f'<path d="M50,52 C34,58 18,70 26,82 C34,90 46,74 50,52Z M50,52 C66,58 82,70 74,82 C66,90 54,74 50,52Z" fill="{f["pink"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
                            f'<ellipse cx="50" cy="56" rx="5" ry="22" fill="{f["dark"]}" stroke="{K}" stroke-width="2"/><path d="M48,36 Q42,22 36,20 M52,36 Q58,22 64,20" fill="none" stroke="{K}" stroke-width="2.5"/>' + H(26, 36, 7, f["rose"], 2) + H(74, 36, 7, f["rose"], 2))
def i_mailbox(f): return (f'<rect x="46" y="58" width="8" height="38" fill="{f["brown"]}" stroke="{K}" stroke-width="3"/><path d="M14,62 L14,36 C14,22 26,14 40,14 L72,14 C82,14 88,24 88,36 L88,62Z" fill="{f["red"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
                         f'<path d="M40,14 C52,14 58,24 58,36 L58,62" fill="none" stroke="{K}" stroke-width="3"/><rect x="66" y="22" width="4" height="22" fill="{K}"/><path d="M70,22 L84,22 L84,32 L70,32Z" fill="{f["gold"]}" stroke="{K}" stroke-width="2.5"/>' + H(36, 40, 9, f["pink"], 2.5))
def i_cherry(f): return (f'<path d="M34,70 C38,40 48,24 62,14 M66,66 C64,40 62,26 62,14" fill="none" stroke="{K}" stroke-width="3"/><path d="M62,14 C72,8 84,12 86,20 C76,24 66,22 62,14Z" fill="{f["green"]}" stroke="{K}" stroke-width="3"/>'
                        f'<circle cx="32" cy="74" r="16" fill="{f["red"]}" stroke="{K}" stroke-width="3"/><circle cx="66" cy="72" r="16" fill="{f["red"]}" stroke="{K}" stroke-width="3"/><circle cx="26" cy="68" r="4" fill="#fff" opacity=".7"/><circle cx="60" cy="66" r="4" fill="#fff" opacity=".7"/>')
def i_card(f): return (f'<rect x="20" y="12" width="60" height="78" rx="5" fill="{f["rose"]}" stroke="{K}" stroke-width="3" transform="rotate(-8 50 50)"/>' + H(48, 44, 18, f["red"])
                      + f'<path d="M32,74 L64,70" stroke="{K}" stroke-width="2.5" stroke-linecap="round"/>')
def i_cloud(f): return (f'<path d="M18,70 C6,70 6,50 20,48 C20,30 44,26 50,40 C58,26 82,30 80,50 C94,52 94,70 82,70Z" fill="{f["sky"]}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>' + H(50, 56, 10, f["pink"], 2.5)
                       + "".join(f'<path d="M{x},78 l-3,10" stroke="{K}" stroke-width="2.5" stroke-linecap="round"/>' for x in (32, 50, 68)))
def i_sun(f): return ("".join(f'<line x1="{50 + 30 * math.cos(a)}" y1="{50 + 30 * math.sin(a)}" x2="{50 + 44 * math.cos(a)}" y2="{50 + 44 * math.sin(a)}" stroke="{K}" stroke-width="3" stroke-linecap="round"/>' for a in [i * math.pi / 6 for i in range(12)])
                     + f'<circle cx="50" cy="50" r="25" fill="{f["gold"]}" stroke="{K}" stroke-width="3"/>' + H(41, 47, 4, K, 1) + H(59, 47, 4, K, 1) + f'<path d="M42,58 Q50,64 58,58" fill="none" stroke="{K}" stroke-width="2.5"/>')
def i_bunny(f): return (f'<ellipse cx="36" cy="22" rx="8" ry="20" fill="{f["white"]}" stroke="{K}" stroke-width="3"/><ellipse cx="64" cy="22" rx="8" ry="20" fill="{f["white"]}" stroke="{K}" stroke-width="3"/>'
                       f'<ellipse cx="36" cy="24" rx="3.5" ry="13" fill="{f["pink"]}"/><ellipse cx="64" cy="24" rx="3.5" ry="13" fill="{f["pink"]}"/><circle cx="50" cy="62" r="30" fill="{f["white"]}" stroke="{K}" stroke-width="3"/>'
                       f'<circle cx="40" cy="58" r="4" fill="{K}"/><circle cx="60" cy="58" r="4" fill="{K}"/>' + H(50, 68, 4, f["pink"], 1.5) + f'<path d="M44,76 Q50,80 56,76" fill="none" stroke="{K}" stroke-width="2.2"/>')
def i_chocolate(f): return (H(50, 52, 42, f["red"]) + H(50, 50, 30, f["brown"], 2.5) + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{f["tan"]}" stroke="{K}" stroke-width="2"/>' for x, y in [(38, 40), (62, 40), (50, 58), (38, 52), (62, 52)]))

ICONS = dict(heart=i_heart, envelope=i_envelope, rose=i_rose, cupcake=i_cupcake, teddy=i_teddy, candy=i_candy, balloon=i_balloon, lollipop=i_lollipop, cookie=i_cookie,
             gift=i_gift, star=i_star, bee=i_bee, ladybug=i_ladybug, owl=i_owl, cat=i_cat, puppy=i_puppy, crown=i_crown, rainbow=i_rainbow, strawberry=i_strawberry,
             butterfly=i_butterfly, mailbox=i_mailbox, cherry=i_cherry, card=i_card, cloud=i_cloud, sun=i_sun, bunny=i_bunny, chocolates=i_chocolate)
NAMES = {"chocolates": "CHOCOLATES", "teddy": "TEDDY", "ladybug": "LADYBUG"}


def ic(name, x, y, s, line=False, rot=0):
    f = LINE if line else PAL
    return f'<g class="o" transform="translate({x},{y}) rotate({rot}) scale({s / 100}) translate(-50,-50)">{ICONS[name](f)}</g>'


def page(inner, name=True):
    return f'<div class="page">{"<div class=name>Name: ________________</div>" if name else ""}{inner}<div class="foot">{FOOT}</div></div>'


def title(h, p="", color=None):
    return f'<div class="t"><h1 style="{f"color:{color}" if color else ""}">{h}</h1>{f"<p>{p}</p>" if p else ""}</div>'


def sv(body, vb="0 0 800 1000", style="height:100%;max-width:100%"):
    return f'<svg viewBox="{vb}" style="{style}">{body}</svg>'


def ohearts(seed, n, box, avoid, lo=18, hi=34):
    r = random.Random(seed); out = ""; placed = []; x0, y0, x1, y1 = box; tries = 0
    while len(placed) < n and tries < 3000:
        tries += 1; x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        if any(a < x < c and b < y < d for a, b, c, d in avoid) or any((x - px) ** 2 + (y - py) ** 2 < 80 ** 2 for px, py in placed): continue
        placed.append((x, y)); out += f'<g class="o">{H(x, y, r.uniform(lo, hi), "#fff", 3)}</g>'
    return out


# ---------------- colouring pages ----------------
def ground(y=900): return f'<path d="M30,{y} C200,{y - 30} 330,{y + 10} 420,{y} C540,{y - 12} 660,{y - 35} 770,{y}" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'


def col_teddy(): return ohearts(1, 14, (40, 40, 760, 960), [(130, 180, 670, 900)]) + ic("teddy", 400, 520, 560, True) + f'<g class="o">{H(400, 760, 110, "#fff", 4)}</g>' + ground(930)
def col_owl(): return (ohearts(2, 10, (40, 40, 760, 380), [(160, 140, 640, 900)]) + f'<path d="M40,820 C200,800 600,800 760,830" stroke="{K}" stroke-width="22" stroke-linecap="round" fill="none"/><path d="M40,820 C200,800 600,800 760,830" stroke="#fff" stroke-width="12" stroke-linecap="round" fill="none"/>'
                       + ic("owl", 400, 520, 560, True) + "".join(f'<g class="o">{i_leafy(x, y)}</g>' for x, y in [(120, 800), (640, 812)]))
def i_leafy(x, y): return f'<ellipse cx="{x}" cy="{y - 30}" rx="34" ry="16" transform="rotate(-30 {x} {y - 30})" fill="#fff" stroke="{K}" stroke-width="4"/><ellipse cx="{x + 50}" cy="{y - 26}" rx="34" ry="16" transform="rotate(25 {x + 50} {y - 26})" fill="#fff" stroke="{K}" stroke-width="4"/>'
def col_cat(): return ohearts(3, 12, (40, 40, 760, 960), [(150, 200, 650, 860)]) + ic("cat", 400, 500, 520, True) + ic("heart", 610, 790, 200, True) + ic("heart", 190, 800, 150, True, -15)
def col_puppy(): return ohearts(4, 12, (40, 40, 760, 960), [(120, 160, 680, 880)]) + ic("puppy", 400, 470, 540, True) + ic("balloon", 640, 760, 230, True, 8) + ic("card", 180, 780, 200, True, -6)
def col_bee(): return (ohearts(5, 8, (40, 40, 760, 960), [(120, 160, 680, 900)]) + ic("bee", 380, 460, 520, True) + "".join(ic("rose", x, 840, 190, True, r) for x, r in [(150, -8), (400, 0), (650, 8)])
                       + f'<path d="M640,250 C700,200 740,280 690,320 C650,350 600,330 610,300" fill="none" stroke="{K}" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/>')
def col_ladybug(): return ohearts(6, 10, (40, 40, 760, 960), [(130, 140, 670, 860)]) + ic("ladybug", 400, 500, 540, True) + ic("butterfly", 650, 830, 190, True, 12) + ic("sun", 150, 160, 180, True)
def col_cupcakes(): return (ohearts(7, 10, (40, 40, 760, 300), [(0, 260, 800, 1000)]) + ic("cupcake", 250, 560, 380, True, -4) + ic("cupcake", 560, 600, 380, True, 4)
                            + f'<rect x="60" y="800" width="680" height="40" rx="20" fill="#fff" stroke="{K}" stroke-width="5"/><path d="M110,840 L130,930 L670,930 L690,840" fill="#fff" stroke="{K}" stroke-width="5"/>' + ic("lollipop", 400, 220, 220, True))
def col_balloons(): return (f'<path d="M260,520 C320,700 380,760 400,900 M400,420 C380,700 400,800 400,900 M560,540 C480,700 420,780 400,900" fill="none" stroke="{K}" stroke-width="5"/>'
                            + ic("balloon", 250, 360, 330, True, -12) + ic("balloon", 410, 270, 340, True) + ic("balloon", 570, 380, 320, True, 12) + ic("bunny", 400, 860, 230, True) + ohearts(8, 8, (40, 40, 760, 960), [(100, 80, 720, 980)]))
def col_mailbox(): return ohearts(9, 10, (40, 40, 760, 960), [(120, 120, 680, 900)]) + ic("mailbox", 400, 520, 560, True) + ic("envelope", 640, 240, 200, True, 12) + ic("envelope", 160, 300, 170, True, -14) + ground(905)
def col_rainbow(): return ic("rainbow", 400, 430, 640, True) + ic("sun", 640, 150, 200, True) + ic("cloud", 170, 160, 200, True) + ohearts(10, 8, (40, 650, 760, 960), [(0, 0, 800, 640)]) + ic("cherry", 400, 820, 210, True)
def col_butterflies(): return ic("butterfly", 400, 430, 520, True) + ic("butterfly", 160, 820, 200, True, -14) + ic("butterfly", 640, 830, 200, True, 14) + ohearts(11, 10, (40, 40, 760, 960), [(110, 160, 690, 700), (60, 700, 760, 960)])


def mandala():
    out = f'<circle cx="400" cy="500" r="360" fill="#fff" stroke="{K}" stroke-width="5"/><circle cx="400" cy="500" r="300" fill="#fff" stroke="{K}" stroke-width="4"/>'
    for i in range(12):
        a = i * 30; out += f'<g transform="rotate({a} 400 500)">' + H(400, 265, 34, "#fff", 4) + f'<circle cx="400" cy="185" r="16" fill="#fff" stroke="{K}" stroke-width="4"/></g>'
    for i in range(8):
        a = i * 45 + 22.5; out += f'<g transform="rotate({a} 400 500)"><path d="M400,500 C360,430 360,360 400,330 C440,360 440,430 400,500Z" fill="#fff" stroke="{K}" stroke-width="4"/></g>'
    for i in range(8):
        a = i * 45; out += f'<g transform="rotate({a} 400 500)">' + H(400, 395, 26, "#fff", 4) + "</g>"
    out += f'<circle cx="400" cy="500" r="70" fill="#fff" stroke="{K}" stroke-width="4"/>' + H(400, 503, 48, "#fff", 4)
    return out


COLOUR = [("Beary Happy Valentine's", col_teddy), ("Owl Always Love You", col_owl), ("You're Purr-fect", col_cat), ("You Have My Heart", col_puppy),
          ("Bee Mine", col_bee), ("You Make My Heart Flutter", col_butterflies), ("Love Bug", col_ladybug), ("Sweet Treats", col_cupcakes),
          ("Up, Up and Away", col_balloons), ("Special Delivery", col_mailbox), ("Love Rainbows", col_rainbow), ("Heart Mandala", mandala)]


def colour_page(t, fn):
    return page(f'<div class="t" style="top:0.42in"><h1>{t}</h1></div><div class="box" style="top:1.12in;bottom:0.45in">{sv(fn())}</div>')


# ---------------- word searches ----------------
WS = [("Word Search", "Easy · words go across and down", ["LOVE", "HUG", "KISS", "HEART", "CARD", "ROSE", "FRIEND", "SWEET"], 9, 3, False),
      ("Word Search", "Medium · words go across and down", ["VALENTINE", "CUPID", "ARROW", "CANDY", "FLOWERS", "COOKIE", "LETTER", "PINK", "RED", "SMILE"], 11, 5, False),
      ("Word Search", "Tricky · across, down and diagonal", ["CHOCOLATE", "SPRINKLES", "BALLOON", "TEDDYBEAR", "SWEETHEART", "CUPCAKE", "ENVELOPE", "FEBRUARY", "GLITTER", "CRAFTS", "PARTY", "STICKERS"], 14, 7, True),
      ("Kindness Word Search", "Find the kind words · across, down and diagonal", ["KIND", "SHARE", "CARE", "HELP", "THANKS", "GENTLE", "HAPPY", "LISTEN", "FRIENDS", "PLEASE", "SORRY", "TEAM"], 12, 9, True)]


def ws_svg(g, placed, key=False):
    n = len(g); c = 60; W = n * c
    out = f'<rect x="2" y="2" width="{W - 4}" height="{W - 4}" rx="24" fill="#fff" stroke="{PAL["pink"]}" stroke-width="6"/>'
    if key:
        for w, cells in placed.items():
            (a0, b0), (a1, b1) = cells[0], cells[-1]
            out += f'<line x1="{b0 * c + c / 2}" y1="{a0 * c + c / 2}" x2="{b1 * c + c / 2}" y2="{a1 * c + c / 2}" stroke="{PAL["pink"]}" stroke-width="44" stroke-linecap="round" opacity=".5"/>'
    for a in range(n):
        for b in range(n):
            out += f'<text x="{b * c + c / 2}" y="{a * c + c / 2 + 12}" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="34" fill="{K}">{g[a][b]}</text>'
    return f'<svg viewBox="-10 -10 {W + 20} {W + 20}" style="width:100%">{out}</svg>'


def ws_page(i, key=False):
    t, sub, words, n, seed, diag = WS[i]
    g, placed = wordsearch(words, n, seed, diag)
    for w, cells in placed.items(): assert "".join(g[a][b] for a, b in cells) == w
    wl = "".join(f'<span style="display:inline-flex;align-items:center;gap:0.07in;margin:0.04in 0.15in;font:600 11.5pt Poppins">{sv(H(12, 12, 10, "#fff", 2.2, PAL["red"]), "0 0 24 24", "width:0.2in;height:0.2in")}{w}</span>' for w in words)
    side = {9: 1.35, 11: 1.0, 12: .95, 14: .7}[n]
    return page(title(t + (" · Answers" if key else ""), sub, PAL["purple"]) + f'<div style="position:absolute;left:{side}in;right:{side}in;top:1.4in">{ws_svg(g, placed, key)}</div>'
                f'<div style="position:absolute;left:0.5in;right:0.5in;bottom:0.5in;text-align:center">{wl}</div>', not key)


# ---------------- mazes ----------------
MZ = [("Help Bear Find the Heart", "Easy maze", 8, 9, 4, "teddy", "heart"), ("Deliver the Valentine", "Medium maze", 12, 14, 8, "bee", "mailbox"), ("The Big Love Maze", "Tricky maze", 16, 19, 14, "ladybug", "rose")]


def maze_page(i, key=False):
    t, sub, w, h, seed, a, b = MZ[i]
    walls, path = maze(w, h, seed); c = 50; d = ""
    for (x, y), ws in walls.items():
        X, Y = x * c, y * c
        if "N" in ws and not (x == 0 and y == 0): d += f"M{X},{Y} h{c} "
        if "W" in ws: d += f"M{X},{Y} v{c} "
        if "S" in ws and not (x == w - 1 and y == h - 1): d += f"M{X},{Y + c} h{c} "
        if "E" in ws: d += f"M{X + c},{Y} v{c} "
    sol = ""
    if key:
        pts = " ".join(f"{x * c + c / 2},{y * c + c / 2}" for x, y in path)
        sol = f'<polyline points="{c / 2},{-c} {pts} {(w - .5) * c},{(h + 1) * c}" fill="none" stroke="{PAL["pink"]}" stroke-width="{c * .34}" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>'
    W, Hh = w * c, h * c
    body = (f'{sol}<path d="{d}" stroke="{K}" stroke-width="5" stroke-linecap="round" fill="none"/>' + ic(a, c / 2, -c * 1.7, c * 2.3) + ic(b, W - c / 2, Hh + c * 1.8, c * 2.3))
    return page(title(t + (" · Answer" if key else ""), sub, PAL["teal"]) + f'<div class="box" style="top:1.4in;bottom:0.5in">{sv(body, f"{-c * 1.5} {-c * 3.3} {W + 3 * c} {Hh + c * 6.6}", "width:100%;height:100%")}</div>', not key)


# ---------------- word scramble ----------------
SCR = [("Easy", ["LOVE", "HUG", "PINK", "CARD", "ROSE", "KISS", "BEAR", "CAKE", "BEE", "RED"], 21),
       ("Tricky", ["HEART", "CUPID", "CANDY", "FRIEND", "ARROW", "FLOWER", "SWEET", "LETTER", "COOKIE", "BALLOON"], 33)]


def scramble(w, r):
    s = list(w)
    for _ in range(50):
        r.shuffle(s)
        if "".join(s) != w: return "".join(s)
    return w[::-1]


def scr_page(i):
    lvl, words, seed = SCR[i]; r = random.Random(seed)
    icons = ["heart", "teddy", "card", "envelope", "rose", "cupcake", "bee", "cookie", "balloon", "candy", "lollipop", "gift"]
    rows_ = "".join(f'<div style="display:flex;align-items:center;gap:0.2in;height:0.68in;border-bottom:1.5px dashed #ecd5df">{sv(ic(icons[(k + i * 3) % 12], 50, 50, 90), "0 0 100 100", "width:0.5in;height:0.5in")}'
                    f'<div style="width:2in;font:700 17pt Poppins;letter-spacing:.18em;color:{PAL["purple"]}">{scramble(w, r)}</div><div style="flex:1;border-bottom:2px solid #d9c3cf;height:0.4in"></div></div>' for k, w in enumerate(words))
    return page(title(f"Word Scramble · {lvl}", "Unscramble the letters to make a Valentine's word.", PAL["teal"]) + f'<div style="position:absolute;left:0.8in;right:0.8in;top:1.45in">{rows_}</div>')


# ---------------- bingo ----------------
BINGO = ["heart", "envelope", "rose", "cupcake", "teddy", "candy", "balloon", "lollipop", "cookie", "gift", "star", "bee", "ladybug", "owl", "cat", "puppy",
         "crown", "rainbow", "strawberry", "butterfly", "mailbox", "cherry", "card", "cloud"]


def bingo_svg(pick):
    out = f'<rect x="0" y="0" width="400" height="470" rx="18" fill="{PAL["rose"]}"/><text x="200" y="50" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="{PAL["red"]}">B I N G O</text>'
    k = 0
    for y in range(4):
        for x in range(4):
            X, Y = 20 + x * 90, 70 + y * 95
            out += f'<rect x="{X}" y="{Y}" width="90" height="95" fill="#fff" stroke="{K}" stroke-width="2"/>'
            if (x, y) == (1, 2) or (x, y) == (2, 1):
                out += H(X + 45, Y + 42, 28, PAL["pink"], 2) + f'<text x="{X + 45}" y="{Y + 85}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="13" fill="{PAL["red"]}">FREE</text>'
            else:
                nm = pick[k]; k += 1
                out += ic(nm, X + 45, Y + 40, 62) + f'<text x="{X + 45}" y="{Y + 87}" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="11" fill="{K}">{NAMES.get(nm, nm.upper())}</text>'
    return out


def bingo_pages():
    cards = [random.Random(100 + i).sample(BINGO, 14) for i in range(12)]
    assert len({tuple(sorted(c)) for c in cards}) == 12
    pages = []
    for p in range(3):
        g = "".join(f'<div class="cut" style="width:3.45in;height:4.05in;display:flex;align-items:center;justify-content:center">{sv(bingo_svg(cards[p * 4 + j]), "0 0 400 470", "width:3.3in")}</div>' for j in range(4))
        pages.append(page(title("Valentine Bingo", f"Cards {p * 4 + 1}-{p * 4 + 4} of 12 · cut on the dashed lines") + f'<div style="position:absolute;left:0.75in;right:0.75in;top:1.35in;display:grid;grid-template-columns:1fr 1fr;gap:0.12in;justify-items:center">{g}</div>', False))
    calls = "".join(f'<div class="cut" style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:1.45in">{sv(ic(n, 50, 50, 92), "0 0 100 100", "width:0.85in;height:0.85in")}'
                    f'<div style="font:700 9pt Poppins;margin-top:2pt">{NAMES.get(n, n.upper())}</div></div>' for n in BINGO)
    pages.append(page(title("Bingo Calling Cards", "Cut out, pop in a bowl and call them out one by one. Use candy hearts as markers!") +
                      f'<div style="position:absolute;left:0.6in;right:0.6in;top:1.4in;display:grid;grid-template-columns:repeat(4,1fr)">{calls}</div>', False))
    return pages


# ---------------- I spy ----------------
ISPY = [("heart", 7), ("teddy", 3), ("cupcake", 5), ("envelope", 4), ("balloon", 6), ("bee", 2), ("lollipop", 4), ("star", 5)]


def ispy():
    r = random.Random(77); items = [n for n, c in ISPY for _ in range(c)]; r.shuffle(items); placed = []; out = ""
    for n in items:
        for _ in range(4000):
            x, y = r.uniform(70, 730), r.uniform(70, 660)
            if all((x - a) ** 2 + (y - b) ** 2 > 92 ** 2 for a, b in placed): break
        placed.append((x, y)); out += ic(n, x, y, 82, False, r.uniform(-25, 25))
    assert len(placed) == sum(c for _, c in ISPY)
    tab = "".join(f'<g transform="translate({60 + (k % 4) * 180},{760 + (k // 4) * 110})">{ic(n, 30, 30, 62)}<rect x="74" y="8" width="62" height="46" rx="8" fill="#fff" stroke="{K}" stroke-width="2.5"/></g>' for k, (n, c) in enumerate(ISPY))
    return page(title("I Spy Valentine's", "Count each picture and write how many you can find.", PAL["purple"]) +
                f'<div class="box" style="top:1.35in;bottom:0.45in">{sv(f"<rect x=10 y=10 width=780 height=700 rx=30 fill=#fff7fa stroke={PAL["pink"]} stroke-width=5 />" + out + tab, "0 0 800 1000")}</div>')


# ---------------- colour by number ----------------
HEART_GRID = ["0011100111000", "0122211222100", "1223322332210", "1233333333210", "1233344333210", "1233344433210", "0123334433210", "0012333332100", "0001233321000", "0000123210000", "0000012100000", "0000001000000"]


def cbn(page_no):
    cols = {1: PAL["red"], 2: PAL["pink"], 3: PAL["rose"], 4: PAL["gold"], 0: PAL["sky"]}
    names = {1: "RED", 2: "PINK", 3: "LIGHT PINK", 4: "YELLOW", 0: "LIGHT BLUE"}
    r = random.Random(500 + page_no); cell = 56; out = ""
    for y, row in enumerate(HEART_GRID):
        for x, ch in enumerate(row):
            v = int(ch); X, Y = x * cell, y * cell
            if page_no == 1:
                lab = str(v if v else 5)
            else:
                tot = v if v else 5; a = r.randint(0, tot); lab = f"{a}+{tot - a}"
            out += f'<rect x="{X}" y="{Y}" width="{cell}" height="{cell}" fill="#fff" stroke="{K}" stroke-width="2"/><text x="{X + cell / 2}" y="{Y + cell / 2 + 7}" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="{19 if page_no == 1 else 15}" fill="{K}">{lab}</text>'
    W = len(HEART_GRID[0]) * cell; Hh = len(HEART_GRID) * cell
    key = "".join(f'<g transform="translate({40 + k * 150},{Hh + 40})"><rect width="44" height="44" rx="8" fill="{cols[v]}" stroke="{K}" stroke-width="2"/><text x="54" y="20" font-family="Poppins" font-weight="700" font-size="20" fill="{K}">{v if v else 5}</text>'
                  f'<text x="54" y="40" font-family="Poppins" font-size="12" fill="{K}">{names[v]}</text></g>' for k, v in enumerate([1, 2, 3, 4, 0]))
    t = "Colour by Number" if page_no == 1 else "Colour by Adding"
    sub = "Colour each square to match the number. What picture appears?" if page_no == 1 else "Add the numbers, then colour the square to match the answer."
    return page(title(t, sub, PAL["purple"]) + f'<div class="box" style="top:1.45in;bottom:0.5in">{sv(out + key, f"-10 -10 {W + 20} {Hh + 120}", "width:100%")}</div>')


# ---------------- dot to dot ----------------
def heart_pts(n, cx, cy, s):
    raw = []
    for i in range(4000):
        t = 2 * math.pi * i / 4000
        x = 16 * math.sin(t) ** 3; y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        raw.append((cx + x * s, cy - y * s))
    seg = [math.dist(raw[i], raw[i + 1]) for i in range(len(raw) - 1)]; tot = sum(seg); pts = [raw[0]]; acc = 0; k = 1
    for i, d in enumerate(seg):
        acc += d
        if k < n and acc >= tot * k / n: pts.append(raw[i + 1]); k += 1
    return pts


def dots(pts, col=None):
    o = ""
    for i, (x, y) in enumerate(pts):
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{K}"/><text x="{x + 11:.0f}" y="{y - 9:.0f}" font-family="Poppins" font-weight="600" font-size="22" fill="{col or PAL["red"]}">{i + 1}</text>'
    return o


def dot_pages():
    p1 = heart_pts(30, 400, 470, 22)
    bal = [(400 + 170 * math.cos(math.radians(a)), 330 + 200 * math.sin(math.radians(a))) for a in range(120, 420, 20)]
    bal = bal + [(420, 545), (440, 580), (360, 580), (380, 545)]
    b1 = page(title("Dot to Dot", "Join the dots from 1 to 30, then back to 1. Colour it in!", PAL["red"]) + f'<div class="box" style="top:1.45in;bottom:0.5in">{sv(dots(p1) + ohearts(13, 6, (40, 820, 760, 980), []))}</div>')
    b2 = page(title("Dot to Dot", "Join 1 to 19, then back to 1. Add a string and a message!", PAL["red"]) + f'<div class="box" style="top:1.45in;bottom:0.5in">{sv(dots(bal, PAL["purple"]) + ic("bunny", 160, 860, 200, True) + ic("bee", 640, 860, 180, True))}</div>')
    return [b1, b2]


# ---------------- tracing ----------------
def trace_page(words, sub):
    rows_ = ""
    for w in words:
        rows_ += (f'<div style="height:1.12in;position:relative;margin-bottom:0.1in"><div style="position:absolute;left:0;right:0;top:0.1in;border-top:1.5px solid #e3cbd5"></div><div style="position:absolute;left:0;right:0;top:0.52in;border-top:1.5px dashed #ead8e0"></div>'
                  f'<div style="position:absolute;left:0;right:0;top:0.94in;border-top:1.5px solid #e3cbd5"></div>'
                  f'<svg viewBox="0 0 1000 120" style="position:absolute;left:0;top:0;width:100%;height:1.12in"><text x="10" y="104" font-family="Poppins" font-weight="600" font-size="118" letter-spacing="8" fill="none" stroke="{K}" stroke-width="2.4" stroke-dasharray="7 7">{w if len(w) > 5 else w + " " + w}</text></svg></div>')
    return page(title("Trace the Words", sub, PAL["teal"]) + f'<div style="position:absolute;left:0.7in;right:0.7in;top:1.5in">{rows_}</div>')


# ---------------- writing / drawing prompts ----------------
def lines(n, gap=0.42): return "".join(f'<div class="ln" style="height:{gap}in"></div>' for _ in range(n))


def things_i_love():
    boxes = "".join(f'<div style="border:2.5px solid {PAL["pink"]};border-radius:18px;height:2.55in;position:relative"><div style="position:absolute;left:0.12in;right:0.12in;bottom:0.1in;border-bottom:1.5px solid #e3cbd5;font:9pt Poppins;color:#9b8893">I love ...</div></div>' for _ in range(6))
    return page(title("Things I Love", "Draw six things you love and write their names.") + f'<div style="position:absolute;left:0.7in;right:0.7in;top:1.45in;display:grid;grid-template-columns:1fr 1fr;gap:0.16in">{boxes}</div>')


def love_letter():
    return page(title("A Love Note", "Write a letter to someone special: a parent, friend, grandparent or teacher.") +
                f'<div style="position:absolute;left:0.9in;right:0.9in;top:1.55in;border:3px solid {PAL["rose"]};border-radius:24px;padding:0.3in 0.4in"><div style="font:600 13pt Poppins">Dear ________________,</div>{lines(12, 0.46)}'
                f'<div style="font:600 13pt Poppins;margin-top:0.2in">Love from ________________</div></div>' + f'<div style="position:absolute;right:0.6in;bottom:0.5in">{sv(ic("envelope", 50, 50, 100), "0 0 100 100", "width:1.1in")}</div>')


def all_about():
    q = ["My Valentine's name is", "They are special because", "We like to", "Their favourite colour is", "I would give them", "They make me smile when"]
    rows_ = "".join(f'<div style="font:600 11pt Poppins;color:{PAL["purple"]};margin-top:0.16in">{x}</div>{lines(1, 0.42)}' for x in q)
    return page(title("All About My Valentine", "Draw your Valentine in the frame and finish the sentences.") +
                f'<div style="position:absolute;left:0.8in;right:0.8in;top:1.45in"><div style="height:3.2in;border:3px solid {PAL["pink"]};border-radius:24px;display:flex;align-items:center;justify-content:center">'
                f'{sv(H(200, 160, 120, "none", 3, "#f3d6e0", "stroke-dasharray=\'10 10\'"), "0 0 400 300", "height:3in")}</div>{rows_}</div>')


def acrostic():
    rows_ = "".join(f'<div style="display:flex;align-items:flex-end;gap:0.2in;height:1.3in"><div style="font:700 64pt/1 Poppins;color:{c};width:1in;text-align:center">{L}</div><div style="flex:1;border-bottom:2px solid #e3cbd5;height:0.6in"></div></div>'
                    for L, c in zip("LOVE", [PAL["red"], PAL["pink"], PAL["purple"], PAL["teal"]]))
    return page(title("LOVE Poem", "Write a word or sentence that starts with each letter.") + f'<div style="position:absolute;left:0.9in;right:0.9in;top:1.7in">{rows_}</div>'
                f'<div style="position:absolute;left:0.9in;right:0.9in;bottom:0.7in;font:10pt Poppins;color:#9b8893;text-align:center">Example: L is for Laughing with my friends</div>')


KIND = ["Give someone a compliment", "Share a toy or a snack", "Help at home without being asked", "Make a card for a friend", "Say thank you to a teacher", "Play with someone new",
        "Draw a picture for a grandparent", "Hold the door open", "Tidy up a mess you didn't make", "Tell a joke to make someone laugh", "Read a story to someone",
        "Write a kind note in a lunchbox", "Help a friend who is stuck", "Give a big hug to someone you love"]


def kindness():
    cells = "".join(f'<div style="border:2.5px solid {PAL["pink"] if i % 2 == 0 else PAL["teal"]};border-radius:14px;height:1.18in;padding:0.08in;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center">'
                    f'<div style="font:700 15pt Poppins;color:{PAL["red"]}">{i + 1}</div><div style="font:9pt/1.3 Poppins">{t}</div>{sv(H(12, 12, 10, "#fff", 2, K), "0 0 24 24", "width:0.22in;height:0.22in")}</div>' for i, t in enumerate(KIND))
    return page(title("14 Days of Kindness", "Do one kind thing every day from February 1st to 14th. Colour the heart when you've done it!") +
                f'<div style="position:absolute;left:0.6in;right:0.6in;top:1.5in;display:grid;grid-template-columns:repeat(4,1fr);gap:0.14in">{cells}</div>')


# ---------------- maths ----------------
ADD = [(2, 3), (4, 1), (3, 3), (5, 2), (1, 6), (4, 4), (2, 5), (6, 3)]


def add_page():
    def grp(n, nm): return "".join(ic(nm, 14 + (k % 3) * 26, 13 + (k // 3) * 26, 24) for k in range(n))
    rows_ = ""
    for k, (a, b) in enumerate(ADD):
        nm = ["heart", "cupcake", "teddy", "star"][k % 4]
        rows_ += (f'<div style="display:flex;align-items:center;gap:0.12in;height:1.0in;border-bottom:1.5px dashed #ecd5df">{sv(grp(a, nm), "0 0 80 54", "width:1.3in;height:0.88in")}<div style="font:700 22pt Poppins;color:{PAL["purple"]}">+</div>'
                  f'{sv(grp(b, nm), "0 0 80 54", "width:1.3in;height:0.88in")}<div style="font:700 22pt Poppins;color:{PAL["purple"]}">=</div><div style="width:0.7in;height:0.62in;border:2.5px solid {PAL["pink"]};border-radius:12px"></div>'
                  f'<div style="flex:1;font:600 14pt Poppins;color:#b9a9b3;text-align:right">{a} + {b} = ___</div></div>')
    return page(title("Heart Adding", "Count the pictures, add them together and write the answer.", PAL["teal"]) + f'<div style="position:absolute;left:0.9in;right:0.9in;top:1.45in">{rows_}</div>')


GRAPH = [("heart", 6), ("candy", 4), ("cookie", 3), ("star", 5)]


def graph_page():
    r = random.Random(91); items = [n for n, c in GRAPH for _ in range(c)]; r.shuffle(items); placed = []; scat = ""
    for n in items:
        for _ in range(3000):
            x, y = r.uniform(60, 740), r.uniform(50, 330)
            if all((x - a) ** 2 + (y - b) ** 2 > 78 ** 2 for a, b in placed): break
        placed.append((x, y)); scat += ic(n, x, y, 66, False, r.uniform(-20, 20))
    g = f'<rect x="10" y="10" width="780" height="360" rx="24" fill="#fff7fa" stroke="{PAL["pink"]}" stroke-width="4"/>{scat}'
    for k, (n, c) in enumerate(GRAPH):
        X = 150 + k * 150; g += ic(n, X + 50, 935, 70)
        for lvl in range(8): g += f'<rect x="{X}" y="{860 - (lvl + 1) * 54}" width="100" height="54" fill="#fff" stroke="{K}" stroke-width="2"/>'
    for lvl in range(8): g += f'<text x="128" y="{860 - lvl * 54 - 18}" text-anchor="end" font-family="Poppins" font-weight="600" font-size="22" fill="{K}">{lvl + 1}</text>'
    return page(title("Count and Graph", "Count each kind of treat, then colour one box for each one you find.", PAL["teal"]) + f'<div class="box" style="top:1.4in;bottom:0.45in">{sv(g, "0 0 800 990")}</div>')


PAT = [["heart", "star", "heart", "star", "heart"], ["cupcake", "cupcake", "candy", "cupcake", "cupcake"], ["rose", "bee", "bee", "rose", "bee"], ["teddy", "heart", "balloon", "teddy", "heart"],
       ["cookie", "cookie", "lollipop", "lollipop", "cookie"], ["envelope", "card", "envelope", "card", "envelope"]]
PAT_ANS = ["star", "candy", "bee", "balloon", "cookie", "card"]


def pattern_page():
    rows_ = "".join(f'<div style="display:flex;align-items:center;gap:0.12in;height:1.22in;border-bottom:1.5px dashed #ecd5df">' + "".join(sv(ic(n, 50, 50, 90), "0 0 100 100", "width:0.85in;height:0.85in") for n in p)
                    + f'<div style="width:0.95in;height:0.95in;border:3px dashed {PAL["purple"]};border-radius:16px;display:flex;align-items:center;justify-content:center;font:700 26pt Poppins;color:#d9c8ef">?</div></div>' for p in PAT)
    return page(title("What Comes Next?", "Look at the pattern and draw what comes next in the box.", PAL["teal"]) + f'<div style="position:absolute;left:0.75in;right:0.75in;top:1.45in">{rows_}</div>')


# ---------------- crafts ----------------
CARDS = [("You're Bee-autiful", "bee"), ("Owl Be Your Friend", "owl"), ("Beary Best Friend", "teddy"), ("You Make Life Sweet", "cupcake"),
         ("I Like You a Latte... of Hearts", "heart"), ("You're Purr-fect", "cat"), ("Have a Berry Happy Valentine's", "strawberry"), ("Cherry-ish Our Friendship", "cherry")]


def cards_pages():
    out = []
    for p in range(2):
        cs = "".join(f'<div class="cut" style="height:4.4in;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:0.25in 0.2in 0.2in">'
                     f'<div style="font:700 15pt/1.15 Poppins;color:{PAL["red"]};text-align:center">{t}</div>{sv(ic(n, 50, 50, 96, True), "0 0 100 100", "width:2.3in;height:2.3in")}'
                     f'<div style="width:100%;font:10pt Poppins;color:#6d5a66;line-height:2">To: ______________________<br>From: ____________________</div></div>' for t, n in CARDS[p * 4:p * 4 + 4])
        out.append(page(title("Colour-In Valentine Cards", "Colour, cut on the dashed lines and give to your friends.") + f'<div style="position:absolute;left:0.6in;right:0.6in;top:1.3in;display:grid;grid-template-columns:1fr 1fr">{cs}</div>', False))
    return out


def bookmarks():
    bm = [("READ", "owl"), ("LOVE TO READ", "teddy"), ("BOOKWORM", "ladybug"), ("HAPPY", "bunny")]
    cs = "".join(f'<div class="cut" style="height:8.4in;display:flex;flex-direction:column;align-items:center;justify-content:space-around;padding:0.2in 0.1in">'
                 f'{sv(ic(n, 50, 50, 96, True), "0 0 100 100", "width:1.4in;height:1.4in")}<div style="font:700 17pt Poppins;color:{K};writing-mode:vertical-rl;transform:rotate(180deg);letter-spacing:.08em">{t}</div>'
                 f'{sv(H(50, 50, 40, "#fff", 2.5) + H(50, 50, 24, "#fff", 2.5), "0 0 100 100", "width:0.8in")}</div>' for t, n in bm)
    return page(title("Colour-In Bookmarks", "Colour, cut out and use in your favourite book.") + f'<div style="position:absolute;left:0.75in;right:0.75in;top:1.35in;display:grid;grid-template-columns:repeat(4,1fr)">{cs}</div>', False)


def crown():
    pts = "0,250 0,80 90,170 180,40 270,170 360,20 450,170 540,40 630,170 720,80 720,250"
    body = f'<polygon points="{pts}" fill="#fff" stroke="{K}" stroke-width="5" stroke-linejoin="round" stroke-dasharray="14 9"/>'
    body += "".join(f'<g class="o">{H(x, 205, 28, "#fff", 4)}</g>' for x in (90, 270, 450, 630)) + "".join(f'<circle cx="{x}" cy="{y - 4}" r="16" fill="#fff" stroke="{K}" stroke-width="4"/>' for x, y in [(180, 60), (360, 40), (540, 60)])
    band = f'<rect x="0" y="0" width="720" height="120" fill="#fff" stroke="{K}" stroke-width="5" stroke-dasharray="14 9"/>' + "".join(f'<g class="o">{H(60 + k * 100, 60, 24, "#fff", 4)}</g>' for k in range(7))
    return page(title("Valentine Crown", "Colour both pieces, cut them out and tape the band to the crown to fit your head.") +
                f'<div style="position:absolute;left:0.5in;right:0.5in;top:1.6in">{sv(body, "-10 0 740 260", "width:100%")}<div style="height:0.5in"></div>{sv(band, "-10 -10 740 140", "width:100%")}'
                f'<div style="text-align:center;font:9pt Poppins;color:#9b8893;margin-top:0.2in">Tip: print on card stock. Add a second band if your head needs more room.</div></div>')


def box_decor():
    items = ["heart", "envelope", "teddy", "rose", "cupcake", "bee", "owl", "balloon", "star"]
    g = "".join(f'<div class="cut" style="display:flex;align-items:center;justify-content:center;height:2.35in">{sv(ic(n, 50, 50, 96, True), "0 0 100 100", "width:2in;height:2in")}</div>' for n in items)
    return page(title("Card Box Decorations", "Colour, cut and stick on your Valentine's card box or mailbox.") +
                f'<div style="position:absolute;left:0.6in;right:0.6in;top:1.4in;display:grid;grid-template-columns:repeat(3,1fr)">{g}</div>' +
                f'<div style="position:absolute;left:0.6in;right:0.6in;bottom:0.55in;border:2.5px dashed {PAL["pink"]};border-radius:14px;height:0.75in;display:flex;align-items:center;justify-content:center;font:700 20pt Poppins;color:#e8c5d3;letter-spacing:.1em">NAME: ____________</div>', False)


def ttt():
    one = (f'<line x1="133" y1="10" x2="133" y2="390" stroke="{K}" stroke-width="8" stroke-linecap="round"/><line x1="266" y1="10" x2="266" y2="390" stroke="{K}" stroke-width="8" stroke-linecap="round"/>'
           f'<line x1="10" y1="133" x2="390" y2="133" stroke="{K}" stroke-width="8" stroke-linecap="round"/><line x1="10" y1="266" x2="390" y2="266" stroke="{K}" stroke-width="8" stroke-linecap="round"/>')
    gs = "".join(sv(one, "0 0 400 400", "width:3in;height:3in") for _ in range(4))
    return page(title("Hearts and Kisses", "Tic-tac-toe for two players. One draws hearts, the other draws X kisses.") +
                f'<div style="position:absolute;left:0.9in;right:0.9in;top:1.6in;display:grid;grid-template-columns:1fr 1fr;gap:0.45in;justify-items:center">{gs}</div>'
                f'<div style="position:absolute;left:0;right:0;bottom:0.65in;display:flex;justify-content:center;gap:0.3in;align-items:center">{sv(H(50, 50, 40, PAL["pink"]), "0 0 100 100", "width:0.6in")}'
                f'<div style="font:700 24pt Poppins;color:{PAL["purple"]}">vs</div><div style="font:700 38pt Poppins;color:{PAL["red"]}">X</div></div>')


def love_monster():
    parts = [("BODY", ["Heart", "Circle", "Tall oval", "Cloud", "Square", "Star"]), ("EYES", ["1 big eye", "2 eyes", "3 eyes", "Heart eyes", "Sleepy eyes", "5 eyes"]),
             ("MOUTH", ["Big smile", "Fangs", "Tongue out", "Kissy lips", "Open O", "Teeth grin"]), ("ARMS", ["2 arms", "4 arms", "Wings", "Tentacles", "Tiny arms", "Holding a heart"]),
             ("EXTRA", ["Horns", "Antennae", "Hair tuft", "Spots", "Bow", "Crown"])]
    tbl = "<table style='width:100%;border-collapse:collapse'><tr><td></td>" + "".join(f"<td style='text-align:center;font:700 10pt Poppins;color:{PAL['red']};padding:4pt'>{p}</td>" for p, _ in parts) + "</tr>"
    for d in range(6):
        tbl += f"<tr><td style='border:1.5px solid #ecd5df;text-align:center;font:700 16pt Poppins;color:{PAL['purple']};width:0.5in'>{d + 1}</td>" + "".join(f"<td style='border:1.5px solid #ecd5df;font:9pt Poppins;padding:5pt;text-align:center'>{o[d]}</td>" for _, o in parts) + "</tr>"
    tbl += "</table>"
    return page(title("Roll a Love Monster", "Roll a dice for each column and draw your monster in the box. Give it a name!") +
                f'<div style="position:absolute;left:0.6in;right:0.6in;top:1.45in">{tbl}<div style="margin-top:0.2in;height:4.6in;border:3px solid {PAL["pink"]};border-radius:24px;position:relative">'
                f'<div style="position:absolute;left:0.2in;bottom:0.15in;font:600 11pt Poppins;color:#9b8893">My monster is called ______________________</div></div></div>')


def symmetry():
    def half(cx, cy, sc, name):
        f = LINE; full = ic(name, 0, 0, 100, True)
        return (f'<g transform="translate({cx},{cy}) scale({sc})"><clipPath id="c{name}"><rect x="-60" y="-60" width="60" height="120"/></clipPath><g clip-path="url(#c{name})">{full}</g>'
                f'<line x1="0" y1="-58" x2="0" y2="58" stroke="#c9a9b8" stroke-width="1.5" stroke-dasharray="4 4" class="o"/></g>')
    body = half(200, 260, 3.2, "heart") + half(600, 260, 3.2, "butterfly") + half(200, 720, 3.2, "owl") + half(600, 720, 3.2, "cupcake")
    return page(title("Draw the Other Half", "Finish each picture so both sides match, then colour it in.", PAL["purple"]) + f'<div class="box" style="top:1.45in;bottom:0.5in">{sv(body, "0 0 800 1000")}</div>')


WYR = [("Get a card with a joke", "get a card with a poem"), ("Eat a heart cookie", "eat a cupcake"), ("Have a pet bear", "have a pet owl"), ("Wear pink all day", "wear red all day"),
       ("Make 20 cards", "receive 20 cards"), ("Fly in a heart balloon", "ride a giant ladybug"), ("Give a big hug", "give a high five"), ("Have candy hearts for lunch", "chocolate for breakfast")]


def would_rather():
    rows_ = "".join(f'<div style="display:flex;align-items:center;gap:0.12in;height:0.98in;border-bottom:1.5px dashed #ecd5df"><div style="flex:1;border:2.5px solid {PAL["pink"]};border-radius:14px;padding:0.1in;text-align:center;font:600 10.5pt Poppins">{a}</div>'
                    f'<div style="font:700 11pt Poppins;color:{PAL["purple"]}">OR</div><div style="flex:1;border:2.5px solid {PAL["teal"]};border-radius:14px;padding:0.1in;text-align:center;font:600 10.5pt Poppins">{b[0].upper() + b[1:]}</div></div>' for a, b in WYR)
    return page(title("Would You Rather?", "Circle your choice, then ask a friend or your family!") + f'<div style="position:absolute;left:0.8in;right:0.8in;top:1.45in">{rows_}</div>')


def certificate():
    return page(f'<div style="position:absolute;inset:0.5in;border:8px double {PAL["pink"]};border-radius:30px"></div><div style="position:absolute;left:0.9in;right:0.9in;top:1.2in;text-align:center">'
                f'{sv(ic("crown", 50, 50, 100), "0 0 100 100", "width:1.4in;margin:0 auto")}<div style="font:700 15pt Poppins;letter-spacing:.3em;color:{PAL["purple"]};margin-top:0.2in">CERTIFICATE</div>'
                f'<div style="font:700 40pt/1.1 Poppins;color:{PAL["red"]};margin-top:0.1in">Kindest Heart Award</div><div style="font:12pt Poppins;color:#6d5a66;margin-top:0.4in">This award goes to</div>'
                f'<div style="border-bottom:2.5px solid {K};height:0.7in;margin:0 0.6in"></div><div style="font:11pt/1.6 Poppins;color:#6d5a66;margin-top:0.35in">for spreading kindness, sharing smiles<br>and being a wonderful friend this Valentine\'s Day.</div>'
                f'<div style="display:flex;justify-content:space-between;margin:0.9in 0.4in 0;font:10pt Poppins;color:#6d5a66"><div style="border-top:2px solid {K};width:2.3in;padding-top:4pt">Signed</div><div style="border-top:2px solid {K};width:2.3in;padding-top:4pt">Date</div></div></div>'
                f'<div style="position:absolute;left:0.8in;bottom:0.85in">{sv(ic("teddy", 50, 50, 100), "0 0 100 100", "width:1.2in")}</div><div style="position:absolute;right:0.8in;bottom:0.85in">{sv(ic("balloon", 50, 50, 100), "0 0 100 100", "width:1.1in")}</div>', False)


def answers_misc():
    scr = "".join(f'<div style="font:9.5pt Poppins;line-height:1.7"><b>{lvl}:</b> {", ".join(w)}</div>' for lvl, w, _ in SCR)
    isp = ", ".join(f"{NAMES.get(n, n)} {c}" for n, c in ISPY)
    grp = ", ".join(f"{n} {c}" for n, c in GRAPH)
    add = ", ".join(f"{a}+{b}={a + b}" for a, b in ADD)
    pat = ", ".join(f"{i + 1}. {a}" for i, a in enumerate(PAT_ANS))
    blk = lambda h, b: f'<div style="border:2.5px solid {PAL["rose"]};border-radius:16px;padding:0.15in 0.2in;margin-bottom:0.15in"><div style="font:700 12pt Poppins;color:{PAL["red"]}">{h}</div><div style="font:9.5pt/1.7 Poppins">{b}</div></div>'
    return page(title("Answers", "Word scrambles, I spy, count and graph, adding and patterns") + f'<div style="position:absolute;left:0.8in;right:0.8in;top:1.45in">'
                + blk("Word Scramble", scr) + blk("I Spy Valentine's", isp) + blk("Count and Graph", grp) + blk("Heart Adding", add) + blk("What Comes Next?", pat)
                + blk("Colour by Number / Adding", "A big red heart with a yellow centre, on a light blue background.") + "</div>", False)


def cover():
    chips = ["12 colouring pages", "Word searches", "Mazes", "Bingo", "Maths", "Cards to colour", "Answer keys"]
    ch = "".join(f'<div style="border:2px solid {PAL["pink"]};border-radius:20px;padding:4pt 11pt;font:600 9.5pt Poppins;color:{PAL["red"]};background:#fff">{c}</div>' for c in chips)
    ring = "".join(ic(n, 400 + 330 * math.cos(math.radians(a)), 560 + 300 * math.sin(math.radians(a)), 120, False, (a % 40) - 20) for n, a in zip(
        ["teddy", "bee", "owl", "cupcake", "ladybug", "balloon", "cat", "puppy", "rose", "mailbox", "heart", "butterfly"], range(0, 360, 30)))
    mid = f'<rect x="150" y="380" width="500" height="380" rx="40" fill="#fff" stroke="{PAL["pink"]}" stroke-width="6"/>' + H(400, 560, 120, PAL["rose"], 0)
    return page(f'<div style="position:absolute;inset:0;background:#fff4f7"></div><div style="position:absolute;left:0;right:0;top:0.6in;text-align:center"><div style="font:700 10pt Poppins;letter-spacing:.38em;color:{PAL["purple"]}">PRINTABLE · AGES 4-9 · 60 PAGES</div>'
                f'<div style="font:700 50pt/1 Poppins;color:{PAL["red"]};margin-top:0.12in">Valentine\'s Day</div><div style="font:700 34pt/1.1 Poppins;color:{K}">Activity Pack</div>'
                f'<div style="display:flex;flex-wrap:wrap;gap:6pt;justify-content:center;margin:12pt 0.9in 0">{ch}</div></div>'
                f'<div style="position:absolute;left:0.3in;right:0.3in;top:3.5in;bottom:0.4in">{sv(mid + ring + f"<text x=400 y=545 text-anchor=middle font-family=Poppins font-weight=700 font-size=46 fill={PAL["red"]}>For home</text><text x=400 y=605 text-anchor=middle font-family=Poppins font-weight=700 font-size=46 fill={PAL["red"]}>&amp; classroom</text>", "0 160 800 800", "width:100%;height:100%")}</div>', False)


def guide():
    sec = [("Colour & create", "12 colouring pages, cards, bookmarks, a crown, card box decorations, draw the other half, roll a love monster"),
           ("Puzzles", "4 word searches, 3 mazes, 2 word scrambles, I spy, 2 dot-to-dots, hearts and kisses (tic-tac-toe)"),
           ("Learn", "2 tracing pages, LOVE poem, love note, all about my Valentine, things I love, 14 days of kindness, adding, count and graph, patterns, colour by number and by adding"),
           ("Party", "Valentine bingo with 12 different cards and calling cards, would you rather, Kindest Heart award"),
           ("Answers", "Every word search, maze, scramble and counting page has an answer key at the back")]
    s = "".join(f'<div style="border:2.5px solid {PAL["rose"]};border-radius:16px;padding:0.14in 0.2in;margin-bottom:0.14in"><div style="font:700 13pt Poppins;color:{PAL["red"]}">{a}</div><div style="font:10pt/1.55 Poppins;color:#5c4a55">{b}</div></div>' for a, b in sec)
    return page(title("Hello, Grown-Ups!", "A few tips before you print") + f'<div style="position:absolute;left:0.8in;right:0.8in;top:1.4in">{s}'
                f'<div style="font:10pt/1.7 Poppins;color:#5c4a55;margin-top:0.1in">Print at 100% / actual size. Card stock works best for bingo cards, bookmarks, the crown and Valentine cards. '
                f'Pages are black-and-white friendly except the bingo, I spy and graph pages, which look best in colour. Print as many copies as you need for your family or class.</div></div>', False)


def build():
    pages = [cover(), guide()] + [colour_page(t, fn) for t, fn in COLOUR]
    pages += [ws_page(i) for i in range(4)] + [maze_page(i) for i in range(3)] + [scr_page(0), scr_page(1)] + bingo_pages() + [ispy(), cbn(1), cbn(2)] + dot_pages()
    pages += [trace_page(["LOVE", "HUG", "KIND", "CARD", "ROSE", "SMILE"], "Trace each word, then try it on your own."),
              trace_page(["HEART", "SHARE", "FRIEND", "SWEET", "HAPPY", "BE MINE"], "Trace each word, then try it on your own.")]
    pages += [things_i_love(), love_letter(), all_about(), acrostic(), kindness(), add_page(), graph_page(), pattern_page()] + cards_pages()
    pages += [bookmarks(), crown(), box_decor(), ttt(), love_monster(), symmetry(), would_rather(), certificate()]
    pages += [ws_page(i, True) for i in range(4)] + [maze_page(i, True) for i in range(3)] + [answers_misc()]
    return CSS, pages


if __name__ == "__main__":
    out = sys.argv[1]; name = "kids-valentines-day-activity-pack"
    css, pages = build()
    for size in ("letter", "a4"):
        render(css, pages, size, f"{out}/{name}-{'US-Letter' if size == 'letter' else 'A4'}.pdf")
    print(name, len(pages), "pages")
