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
