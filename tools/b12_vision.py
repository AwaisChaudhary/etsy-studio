"""2027 Vision Board Kit Printable (batch 12, lane b/d): 25 pages, US Letter + A4, all artwork original (SVG/CSS).
Reflection + word of the year + goals by life area + goal breakdown + 12-month focus, 2 board templates, title cut-outs,
200+ cut-out words and phrases (4 pages), 48 affirmation cards, 24 illustrated stickers, 12 landscape 'photo' cards,
bucket list and quarterly check-in."""
import random, sys
sys.path.insert(0, ".")
from render import render

TERRA, SAND, SAGE, ROSE, NAVY, MUST, CREAM, INK, MUTE = "#c8643b", "#f3e6d3", "#8aa58c", "#d89a94", "#23324a", "#d9a441", "#fbf6ee", "#2e2a28", "#8f857c"
PAL = [TERRA, SAGE, ROSE, NAVY, MUST]
CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Poppins, "Liberation Sans", sans-serif; color: #2e2a28; }
.page { width: var(--pw); height: var(--ph); position: relative; overflow: hidden; page-break-after: always; background: #fbf6ee; contain: strict; }
.serif { font-family: Lora, serif; }
.script { font-family: "TeX Gyre Chorus", Lora, serif; }
.blk { font-family: "Archivo Black", Poppins, sans-serif; }
.h { position: absolute; left: 0.6in; right: 0.6in; top: 0.5in; text-align: center; }
.h .k { font-size: 8pt; letter-spacing: .32em; color: #c8643b; font-weight: 600; }
.h .t { font-family: Lora, serif; font-style: italic; font-weight: 700; font-size: 30pt; line-height: 1.05; margin-top: 4pt; }
.h .s { font-size: 9.5pt; color: #7c726a; margin-top: 5pt; }
.box { position: absolute; left: 0.65in; right: 0.65in; }
.lines { background: repeating-linear-gradient(transparent 0 0.31in, #d8ccbd 0.31in 0.32in); }
.card { background: #fff; border-radius: 12px; border: 1.3px solid #e4d6c4; padding: 0.14in; }
.lab { font-size: 7.5pt; letter-spacing: .18em; font-weight: 700; color: #c8643b; }
.cut { outline: 1px dashed rgba(0,0,0,.28); outline-offset: 0; }
.foot { position: absolute; bottom: 0.22in; left: 0; right: 0; text-align: center; font-size: 6.5pt; color: #b9ada1; letter-spacing: .16em; }
svg { display: block; }
"""

def head(k, t, s=""):
    return f'<div class="h"><div class="k">{k}</div><div class="t">{t}</div>{f"<div class=s>{s}</div>" if s else ""}</div>'

def foot(t="2027 VISION BOARD KIT"):
    return f'<div class="foot">PURL &amp; PAPER · {t} · FOR PERSONAL USE</div>'

def page(body, bg=CREAM):
    return f'<div class="page" style="background:{bg}">{body}</div>'

def arch(x, y, w, h, col, op=1):
    return f'<div style="position:absolute;left:{x}in;top:{y}in;width:{w}in;height:{h}in;background:{col};border-radius:{w / 2}in {w / 2}in 0 0;opacity:{op}"></div>'

def label_cut(t, lab=None):
    return f'<span class="lab">{lab}</span>' if lab else ""

# ---------------- illustrations (100 x 100) ----------------
def I(name):
    t, s, r, n, m, k = TERRA, SAGE, ROSE, NAVY, MUST, INK
    d = {
     "coffee": f'<path d="M24 40 H70 V66 Q70 84 52 84 H42 Q24 84 24 66Z" fill="{t}"/><path d="M70 48 Q86 48 84 60 Q82 70 70 68" stroke="{t}" stroke-width="6" fill="none"/><path d="M36 30 q-6 -8 0 -16 M48 30 q-6 -8 0 -16 M60 30 q-6 -8 0 -16" stroke="{s}" stroke-width="3.5" fill="none" stroke-linecap="round"/><rect x="18" y="84" width="60" height="5" rx="2.5" fill="{n}"/>',
     "plane": f'<path d="M14 56 L82 28 Q94 24 92 34 L30 68Z" fill="{n}"/><path d="M48 44 L38 18 L48 16 L64 37Z M34 62 L28 82 L38 82 L48 58Z" fill="{t}"/><path d="M8 78 Q28 86 46 76" stroke="{m}" stroke-width="3" fill="none" stroke-dasharray="4 5"/>',
     "house": f'<path d="M16 50 L50 20 L84 50Z" fill="{t}"/><rect x="24" y="48" width="52" height="38" fill="{SAND}" stroke="{k}" stroke-width="0"/><rect x="44" y="62" width="14" height="24" rx="7" fill="{n}"/><rect x="30" y="56" width="10" height="10" fill="{s}"/><rect x="62" y="56" width="10" height="10" fill="{s}"/><rect x="64" y="24" width="8" height="16" fill="{t}"/>',
     "heart": f'<path d="M50 84 C10 58 14 22 38 22 Q48 22 50 34 Q52 22 62 22 C86 22 90 58 50 84Z" fill="{r}"/><path d="M30 36 Q32 30 38 30" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>',
     "book": f'<path d="M50 30 Q34 20 12 24 V76 Q34 72 50 82Z" fill="{s}"/><path d="M50 30 Q66 20 88 24 V76 Q66 72 50 82Z" fill="{t}"/><path d="M20 36 Q32 34 42 38 M20 46 Q32 44 42 48 M58 38 Q68 34 80 36 M58 48 Q68 44 80 46" stroke="#fff" stroke-width="2.5" fill="none" opacity=".8"/>',
     "dumbbell": f'<rect x="28" y="46" width="44" height="8" rx="4" fill="{k}"/><rect x="14" y="32" width="12" height="36" rx="4" fill="{n}"/><rect x="74" y="32" width="12" height="36" rx="4" fill="{n}"/><rect x="6" y="38" width="8" height="24" rx="3" fill="{t}"/><rect x="86" y="38" width="8" height="24" rx="3" fill="{t}"/>',
     "jar": f'<rect x="30" y="16" width="40" height="10" rx="3" fill="{t}"/><path d="M28 30 Q28 26 32 26 H68 Q72 26 72 30 V82 Q72 88 66 88 H34 Q28 88 28 82Z" fill="#fff" stroke="{n}" stroke-width="3"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{m}" stroke="#b58424" stroke-width="1.5"/>' for x, y in [(40, 78), (54, 80), (62, 70), (46, 66), (56, 56)]) + '<text x="56" y="60" font-size="8" text-anchor="middle" fill="#fff" font-family="Poppins" font-weight="700">$</text>',
     "sun": f'<circle cx="50" cy="50" r="20" fill="{m}"/>' + "".join(f'<rect x="47" y="10" width="6" height="14" rx="3" fill="{t}" transform="rotate({a} 50 50)"/>' for a in range(0, 360, 45)),
     "moon": f'<path d="M62 18 A34 34 0 1 0 82 70 A28 28 0 1 1 62 18Z" fill="{m}"/>' + "".join(f'<path transform="translate({x} {y}) scale({sc})" d="M0 -8 L2 -2 8 0 2 2 0 8 -2 2 -8 0 -2 -2Z" fill="{n}"/>' for x, y, sc in [(76, 26, 1), (86, 44, .7), (30, 84, .6)]),
     "mountain": f'<path d="M6 82 L38 30 L56 56 L66 42 L94 82Z" fill="{n}"/><path d="M38 30 L46 43 L40 40 L33 46 L30 43Z" fill="#fff"/><path d="M66 42 L72 51 L67 49 L62 52Z" fill="#fff"/><circle cx="76" cy="22" r="8" fill="{m}"/><rect x="6" y="80" width="88" height="6" rx="3" fill="{s}"/>',
     "plant": f'<path d="M34 64 H66 L62 88 H38Z" fill="{t}"/><path d="M50 64 V30" stroke="{s}" stroke-width="3"/><path d="M50 44 Q26 40 22 22 Q44 22 50 44Z M50 36 Q74 32 78 14 Q56 14 50 36Z M50 54 Q72 54 80 40 Q58 38 50 54Z M50 56 Q30 58 22 46 Q42 42 50 56Z" fill="{s}"/>',
     "camera": f'<rect x="12" y="32" width="76" height="48" rx="8" fill="{n}"/><rect x="34" y="24" width="24" height="12" rx="3" fill="{n}"/><circle cx="50" cy="56" r="16" fill="{SAND}"/><circle cx="50" cy="56" r="9" fill="{t}"/><circle cx="76" cy="42" r="3.5" fill="{m}"/>',
     "suitcase": f'<rect x="20" y="34" width="60" height="46" rx="6" fill="{t}"/><path d="M38 34 V24 Q38 20 42 20 H58 Q62 20 62 24 V34" stroke="{n}" stroke-width="5" fill="none"/><rect x="34" y="34" width="6" height="46" fill="{m}"/><rect x="60" y="34" width="6" height="46" fill="{m}"/><circle cx="30" cy="84" r="4" fill="{k}"/><circle cx="70" cy="84" r="4" fill="{k}"/>',
     "laptop": f'<rect x="20" y="26" width="60" height="40" rx="4" fill="{n}"/><rect x="25" y="31" width="50" height="30" fill="{SAND}"/><path d="M10 70 H90 L84 78 H16Z" fill="{s}"/><path d="M34 48 L44 40 L52 46 L64 36" stroke="{t}" stroke-width="3" fill="none"/>',
     "shoe": f'<path d="M12 70 Q12 50 24 46 L44 44 Q52 56 66 58 L84 62 Q92 64 92 72 V76 H12Z" fill="{t}"/><path d="M12 76 H92 V82 H12Z" fill="{n}"/><path d="M40 50 L46 56 M46 48 L52 54" stroke="#fff" stroke-width="2.5"/>',
     "apple": f'<path d="M50 34 C30 22 14 40 20 62 C26 82 40 88 50 82 C60 88 74 82 80 62 C86 40 70 22 50 34Z" fill="{r}"/><path d="M50 34 Q50 22 56 16" stroke="{k}" stroke-width="3" fill="none"/><path d="M54 24 Q66 14 74 22 Q64 30 54 24Z" fill="{s}"/>',
     "teacup": f'<path d="M20 44 H72 Q72 76 46 76 Q20 76 20 44Z" fill="{s}"/><path d="M72 50 Q86 50 84 60 Q80 68 70 64" stroke="{s}" stroke-width="5" fill="none"/><ellipse cx="46" cy="80" rx="34" ry="5" fill="{n}"/><path d="M40 40 V24 h10 v8" stroke="{k}" stroke-width="1.5" fill="none"/><rect x="46" y="30" width="8" height="10" fill="{m}"/><circle cx="34" cy="58" r="4" fill="#fff" opacity=".7"/>',
     "grad": f'<path d="M50 24 L92 42 L50 60 L8 42Z" fill="{n}"/><path d="M28 50 V66 Q50 78 72 66 V50 L50 60Z" fill="{n}" opacity=".85"/><path d="M84 46 V70" stroke="{m}" stroke-width="3"/><circle cx="84" cy="72" r="4" fill="{m}"/>',
     "car": f'<path d="M14 66 V54 Q14 48 22 46 L32 32 Q34 28 40 28 H62 Q68 28 72 34 L80 46 Q88 48 88 56 V66Z" fill="{t}"/><path d="M36 34 H50 V46 H28Z M54 34 H66 L72 46 H54Z" fill="{SAND}"/><circle cx="32" cy="68" r="9" fill="{k}"/><circle cx="70" cy="68" r="9" fill="{k}"/><circle cx="32" cy="68" r="3.5" fill="#fff"/><circle cx="70" cy="68" r="3.5" fill="#fff"/>',
     "globe": f'<circle cx="50" cy="48" r="30" fill="{NAVY}"/><path d="M34 30 Q44 34 40 44 Q32 48 34 58 Q26 52 26 44 Q28 34 34 30Z M56 24 Q70 30 72 40 Q64 42 60 50 Q66 60 60 70 Q52 62 52 52 Q48 42 56 36Z" fill="{s}"/><path d="M50 78 V88 M36 90 H64" stroke="{t}" stroke-width="4" stroke-linecap="round"/>',
     "key": f'<circle cx="34" cy="50" r="18" fill="none" stroke="{m}" stroke-width="9"/><path d="M52 50 H90 M78 50 V62 M68 50 V60" stroke="{m}" stroke-width="8" stroke-linecap="round"/>',
     "flowers": f'<path d="M50 88 V50 M50 70 Q38 62 34 50 M50 64 Q62 58 66 48" stroke="{s}" stroke-width="3" fill="none"/>' + "".join(f'<g transform="translate({x} {y})">' + "".join(f'<ellipse cx="0" cy="-7" rx="5" ry="8" fill="{c}" transform="rotate({a})"/>' for a in range(0, 360, 72)) + f'<circle r="4" fill="{m}"/></g>' for x, y, c in [(50, 40, ROSE), (32, 48, TERRA), (68, 46, ROSE)]),
     "paw": f'<ellipse cx="50" cy="64" rx="18" ry="15" fill="{t}"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="9" fill="{t}"/>' for x, y in [(28, 44), (42, 32), (58, 32), (72, 44)]),
     "sparkle": "".join(f'<path transform="translate({x} {y}) scale({sc})" d="M0 -20 Q3 -3 20 0 Q3 3 0 20 Q-3 3 -20 0 Q-3 -3 0 -20Z" fill="{c}"/>' for x, y, sc, c in [(46, 50, 1.6, MUST), (76, 26, .7, ROSE), (22, 78, .6, SAGE), (78, 76, .45, TERRA)]),
    }
    return d[name]
ICONS = [("coffee", "slow mornings"), ("plane", "travel more"), ("house", "dream home"), ("heart", "love"), ("book", "read 24 books"), ("dumbbell", "get strong"),
         ("jar", "save money"), ("sun", "more sunshine"), ("moon", "rest well"), ("mountain", "adventure"), ("plant", "grow"), ("camera", "make memories"),
         ("suitcase", "new places"), ("laptop", "level up"), ("shoe", "move daily"), ("apple", "eat well"), ("teacup", "self-care"), ("grad", "learn"),
         ("car", "road trips"), ("globe", "see the world"), ("key", "new beginnings"), ("flowers", "bloom"), ("paw", "pet love"), ("sparkle", "magic")]

def scene(kind):
    t, s, r, n, m = TERRA, SAGE, ROSE, NAVY, MUST
    w = 300; h = 200
    S = {
     "sunset sea": f'<defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2b880"/><stop offset=".6" stop-color="{r}"/></linearGradient></defs><rect width="300" height="200" fill="url(#g1)"/><circle cx="150" cy="120" r="40" fill="{m}"/><rect y="120" width="300" height="80" fill="{n}"/>' + "".join(f'<rect x="{120 - i * 6}" y="{130 + i * 12}" width="{60 + i * 12}" height="3" rx="1.5" fill="{m}" opacity=".6"/>' for i in range(5)),
     "mountains": f'<rect width="300" height="200" fill="#dfe7ea"/><circle cx="220" cy="60" r="22" fill="#f6e3c7"/><path d="M0 160 L80 60 L130 120 L180 50 L300 170 V200 H0Z" fill="{n}"/><path d="M0 180 L60 130 L120 170 L200 110 L300 180 V200 H0Z" fill="{s}"/><path d="M80 60 L96 80 L84 76 L70 84Z M180 50 L196 70 L184 66 L170 72Z" fill="#fff"/>',
     "palm beach": f'<rect width="300" height="200" fill="#bfe0e2"/><rect y="120" width="300" height="40" fill="#6fb3b8"/><path d="M0 150 Q150 130 300 150 V200 H0Z" fill="#f1dcb5"/><path d="M220 160 Q214 110 230 70" stroke="#7a5a3c" stroke-width="7" fill="none"/>' + "".join(f'<path d="M230 70 Q{230 + dx} {70 + dy - 20} {230 + dx * 1.6} {70 + dy}" stroke="{s}" stroke-width="9" fill="none" stroke-linecap="round"/>' for dx, dy in [(-40, 20), (-30, -10), (30, -14), (44, 18), (4, -30)]),
     "city night": f'<rect width="300" height="200" fill="{n}"/>' + "".join(f'<rect x="{x}" y="{y}" width="{w_}" height="{200 - y}" fill="#16213a"/>' for x, y, w_ in [(10, 90, 40), (55, 60, 34), (94, 110, 30), (130, 40, 44), (180, 80, 36), (222, 100, 30), (256, 70, 40)]) + "".join(f'<rect x="{x}" y="{y}" width="5" height="6" fill="{m}" opacity=".8"/>' for x, y in [(20, 100), (30, 120), (65, 72), (72, 90), (140, 56), (156, 70), (140, 96), (190, 92), (200, 112), (232, 112), (266, 84), (280, 100), (64, 130), (150, 130)]) + f'<circle cx="250" cy="34" r="12" fill="#f3e6d3"/>',
     "forest": f'<rect width="300" height="200" fill="#e7eddc"/>' + "".join(f'<path d="M{x} {y} L{x - 22} {y + 70} H{x + 22}Z" fill="{c}"/><rect x="{x - 3}" y="{y + 70}" width="6" height="14" fill="#7a5a3c"/>' for x, y, c in [(30, 90, "#5d7d62"), (70, 70, s), (110, 96, "#5d7d62"), (150, 64, s), (190, 88, "#5d7d62"), (230, 70, s), (270, 92, "#5d7d62")]) + f'<rect y="178" width="300" height="22" fill="#cdd8bd"/>',
     "dunes": f'<rect width="300" height="200" fill="#f6dcc0"/><circle cx="80" cy="60" r="26" fill="#fff3e2"/><path d="M0 130 Q90 90 180 130 T300 120 V200 H0Z" fill="{t}"/><path d="M0 170 Q120 130 220 160 T300 160 V200 H0Z" fill="#a84f2d"/>',
     "moon stars": f'<rect width="300" height="200" fill="#1b2440"/><circle cx="210" cy="70" r="34" fill="#f3e6d3"/><circle cx="196" cy="62" r="6" fill="#e2d2b8"/><circle cx="220" cy="84" r="4" fill="#e2d2b8"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#fff"/>' for x, y, rr in [(30, 30, 1.6), (60, 80, 1.2), (100, 40, 2), (140, 100, 1.4), (40, 150, 1.8), (120, 160, 1.2), (270, 150, 1.6), (260, 30, 1.3), (160, 30, 1.1)]),
     "flower field": f'<rect width="300" height="200" fill="#e9eff4"/><path d="M0 110 Q150 80 300 110 V200 H0Z" fill="{s}"/>' + "".join(f'<circle cx="{(i * 37) % 300}" cy="{120 + (i * 23) % 75}" r="{3 + i % 3}" fill="{[r, m, "#fff", t][i % 4]}"/>' for i in range(60)),
     "snow peaks": f'<rect width="300" height="200" fill="#cfdde8"/><path d="M0 170 L70 70 L120 130 L190 40 L300 160 V200 H0Z" fill="#fff"/><path d="M0 170 L70 70 L90 100 L60 110 L40 150Z M190 40 L230 90 L200 86 L170 110 L160 80Z" fill="#b8c9d8"/><rect y="180" width="300" height="20" fill="#eef3f7"/>',
     "lake cabin": f'<rect width="300" height="200" fill="#f4e2c9"/><path d="M0 110 L60 60 L120 110Z M180 110 L240 50 L300 110Z" fill="{s}"/><rect y="110" width="300" height="90" fill="#86a8b4"/><path d="M110 112 L140 84 L170 112Z" fill="{t}"/><rect x="118" y="100" width="44" height="12" fill="#7a5a3c"/><rect x="0" y="140" width="300" height="2" fill="#fff" opacity=".5"/>',
     "balloons": f'<rect width="300" height="200" fill="#fde9d8"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rr}" ry="{rr * 1.2}" fill="{c}"/><path d="M{x - rr * .5} {y + rr * 1.1} L{x - rr * .3} {y + rr * 1.7} M{x + rr * .5} {y + rr * 1.1} L{x + rr * .3} {y + rr * 1.7}" stroke="#7a5a3c" stroke-width="1"/><rect x="{x - rr * .3}" y="{y + rr * 1.7}" width="{rr * .6}" height="{rr * .4}" fill="#7a5a3c"/>' for x, y, rr, c in [(80, 70, 30, t), (190, 50, 22, r), (250, 110, 16, m), (140, 130, 12, s)]),
     "aurora": f'<rect width="300" height="200" fill="#14203a"/><path d="M0 80 Q80 20 150 70 T300 40 V100 Q220 120 150 100 T0 120Z" fill="#6fd0a4" opacity=".55"/><path d="M0 100 Q90 60 160 96 T300 80 V120 Q200 130 150 120 T0 140Z" fill="#a98fe0" opacity=".4"/><path d="M0 170 L60 130 L120 160 L190 120 L300 170 V200 H0Z" fill="#0b1324"/>',
    }
    return f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" style="width:100%;height:100%">{S[kind]}</svg>'
SCENES = ["sunset sea", "mountains", "palm beach", "city night", "forest", "dunes", "moon stars", "flower field", "snow peaks", "lake cabin", "balloons", "aurora"]

WORDS = ["dream big", "grow", "travel", "abundance", "healthy", "strong", "happy", "peace", "gratitude", "balance", "focus", "courage", "joy", "freedom", "love",
         "confidence", "calm", "create", "explore", "rest", "brave", "glow up", "self-love", "wealth", "success", "promotion", "debt free", "save more", "invest",
         "new home", "adventure", "passport", "read more", "learn", "family", "friendship", "date night", "soulmate", "kindness", "patience", "boundaries", "energy",
         "sleep 8 hours", "drink water", "move daily", "yoga", "run", "lift heavy", "eat well", "glowing skin", "mindful", "meditate", "journal", "slow down",
         "less phone", "more nature", "beach days", "road trip", "new city", "hike", "camp", "bake", "garden", "paint", "write", "make music", "side hustle",
         "my business", "dream job", "level up", "raise", "new skills", "degree", "certified", "speak up", "lead", "inspire", "give back", "volunteer", "donate",
         "organised", "declutter", "minimal", "cosy home", "plants", "new car", "pay it off", "emergency fund", "budget", "six figures", "financial freedom",
         "early mornings", "routine", "discipline", "consistency", "progress", "trust the process", "it's my year", "say yes", "say no", "let go", "fresh start",
         "chapter 2027", "main character", "soft life", "that girl", "healing", "therapy", "faith", "pray", "blessed", "manifest", "attract", "aligned",
         "magic", "sparkle", "bloom", "shine", "laugh more", "play", "dance", "sing", "music", "concerts", "festival", "sunsets", "coffee dates", "brunch",
         "girls' trip", "honeymoon", "engaged", "wedding", "baby", "new pet", "puppy", "grandparents", "visit home", "reunion", "pen pal", "new friends",
         "community", "hobbies", "crochet", "knit", "pottery", "photography", "cook", "new recipes", "farmers market", "spa day", "massage", "skin care",
         "hair goals", "style", "capsule wardrobe", "thrift", "sustainable", "zero waste", "walk 10k", "marathon", "5k", "swim", "pilates", "flexible",
         "strong body", "clear mind", "full heart", "open mind", "no limits", "unstoppable", "you got this", "keep going", "proud", "grateful", "worthy",
         "enough", "loved", "fearless", "fierce", "wild", "free spirit", "wanderlust", "explore more", "first class", "passport stamps", "europe", "island life",
         "mountains", "ocean", "sunrise", "night sky", "stargaze", "new tradition", "date jar", "book club", "library card", "digital detox", "screen-free sundays",
         "inbox zero", "deep work", "dream team", "big goals", "small steps", "one day at a time", "better every day", "make it happen", "just begin"]
AFFIRM = ["I am becoming the person I want to be.", "Good things are coming to me.", "I am worthy of my dreams.", "I choose progress over perfection.",
          "Money flows to me easily.", "My body is strong and capable.", "I trust the timing of my life.", "I am allowed to rest.", "I attract kind, loyal people.",
          "I keep promises to myself.", "I am calm, clear and focused.", "I am proud of how far I've come.", "My home is my peaceful place.", "I am open to new adventures.",
          "I deserve love that feels safe.", "I am a work in progress, and that's okay.", "I am grateful for today.", "Small steps every day add up.", "I speak to myself with kindness.",
          "I believe in my ideas.", "I am building a life I love.", "My future is bright.", "I can do hard things.", "I let go of what I can't control.",
          "Every day I grow a little more.", "I create my own opportunities.", "I am healthy, happy and whole.", "I am enough, exactly as I am.", "I choose joy on purpose.",
          "My confidence grows every day.", "I am a magnet for good news.", "I learn from every setback.", "I am financially free and secure.", "My work is valuable.",
          "I make time for what matters.", "I am surrounded by love.", "I give myself permission to shine.", "This is my year.", "I am exactly where I need to be.",
          "Abundance is my natural state.", "I celebrate my wins, big and small.", "I am brave enough to begin.", "My energy is precious; I protect it.", "I welcome change with an open heart.",
          "I nourish my body and mind.", "I finish what I start.", "Doors open for me.", "2027 is full of good surprises."]
AREAS = [("HEALTH", SAGE), ("MONEY", MUST), ("CAREER", NAVY), ("LOVE", ROSE), ("TRAVEL", TERRA), ("HOME", SAGE), ("GROWTH", MUST), ("JOY", ROSE)]

# ---------------- pages ----------------
def cover():
    tiles = "".join(f'<div style="position:absolute;left:{x}in;top:{y}in;width:{w}in;height:{h}in;transform:rotate({a}deg);background:#fff;padding:0.07in 0.07in 0.24in;box-shadow:0 5px 14px rgba(46,42,40,.16)">'
                    f'<div style="width:100%;height:100%;overflow:hidden">{scene(k)}</div></div>'
                    for x, y, w, h, a, k in [(0.7, 5.6, 2.3, 1.75, -6, "sunset sea"), (3.15, 5.9, 2.2, 1.65, 3, "mountains"), (5.5, 5.5, 2.3, 1.75, 7, "palm beach")])
    stick = "".join(f'<div style="position:absolute;left:{x}in;top:{y}in;width:0.95in;height:0.95in;background:#fff;border-radius:50%;padding:0.12in;box-shadow:0 4px 10px rgba(46,42,40,.15);transform:rotate({a}deg)"><svg viewBox="0 0 100 100">{I(n)}</svg></div>'
                    for x, y, a, n in [(1.0, 7.85, -8, "plane"), (2.3, 8.45, 6, "jar"), (5.4, 8.3, -5, "plant"), (6.6, 7.85, 8, "heart")])
    words = "".join(f'<span style="position:absolute;left:{x}in;top:{y}in;transform:rotate({a}deg);{st}">{t}</span>'
                    for x, y, a, t, st in [(3.55, 8.0, -3, "dream big", f"background:{TERRA};color:#fff;padding:4pt 10pt;font-family:Archivo Black;font-size:13pt"),
                                           (3.55, 8.55, 2, "it's my year", f"font-family:TeX Gyre Chorus;font-size:26pt;color:{NAVY}"),
                                           (3.65, 9.25, -2, "SAVE MORE", f"border:2px solid {NAVY};padding:2pt 8pt;font-weight:700;letter-spacing:.2em;font-size:10pt;color:{NAVY}")])
    return page(arch(6.7, 0, 1.8, 1.4, SAND) + arch(0, 9.9, 1.6, 1.4, '#e8eee4') + f'<div class="box" style="top:1.0in;text-align:center"><div style="font-size:9pt;letter-spacing:.38em;color:{TERRA};font-weight:600">PRINTABLE KIT · 25 PAGES · 200+ CUT-OUTS</div>'
                f'<div class="blk" style="font-size:110pt;line-height:.9;margin-top:14pt;color:{NAVY};letter-spacing:-2pt">2027</div>'
                f'<div class="serif" style="font-size:44pt;font-style:italic;font-weight:700;line-height:1;margin-top:4pt">Vision Board Kit</div>'
                f'<div style="font-size:11.5pt;color:#7c726a;margin-top:12pt">Words, affirmations, illustrations, photo cards &amp; goal pages: cut, stick, become.</div></div>'
                + tiles + stick + words + foot())

def howto():
    steps = [("Reflect", "Start with the 2026 look-back (p. 3) and choose a word for 2027 (p. 4)."), ("Decide", "Write goals for each life area (p. 5), then break your top 3 into steps (p. 6)."),
             ("Cut", "Print the cut-out pages (pp. 10-23) on matte paper or card stock. Cut what speaks to you."), ("Arrange", "Use a board template (pp. 8-9) or any cork board, poster or notebook spread."),
             ("Stick", "Glue stick, washi tape or pins. Add your own photos and magazine pictures too."), ("Look daily", "Hang it where you'll see it every morning. Check in each quarter (p. 25).")]
    inside = [("Planning pages", "reflection, word of the year, goals by area, goal steps, 12-month focus"), ("2 board templates", "life-area grid + collage frames"),
              ("Title cut-outs", "2027, MY VISION, DREAM BIG + 12 life-area labels"), ("200+ words & phrases", "4 pages, mixed type styles"), ("48 affirmation cards", "4 pages"),
              ("24 illustrated stickers", "travel, money, home, fitness, love..."), ("12 landscape photo cards", "original art: sea, mountains, city, aurora..."), ("Bucket list + quarterly check-in", "")]
    return page(head("START HERE", "How to make your vision board", "Six steps, one afternoon, a whole year of focus")
                + f'<div class="box" style="top:1.75in;display:grid;grid-template-columns:1fr 1fr;gap:0.16in">'
                + "".join(f'<div class="card" style="display:flex;gap:10pt"><div class="blk" style="font-size:22pt;color:{PAL[i % 5]};line-height:1">{i + 1}</div><div><div style="font-weight:700;font-size:11pt">{a}</div><div style="font-size:9pt;color:#6f655d;line-height:1.4">{b}</div></div></div>' for i, (a, b) in enumerate(steps))
                + f'</div><div class="box" style="top:5.55in"><div class="serif" style="font-style:italic;font-weight:700;font-size:16pt;margin-bottom:6pt">What\'s inside</div>'
                + "".join(f'<div style="display:flex;gap:8pt;font-size:9.5pt;padding:4pt 0;border-bottom:1px solid #e8dccd"><span style="color:{TERRA}">✦</span><b>{a}</b><span style="color:#7c726a">{b}</span></div>' for a, b in inside)
                + "</div>" + foot())

def reflect():
    qs = ["The best moments of 2026", "What I'm proud of", "What I learned", "What drained my energy", "What I'm letting go of", "What I want more of in 2027"]
    return page(head("LOOK BACK", "2026 in Review", "Be honest and kind. You can't plan where you're going without seeing where you've been")
                + f'<div class="box" style="top:1.8in;display:grid;grid-template-columns:1fr 1fr;gap:0.18in">'
                + "".join(f'<div class="card" style="height:2.35in"><div class="lab">{q.upper()}</div><div class="lines" style="height:1.9in;margin-top:4pt"></div></div>' for q in qs) + "</div>" + foot())

def word():
    return page(head("SET THE TONE", "My Word for 2027", "One word to guide your choices all year (ideas: bloom, brave, steady, abundance, home, rise)")
                + f'<div class="box" style="top:1.9in;height:2.4in;border-radius:1.2in 1.2in 12px 12px;background:{SAND};display:flex;align-items:flex-end;justify-content:center;padding-bottom:0.35in">'
                f'<div style="width:70%;border-bottom:2px solid {NAVY};text-align:center;font-size:8pt;letter-spacing:.25em;color:{TERRA};font-weight:700;padding-top:1.2in">MY WORD</div></div>'
                + f'<div class="box" style="top:4.55in;display:grid;grid-template-columns:1fr 1fr;gap:0.18in">'
                + "".join(f'<div class="card" style="height:{h}in"><div class="lab">{q}</div><div class="lines" style="height:{h - 0.45}in;margin-top:4pt"></div></div>'
                          for q, h in [("WHY THIS WORD", 2.0), ("HOW I'LL LIVE IT", 2.0), ("I WANT TO FEEL...", 2.0), ("I WILL STOP...", 2.0)]) + "</div>" + foot())

def areas():
    return page(head("LIFE AREAS", "2027 Goals", "One or two goals for each area. Make them specific and something you can see")
                + f'<div class="box" style="top:1.75in;display:grid;grid-template-columns:1fr 1fr;gap:0.15in">'
                + "".join(f'<div class="card" style="height:1.95in;border-top:5px solid {c}"><div class="lab" style="color:{c}">{a}</div><div class="lines" style="height:1.5in;margin-top:4pt"></div></div>' for a, c in AREAS) + "</div>" + foot())

def breakdown():
    def g(i):
        return (f'<div class="card" style="margin-bottom:0.14in"><div style="display:flex;gap:10pt;align-items:flex-end"><span class="blk" style="font-size:20pt;color:{PAL[i]}">0{i + 1}</span>'
                f'<span style="flex:1;border-bottom:1.3px solid {INK};font-size:7pt;color:{MUTE}">GOAL</span><span style="width:1.3in;border-bottom:1.3px solid {INK};font-size:7pt;color:{MUTE}">BY WHEN</span></div>'
                f'<div style="display:grid;grid-template-columns:1.3fr 1fr;gap:0.15in;margin-top:6pt"><div><div class="lab">STEPS</div>'
                + "".join(f'<div style="display:flex;gap:6pt;align-items:center;height:0.27in;border-bottom:1px solid #e4d6c4"><span style="width:9pt;height:9pt;border:1.3px solid {PAL[i]};border-radius:2px"></span></div>' for _ in range(5))
                + f'</div><div><div class="lab">WHY IT MATTERS</div><div class="lines" style="height:0.65in"></div><div class="lab" style="margin-top:4pt">REWARD</div><div style="border-bottom:1px solid #e4d6c4;height:0.25in"></div></div></div></div>')
    return page(head("MAKE IT REAL", "Top 3 Goals: Step by Step", "A goal without steps is a wish. Break each one into 5 small actions") + f'<div class="box" style="top:1.75in">{g(0)}{g(1)}{g(2)}</div>' + foot())

def months():
    mn = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"]
    return page(head("12 MONTHS", "2027 Focus Map", "One focus per month keeps a big year doable")
                + f'<div class="box" style="top:1.7in;display:grid;grid-template-columns:1fr 1fr 1fr;gap:0.13in">'
                + "".join(f'<div class="card" style="height:1.95in"><div class="lab" style="color:{PAL[i % 5]}">{m}</div><div style="font-size:7pt;color:{MUTE};margin-top:3pt">focus</div><div style="border-bottom:1px solid #d8ccbd;height:0.2in"></div>'
                          f'<div class="lines" style="height:1.2in;margin-top:4pt"></div></div>' for i, m in enumerate(mn)) + "</div>" + foot())

def board_a():
    cells = "".join(f'<div style="border:1.6px dashed {c};border-radius:10px;position:relative;background:#fff"><span class="lab" style="position:absolute;left:8pt;top:6pt;color:{c}">{a}</span></div>' for a, c in AREAS[:4])
    cells2 = "".join(f'<div style="border:1.6px dashed {c};border-radius:10px;position:relative;background:#fff"><span class="lab" style="position:absolute;left:8pt;top:6pt;color:{c}">{a}</span></div>' for a, c in AREAS[4:])
    centre = f'<div style="background:{NAVY};border-radius:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff"><div class="blk" style="font-size:34pt;line-height:1">2027</div><div class="script" style="font-size:20pt;color:{SAND}">my vision</div></div>'
    return page(f'<div style="position:absolute;inset:0.45in 0.5in 0.5in;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);gap:0.12in">{cells}{centre}{cells2}</div>' + foot("BOARD TEMPLATE A · STICK YOUR CUT-OUTS IN EACH AREA"))

def board_b():
    frames = [(0.5, 0.5, 3.6, 2.6), (4.3, 0.5, 3.7, 1.8), (4.3, 2.45, 1.8, 2.3), (6.25, 2.45, 1.75, 2.3), (0.5, 3.3, 3.6, 3.4), (4.3, 4.9, 3.7, 1.8),
              (0.5, 6.85, 2.3, 3.6), (3.0, 6.85, 2.5, 1.7), (5.7, 6.85, 2.3, 3.6), (3.0, 8.7, 2.5, 1.75)]
    fr = "".join(f'<div style="position:absolute;left:{x}in;top:{y}in;width:{w}in;height:{h}in;border:1.6px dashed #cdbca7;border-radius:8px;background:#fff"></div>' for x, y, w, h in frames)
    return page(fr + f'<div style="position:absolute;left:3.0in;top:8.6in;width:2.5in;height:0.12in"></div>'
                f'<div style="position:absolute;left:4.3in;top:2.3in;width:3.7in;text-align:center"></div>'
                f'<div style="position:absolute;left:0.5in;top:3.3in;width:3.6in;height:3.4in;display:flex;align-items:center;justify-content:center;flex-direction:column">'
                f'<div class="blk" style="font-size:52pt;color:{TERRA};line-height:1">2027</div><div class="script" style="font-size:26pt;color:{NAVY}">the year I...</div></div>', bg="#fbf6ee")

def titles():
    big = [("2027", f"font-family:Archivo Black;font-size:80pt;color:{NAVY};line-height:.9"), ("MY VISION", f"font-family:Archivo Black;font-size:40pt;color:{TERRA}"),
           ("dream big", f"font-family:TeX Gyre Chorus;font-size:60pt;color:{NAVY};line-height:1"), ("THIS IS MY YEAR", f"background:{SAGE};color:#fff;padding:6pt 14pt;font-weight:700;letter-spacing:.2em;font-size:20pt"),
           ("2027", f"font-family:Lora;font-style:italic;font-weight:700;font-size:70pt;color:{ROSE};line-height:.9"), ("vision board", f"font-family:Lora;font-style:italic;font-size:34pt;color:{TERRA}"),
           ("GOALS", f"border:3px solid {NAVY};padding:2pt 14pt;font-weight:800;letter-spacing:.3em;font-size:26pt;color:{NAVY}"), ("manifest", f"font-family:TeX Gyre Chorus;font-size:52pt;color:{MUST}")]
    cells = "".join(f'<div class="cut" style="display:flex;align-items:center;justify-content:center;background:#fff;text-align:center"><span style="{st}">{t}</span></div>' for t, st in big)
    return page(f'<div style="position:absolute;left:0;right:0;top:0.14in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">TITLE CUT-OUTS · CUT ON THE DASHED LINES</div>'
                f'<div style="position:absolute;left:0.35in;right:0.35in;top:0.35in;bottom:0.4in;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr)">{cells}</div>', bg="#ffffff")

def area_labels():
    names = ["HEALTH", "WEALTH", "CAREER", "LOVE", "TRAVEL", "HOME", "GROWTH", "JOY", "FRIENDS", "FAMILY", "SELF-CARE", "ADVENTURE"]
    styles = lambda i, n: [f"background:{PAL[i % 5]};color:#fff;padding:6pt 14pt;font-weight:700;letter-spacing:.22em;font-size:15pt",
                           f"font-family:Lora;font-style:italic;font-weight:700;font-size:28pt;color:{PAL[i % 5]};text-transform:capitalize",
                           f"border:2.5px solid {PAL[i % 5]};border-radius:30px;padding:4pt 16pt;font-weight:700;letter-spacing:.18em;font-size:14pt;color:{PAL[i % 5]}"][i % 3]
    cells = "".join(f'<div class="cut" style="display:flex;align-items:center;justify-content:center;background:#fff"><span style="{styles(i, n)}">{n.lower() if i % 3 == 1 else n}</span></div>' for i, n in enumerate(names + names))
    return page(f'<div style="position:absolute;left:0;right:0;top:0.14in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">LIFE AREA LABELS · 2 OF EACH · CUT ON THE DASHED LINES</div>'
                f'<div style="position:absolute;left:0.35in;right:0.35in;top:0.35in;bottom:0.4in;display:grid;grid-template-columns:1fr 1fr 1fr;grid-template-rows:repeat(8,1fr)">{cells}</div>', bg="#ffffff")

def word_style(i, w):
    c = PAL[i % 5]
    st = [f"font-family:Lora;font-style:italic;font-weight:700;font-size:17pt;color:{c}", f"background:{c};color:#fff;padding:3pt 9pt;font-weight:700;font-size:10.5pt;letter-spacing:.06em;text-transform:uppercase",
          f"font-family:TeX Gyre Chorus;font-size:25pt;color:{c};line-height:1", f"font-family:Archivo Black;font-size:14pt;color:{c};text-transform:lowercase",
          f"border:1.8px solid {c};padding:2pt 9pt;font-weight:600;font-size:10pt;letter-spacing:.14em;color:{c};text-transform:uppercase", f"font-family:Poppins;font-weight:300;font-size:16pt;color:{c}"]
    return st[(i * 7 + len(w)) % 6]

def words_pages():
    out = []
    ws = list(WORDS)
    per = len(ws) // 4 + 1
    for p in range(4):
        chunk = ws[p * per:(p + 1) * per]
        items = "".join(f'<span style="display:inline-flex;align-items:center;justify-content:center;margin:0.07in 0.09in;outline:1px dashed rgba(0,0,0,.2);outline-offset:3pt;{word_style(p * per + i, w)}">{w}</span>' for i, w in enumerate(chunk))
        out.append(page(f'<div style="position:absolute;left:0;right:0;top:0.18in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">WORDS &amp; PHRASES · {p + 1} OF 4 · CUT AROUND THE DOTTED LINES</div>'
                        f'<div style="position:absolute;left:0.4in;right:0.4in;top:0.45in;bottom:0.45in;display:flex;flex-wrap:wrap;align-content:space-evenly;justify-content:center;text-align:center">{items}</div>', bg="#ffffff"))
    return out

def affirm_pages():
    out = []
    bgs = [SAND, "#e3ebe0", "#f6e1dd", "#e4e7ee", "#f6ead0"]
    for p in range(4):
        cells = "".join(f'<div class="cut" style="background:{bgs[(p * 12 + i) % 5]};display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0.2in">'
                        f'<div style="color:{PAL[(p * 12 + i) % 5]};font-size:12pt">✦</div><div class="serif" style="font-style:italic;font-size:13.5pt;line-height:1.3;margin-top:4pt">{a}</div></div>'
                        for i, a in enumerate(AFFIRM[p * 12:(p + 1) * 12]))
        out.append(page(f'<div style="position:absolute;left:0;right:0;top:0.14in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">AFFIRMATION CARDS · {p + 1} OF 4 · CUT ON THE DASHED LINES</div>'
                        f'<div style="position:absolute;left:0.35in;right:0.35in;top:0.35in;bottom:0.4in;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(4,1fr)">{cells}</div>', bg="#ffffff"))
    return out

def sticker_pages():
    out = []
    for p in range(2):
        cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="width:1.75in;height:1.75in;border-radius:50%;background:{["#f6ead9", "#e8eee4", "#f7e5e1", "#e6e9f0"][(p * 12 + i) % 4]};outline:1px dashed rgba(0,0,0,.25);outline-offset:4pt;padding:0.26in">'
                        f'<svg viewBox="0 0 100 100">{I(n)}</svg></div><div class="script" style="font-size:19pt;color:{NAVY};margin-top:6pt">{lab}</div></div>' for i, (n, lab) in enumerate(ICONS[p * 12:(p + 1) * 12]))
        out.append(page(f'<div style="position:absolute;left:0;right:0;top:0.18in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">ILLUSTRATED CUT-OUTS · {p + 1} OF 2 · CUT AROUND THE CIRCLES</div>'
                        f'<div style="position:absolute;left:0.4in;right:0.4in;top:0.45in;bottom:0.45in;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(4,1fr)">{cells}</div>', bg="#ffffff"))
    return out

def scene_pages():
    out = []
    for p in range(2):
        cells = "".join(f'<div class="cut" style="display:flex;align-items:center;justify-content:center;background:#fff"><div style="width:3.3in;background:#fff;padding:0.08in 0.08in 0.28in;box-shadow:0 1px 0 #ddd, 0 0 0 1px #eee;position:relative">'
                        f'<div style="width:100%;height:2.15in;overflow:hidden">{scene(k)}</div><div class="script" style="position:absolute;left:0;right:0;bottom:0.02in;text-align:center;font-size:14pt;color:{NAVY}">{k}</div></div></div>'
                        for k in SCENES[p * 6:(p + 1) * 6])
        out.append(page(f'<div style="position:absolute;left:0;right:0;top:0.14in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">PHOTO CARDS · {p + 1} OF 2 · ORIGINAL ILLUSTRATIONS · CUT ON THE DASHED LINES</div>'
                        f'<div style="position:absolute;left:0.35in;right:0.35in;top:0.35in;bottom:0.4in;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr)">{cells}</div>', bg="#ffffff"))
    return out

def bucket():
    rows = "".join(f'<div style="display:flex;gap:7pt;align-items:center;height:0.305in;border-bottom:1px solid #e4d6c4;font-size:8pt;color:{MUTE}"><span style="width:16pt;text-align:right">{i + 1}</span><span style="width:9pt;height:9pt;border:1.3px solid {PAL[i % 5]};border-radius:50%"></span></div>' for i in range(50))
    return page(head("DREAM LIST", "2027 Bucket List", "50 things to do, see, learn or try. Tick them off as you go")
                + f'<div class="box" style="top:1.65in;display:grid;grid-template-columns:1fr 1fr;gap:0 0.35in;grid-auto-flow:column;grid-template-rows:repeat(25,auto)">{rows}</div>' + foot())

def quarterly():
    qs = ["Q1 · JAN-MAR", "Q2 · APR-JUN", "Q3 · JUL-SEP", "Q4 · OCT-DEC"]
    def q(t, i):
        return (f'<div class="card" style="height:2.0in;border-left:5px solid {PAL[i]}"><div class="lab" style="color:{PAL[i]}">{t}</div><div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:0.12in;margin-top:5pt;font-size:7.5pt;color:{MUTE}">'
                + "".join(f'<div><div style="font-weight:600">{x}</div><div class="lines" style="height:1.3in"></div></div>' for x in ["Wins", "What to change", "Next focus"])
                + f'</div><div style="position:absolute;right:0.2in;margin-top:-1.75in;font-size:7pt;color:{MUTE}">on track? ○ ○ ○ ○ ○</div></div>')
    return page(head("CHECK IN", "Quarterly Check-In", "Look at your board, celebrate the wins, adjust the plan") + f'<div class="box" style="top:1.7in;display:flex;flex-direction:column;gap:0.16in">{"".join(q(t, i) for i, t in enumerate(qs))}</div>' + foot())

def build():
    pages = [cover(), howto(), reflect(), word(), areas(), breakdown(), months(), board_a(), board_b(), titles(), area_labels()]
    pages += words_pages() + affirm_pages() + sticker_pages() + scene_pages() + [bucket(), quarterly()]
    return CSS, pages

if __name__ == "__main__":
    out = sys.argv[1]
    for size in ("letter", "a4"):
        css, pages = build()
        render(css, pages, size, f"{out}/2027-vision-board-kit-{'US-Letter' if size == 'letter' else 'A4'}.pdf")
    print("pages", len(pages), "words", len(WORDS), "affirm", len(AFFIRM))
