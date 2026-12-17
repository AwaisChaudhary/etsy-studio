# 8 Dec 2026 RECOVERY run 6: extra drawings and chart-symbol table for /knitting-abbreviations.
# Executed from build.py just before the page body is built (shares e(), href()).
# All drawings are our own SVG. Symbol meanings (RS / WS) follow the Craft Yarn Council knit chart symbols page;
# chart reading rules from LoveCrafts and Purl Soho "reading a chart" (checked 8 Dec 2026).

_INK, _MARI, _BERRY, _TEAL, _RED = "#1f2a44", "#e39a14", "#b8326a", "#1f8a8a", "#c0392b"

def _ka_sym(kind, w=28):
    h = 28
    s = f'<rect x="1" y="1" width="{w-2}" height="{h-2}" fill="{"#c9c9c9" if kind == "none" else "#fff"}" stroke="{_INK}" stroke-width="1.5"/>'
    if kind == "purl": s += f'<circle cx="14" cy="14" r="3.5" fill="{_INK}"/>'
    elif kind == "yo": s += f'<circle cx="14" cy="14" r="7" fill="none" stroke="{_INK}" stroke-width="2"/>'
    elif kind == "k2tog": s += f'<path d="M7 21 21 7" stroke="{_INK}" stroke-width="2.4" stroke-linecap="round"/>'
    elif kind == "ssk": s += f'<path d="M7 7 21 21" stroke="{_INK}" stroke-width="2.4" stroke-linecap="round"/>'
    elif kind == "cdd": s += f'<path d="M7 21 14 7 21 21" fill="none" stroke="{_INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    elif kind == "cable":
        for i in range(1, 4): s += f'<path d="M{i*w/4:.0f} 1v26" stroke="{_INK}" stroke-width="0.8" opacity=".35"/>'
        s += f'<path d="M{w*0.25:.0f} 22 {w*0.75:.0f} 6" stroke="{_INK}" stroke-width="2" stroke-dasharray="3 3"/>'
        s += f'<path d="M{w*0.75:.0f} 22 {w*0.25:.0f} 6" stroke="{_INK}" stroke-width="3.2" stroke-linecap="round"/>'
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false" style="display:inline-block;vertical-align:middle">{s}</svg>'

KA_SYM = [
    ("knit", "Knit (blank square)", "Knit", "Purl"),
    ("purl", "Purl (dot, or a short dash)", "Purl", "Knit"),
    ("yo", "Yarn over (circle)", "Yarn over", "Yarn over"),
    ("k2tog", "k2tog (slash leaning right)", "k2tog", "p2tog"),
    ("ssk", "ssk (slash leaning left)", "ssk", "ssp"),
    ("cdd", "Centred double decrease, s2kp (upside-down V; keys vary)", "Slip 2 together knitwise, k1, pass both slipped stitches over", "Rare: follow the key"),
    ("none", "No stitch (grey square)", "Skip it, go to the next square", "Skip it"),
    ("cable", "2/2 LC cable (one symbol across 4 squares)", "Slip 2 to a cable needle, hold in front, k2, then k2 from the cable needle", "Cables are almost always on right-side rows"),
]
KA_SYM_ROWS = "".join(f'<tr><td>{_ka_sym(k, 84 if k == "cable" else 28)}</td><td><strong>{e(n)}</strong></td><td>{e(rs)}</td><td class="muted">{e(ws)}</td></tr>' for k, n, rs, ws in KA_SYM)

def _v(x, y, rot=0, col=_MARI, sw=4, op=1):
    return f'<path d="M-10 -12 0 10 10 -12" transform="translate({x} {y}) rotate({rot})" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

def _ka_panel(ox, name, lean, top_side):
    rot = 24 if lean == "right" else -24
    s = f'<text x="{ox+90}" y="26" text-anchor="middle" font-size="17" font-weight="700" fill="{_INK}">{name}</text>'
    s += f'<text x="{ox+90}" y="44" text-anchor="middle" font-size="12.5" fill="{_INK}">leans {lean}</text>'
    # the two stitches on the needle, and dashed paths up to the new stitch
    s += _v(ox+62, 150) + _v(ox+118, 150)
    s += f'<text x="{ox+62}" y="178" text-anchor="middle" font-size="11" fill="{_INK}">left</text><text x="{ox+118}" y="178" text-anchor="middle" font-size="11" fill="{_INK}">right</text>'
    s += f'<path d="M{ox+64} 134 {ox+86} 114M{ox+116} 134 {ox+94} 114" stroke="{_INK}" stroke-width="1.5" stroke-dasharray="3 4"/>'
    s += _v(ox+90, 98, -rot, "#9aa1ad", 4, .7) + _v(ox+90, 98, rot, _BERRY, 5)
    s += f'<text x="{ox+90}" y="66" text-anchor="middle" font-size="11.5" fill="{_BERRY}" font-weight="700">{top_side} stitch on top</text>'
    return s

KA_FIG = _ka_panel(0, "k2tog", "right", "left") + f'<path d="M180 16v160" stroke="#e5ddd0" stroke-width="2"/>' + _ka_panel(180, "ssk", "left", "right")

def _ka_chart():
    x0, y0, c = 70, 22, 30
    grid = {1: "kpkkpk", 2: "kkkkkk", 3: "kp/okpk", 4: "kkkkkk"}
    grid[3] = "kpo/pk"  # stitches 1..6 from the right: k, p, yo, k2tog, p, k (yo + k2tog keeps the count)
    s = '<rect width="320" height="200" fill="#fff"/>'
    for r in range(1, 5):
        y = y0 + (4 - r) * c
        for i, ch in enumerate(grid[r]):
            x = x0 + (5 - i) * c
            kind = {"k": "knit", "p": "purl", "o": "yo", "/": "k2tog"}[ch]
            s += f'<g transform="translate({x+1} {y+1}) scale(1.0)">{_ka_sym(kind).replace("<svg", "<svg x=\"0\" y=\"0\"")}</g>'
        if r % 2:  # right-side row: number on the right, arrow pointing left
            s += f'<path d="M{x0+6*c+22} {y+c/2}h-14m5 -5-5 5 5 5" fill="none" stroke="{_TEAL}" stroke-width="2"/><text x="{x0+6*c+28}" y="{y+c/2+5}" font-size="14" font-weight="700" fill="{_INK}">{r}</text>'
        else:
            s += f'<text x="{x0-30}" y="{y+c/2+5}" font-size="14" font-weight="700" fill="{_INK}">{r}</text><path d="M{x0-20} {y+c/2}h14m-5 -5 5 5-5 5" fill="none" stroke="{_TEAL}" stroke-width="2"/>'
    s += f'<rect x="{x0+2*c-1}" y="{y0-2}" width="{2*c+2}" height="{4*c+4}" fill="none" stroke="{_RED}" stroke-width="3" rx="2"/>'
    s += f'<text x="{x0+3*c}" y="{y0+4*c+20}" text-anchor="middle" font-size="11.5" fill="{_RED}" font-weight="700">repeat</text>'
    s += f'<path d="M{x0+6*c-15} {y0+4*c+26}v-20m-5 6 5-6 5 6" fill="none" stroke="{_BERRY}" stroke-width="2"/>'
    s += f'<text x="{x0+6*c-15}" y="{y0+4*c+42}" text-anchor="end" font-size="11.5" fill="{_BERRY}" font-weight="700">row 1 starts here</text>'
    return s

KA_CHART = _ka_chart()

# 17 Dec 2026 RECOVERY run 21: increases drawing, stitch-count table and mix-ups table.
# Sources: Estelle Yarns "Understanding increases" (kfb uses a stitch and leaves a bar; M1 comes from the strand between stitches;
# yo leaves an eyelet), Purl Soho M1R/M1L, LoveCrafts knitting abbreviations (K1b listed as k tbl; unspecified M1), Vogue Knitting glossary.
def _ka_inc():
    s = ""
    for i, (nm, sub) in enumerate((("kfb", "works 1 stitch twice"), ("M1", "lifts the strand"), ("yo", "leaves a hole"))):
        ox = 10 + i * 130; c = ox + 55
        if i: s += f'<path d="M{ox-10} 14v180" stroke="#e5ddd0" stroke-width="2"/>'
        s += f'<text x="{c}" y="26" text-anchor="middle" font-size="17" font-weight="700" fill="{_INK}">{nm}</text><text x="{c}" y="196" text-anchor="middle" font-size="12" fill="{_INK}">{sub}</text>'
        if nm == "kfb":
            s += _v(c, 150) + f'<path d="M{c-4} 130 {c-16} 98M{c+4} 130 {c+16} 98" stroke="{_INK}" stroke-width="1.5" stroke-dasharray="3 4"/>'
            s += _v(c + 20, 76) + _v(c - 20, 76, 0, _BERRY) + f'<path d="M{c-32} 92q12 -9 24 0" fill="none" stroke="{_BERRY}" stroke-width="4.5" stroke-linecap="round"/>'
        else:
            s += _v(c - 28, 150) + _v(c + 28, 150) + _v(c - 34, 76) + _v(c + 34, 76)
            if nm == "M1":
                s += f'<path d="M{c-17} 138q17 10 34 0" fill="none" stroke="{_TEAL}" stroke-width="4" stroke-linecap="round"/><path d="M{c} 134V98" stroke="{_INK}" stroke-width="1.5" stroke-dasharray="3 4"/>' + _v(c, 76, 0, _BERRY)
            else:
                s += f'<path d="M{c-12} 88Q{c} 44 {c+12} 88" fill="none" stroke="{_BERRY}" stroke-width="4.5" stroke-linecap="round"/><ellipse cx="{c}" cy="108" rx="10" ry="12" fill="#f1ece0" stroke="{_INK}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    return s
KA_INCFIG = _ka_inc()

KA_COUNT = [("k, p, k1 tbl, sl", 1, 1), ("kfb, pfb", 1, 2), ("M1, M1L, M1R, M1p", 0, 1), ("yo", 0, 1), ("k2tog, p2tog, ssk, ssp, skp", 2, 1), ("k3tog, sssk, sk2p, s2kp", 3, 1), ("C4F, C4B, 2/2 LC, 2/2 RC", 4, 4), ("pm, sm, rm", 0, 0)]
KA_COUNT_ROWS = "".join(f'<tr><td><strong>{e(a)}</strong></td><td>{u}</td><td>{m}</td><td>{"no change" if u == m else f"{m - u:+d}".replace("-", "−")}</td></tr>' for a, u, m in KA_COUNT)

KA_MIX = [
    ("k1b or kb", "Knit into the stitch below", "Knit through the back loop (LoveCrafts lists K1b this way)", "The pattern's key. Fisherman's rib or brioche-style patterns mean the stitch below; twisted rib means the back loop."),
    ("M1", "Lift the strand between two stitches", "Any one-stitch increase the designer likes", "The key. If it only says M1, the lifted strand (M1L) is the usual safe choice."),
    ("inc 1 in next st", "kfb, worked into a stitch", "Not the same as M1, which sits between stitches", "The stitch count at the end of the row."),
    ("m", "Marker, as in \"k to m\"", "Metres, as in \"200 m\"", "A number in front means metres."),
    ("yf / yfwd", "Bring the yarn to the front", "A yarn over in UK lace", "If the stitch count should go up, or a k2tog sits beside it, it's a yarn over."),
    ("EOR", "Every other row", "End of row", "Read the sentence: \"dec EOR 5 times\" is every other row."),
    ("moss st", "UK: changes every row (US seed stitch)", "US: changes every 2 rows (UK double moss)", "Where the designer is from, or the written rows."),
]
KA_MIX_ROWS = "".join(f'<tr><td><strong>{e(a)}</strong></td><td>1. {e(b)}<br>2. {e(c)}</td><td class="muted">{e(d)}</td></tr>' for a, b, c, d in KA_MIX)
