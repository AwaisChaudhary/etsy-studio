# 27 Dec 2026 RECOVERY run 48: "yarn names in UK, Australian and DROPS patterns" for /yarn-substitution-calculator (YS48_*).
# Executed from build.py just before the yarn substitution page (needs YW_ID, D, e, href).
# All drawings are our own SVG. Sources (read 27 Dec 2026):
#   Garnstudio "DROPS Yarn Groups" (garnstudio.com/yarn-groups.php?cid=19): A 26-23, B 22-20, C 19-16, D 15-12, E 11-9, F 8-5 stitches
#     in 10 x 10 cm; labels A 4 ply/fingering + 5 ply/sport, B 8 ply DK, C 10 ply aran/worsted, D 12 ply chunky, E 14 ply super bulky,
#     F super bulky/jumbo; yarns within a group can be exchanged; 2A=C, 3A=D, 4A=E, 8A=F, 2B=D, 2C=E, 4C=F, 2E=F ("A + A = C").
#   LoveCrafts "Yarn weights translated": fingering ~ 4ply (UK/AU/NZ); sport ~ 5ply AU/NZ, no direct UK name; DK = 8ply AU/NZ;
#     worsted slightly thinner than UK aran, both ~ 10 ply; bulky = chunky = 12 ply; super bulky = super chunky = 14 ply (AU);
#     ply no longer means strand count; German 4-fach ~ 4ply, 6-fach more like sport or DK.
#   Yarn.com (WEBS) yarn weight chart: CYC 1 = UK/AU 4 ply ... 6 = super chunky / 14-16 ply; UK aran maps to worsted; AU 8 ply is DK.
# Gauge ranges per weight come from our data.json (Craft Yarn Council); the closest-weight mapping of DROPS groups is our reading.
_N8, _B8, _T8, _G8, _C8 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#fbf8f1"

# (label, group for <optgroup>, CYC number, note)
YS48_TERMS = [
    ("4 ply", "UK", 1, "UK 4 ply is fingering or sock weight, not a count of strands."),
    ("DK (double knitting)", "UK", 3, "DK is the same thickness as Australian 8 ply. The US has no exact name for it; it sits between sport and worsted."),
    ("Aran", "UK", 4, "UK aran is a little thicker than US worsted, but both are weight 4. Swatch: you may need a slightly bigger hook or needle with worsted."),
    ("Chunky", "UK", 5, "UK chunky is US bulky (Australian 12 ply)."),
    ("Super chunky", "UK", 6, "UK super chunky is US super bulky (Australian 14 ply)."),
    ("4 ply", "Australia / NZ", 1, "Australian 4 ply is fingering or sock weight."),
    ("5 ply", "Australia / NZ", 2, "5 ply is about US sport weight. The UK has no common name for it."),
    ("8 ply", "Australia / NZ", 3, "8 ply is DK, not worsted. This is the swap people get wrong most often."),
    ("10 ply", "Australia / NZ", 4, "10 ply covers US worsted and UK aran."),
    ("12 ply", "Australia / NZ", 5, "12 ply is chunky or bulky."),
    ("14 ply", "Australia / NZ", 6, "14 ply is super chunky or super bulky."),
    ("Group A", "DROPS (Garnstudio)", 2, "DROPS group A knits 23 to 26 stitches in 10 cm: a thick fingering to sport. Some group A yarns are labelled 4 ply, some 5 ply, so check your gauge."),
    ("Group B", "DROPS (Garnstudio)", 3, "DROPS group B knits 20 to 22 stitches in 10 cm: DK, at the heavy end. A light worsted can work too."),
    ("Group C", "DROPS (Garnstudio)", 4, "DROPS group C knits 16 to 19 stitches in 10 cm: aran or worsted. Two strands of group A also make group C."),
    ("Group D", "DROPS (Garnstudio)", 5, "DROPS group D knits 12 to 15 stitches in 10 cm: chunky or bulky."),
    ("Group E", "DROPS (Garnstudio)", 6, "DROPS group E knits 9 to 11 stitches in 10 cm: super bulky."),
    ("Group F", "DROPS (Garnstudio)", 7, "DROPS group F knits 5 to 8 stitches in 10 cm: the thickest super bulky up to jumbo, so look at both weight 6 and 7 yarns."),
    ("4-fach", "German", 1, "German 4-fach sock yarn is about 4 ply (fingering)."),
    ("6-fach", "German", 2, "German 6-fach sock yarn is thicker, more like sport or a thin DK."),
    ("Fingering or sock", "US", 1, "Fingering and sock yarn are weight 1 (super fine)."),
    ("Sport", "US", 2, "Sport is weight 2 (fine)."),
    ("Worsted", "US", 4, "Worsted is weight 4 (medium), the same number as UK aran."),
    ("Bulky", "US", 5, "Bulky is weight 5, UK chunky."),
]
_YS48_W = {w["n"]: w for w in D["weights"]}
_YS48_R = {r[0]: r for r in YW_ID}

def _ys48_opts():
    out, grp = "", None
    for i, (lab, g, n, note) in enumerate(YS48_TERMS):
        if g != grp:
            out += ("</optgroup>" if grp else "") + f'<optgroup label="{e(g)}">'; grp = g
        sel = " selected" if (lab, g) == ("8 ply", "Australia / NZ") else ""
        w, r = _YS48_W[n], _YS48_R[n]
        out += (f'<option value="{i}"{sel} data-n="{n}" data-w="{e(w["name"])}" data-a="{e(r[1])}" data-g="{e(w["knit"])}" '
                f'data-m="{e(r[5])}" data-y="{e(r[6])}" data-note="{e(note)}">{e(lab)} ({e(g)})</option>')
    return out + "</optgroup>"

def _ys48_svg():
    # cross-sections: two thin strands side by side equal one thicker strand (area adds up)
    rows = [("A", "A", "C", 9, 13), ("B", "B", "D", 10.5, 15), ("C", "C", "E", 13, 18.5)]
    s = f'<rect x="0" y="0" width="420" height="250" rx="12" fill="{_C8}"/>'
    s += f'<text x="210" y="26" font-size="13" text-anchor="middle" fill="{_N8}" font-weight="700" font-family="Inter,sans-serif">Two strands held together = one thicker group</text>'
    for k, (a, b, c, r1, r2) in enumerate(rows):
        y = 70 + k * 62
        s += f'<circle cx="80" cy="{y}" r="{r1}" fill="{_G8}" fill-opacity=".85" stroke="#c9861a"/><circle cx="{80 + 2 * r1 + 2}" cy="{y}" r="{r1}" fill="{_G8}" fill-opacity=".85" stroke="#c9861a"/>'
        s += f'<text x="{80 + r1 + 1}" y="{y + 4}" font-size="11" text-anchor="middle" fill="{_N8}" font-family="Inter,sans-serif">+</text>'
        s += f'<text x="{80 + r1 + 1}" y="{y + r1 + 16}" font-size="12" text-anchor="middle" fill="{_N8}" font-family="Inter,sans-serif">{a} + {b}</text>'
        s += f'<path d="M180 {y}h60" stroke="{_N8}" stroke-width="2"/><path d="M234 {y - 6}l7 6-7 6" fill="none" stroke="{_N8}" stroke-width="2"/>'
        s += f'<circle cx="300" cy="{y}" r="{r2}" fill="{_T8 if k != 1 else _B8}" fill-opacity=".85" stroke="{_N8}" stroke-width="1"/>'
        s += f'<text x="345" y="{y + 5}" font-size="14" fill="{_N8}" font-weight="700" font-family="Inter,sans-serif">= {c}</text>'
    return ('<figure class="ts-fig ys-band"><svg viewBox="0 0 420 250" role="img" aria-label="Drawing of yarn cross-sections: two strands of DROPS group A make group C, two of group B make group D, two of group C make group E">'
            + s + '</svg><figcaption class="note">Our drawing of DROPS\'s strand rules, seen end on. Two strands fill about the space of one thicker yarn.</figcaption></figure>')

_ys48_drops = [("A", "23 to 26", "4 ply / fingering, 5 ply / sport", 2), ("B", "20 to 22", "8 ply, DK", 3), ("C", "16 to 19", "10 ply, aran / worsted", 4),
               ("D", "12 to 15", "12 ply, chunky", 5), ("E", "9 to 11", "14 ply, super bulky", 6), ("F", "5 to 8", "super bulky / jumbo", 7)]
_ys48_drows = "".join(f'<tr><th scope="row">Group {g}</th><td>{st}</td><td>{e(lab)}</td><td>{n} {e(_YS48_W[n]["name"])}</td><td>{_YS48_R[n][5]} m</td></tr>' for g, st, lab, n in _ys48_drops)

YS48_NAMES = f'''<h2 id="names">Pattern says 8 ply, aran or DROPS group C? Translate it</h2>
<p>Patterns from the UK, Australia, New Zealand and Europe name yarn differently from US labels. "Ply" here is a thickness name, not the number of strands twisted together, so an 8 ply yarn might be made of two or three plies. Pick the name your pattern uses to see its weight number, then send it to the calculator.</p>
<div class="sheet" style="margin:16px 0">
<div class="field"><label for="yn-t">What does the pattern call the yarn?</label><select id="yn-t">{_ys48_opts()}</select></div>
<div class="result" aria-live="polite" id="yn-out" style="margin-top:12px"></div>
<p style="margin-top:10px"><button type="button" class="btn" id="yn-p">Use as the pattern's yarn</button> <button type="button" class="btn ghost" id="yn-m">Use as my yarn</button></p>
</div>
<p>The trap people fall into most is Australian <strong>8 ply</strong>: it is DK, one weight thinner than worsted. A worsted yarn in an 8 ply pattern makes a bigger, stiffer piece. UK <strong>aran</strong> and US <strong>worsted</strong> share weight 4, but aran is a little thicker, so check your gauge before you buy the lot. The full list of names is on our <a href="{href("yarn-weights.html")}#w3">yarn weight chart</a>.</p>
<h3>DROPS yarn groups A to F</h3>
<p>DROPS (Garnstudio) patterns name a yarn group instead of a weight. DROPS says any yarn in the same group can be swapped for another in its patterns, and the group is set by how many stitches knit 10 cm. To use a non-DROPS yarn, match that gauge:</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">DROPS group</th><th scope="col">Stitches in 10 cm</th><th scope="col">DROPS labels it</th><th scope="col">Closest weight</th><th scope="col">Typical m per 100 g</th></tr></thead><tbody>{_ys48_drows}</tbody></table></div>
<p class="note" style="margin-top:12px">Groups and stitch ranges from Garnstudio's DROPS yarn groups page; the closest Craft Yarn Council weight and the length per 100 g (Yarn.com's ranges) are our matching. Group A sits between fingering and sport, and F between super bulky and jumbo.</p></div>
<div class="narrow prose">
<p>DROPS also lets you hold thin yarns together for a thicker group. It writes this as <strong>A + A = C</strong>:</p>
{_ys48_svg()}
<ul><li><strong>2 strands of A = C</strong>, 3 of A = D, 4 of A = E, 8 of A = F</li>
<li><strong>2 strands of B = D</strong></li>
<li><strong>2 strands of C = E</strong>, 4 of C = F; 2 of E = F</li></ul>
<p>Note that two DROPS group B yarns make group D (chunky), while the general rule of thumb in our table below says two DK strands act like worsted or aran. Both can be true: it depends on the yarns and your tension. Hold the two strands together for a swatch and count the stitches in 10 cm, then pick the group or weight that matches. Set <strong>Strands</strong> to "Held double" in the calculator so it doubles the length you need.</p>'''

YS48_FAQ = [
    ("What is 8 ply yarn in US terms?", "Australian and New Zealand 8 ply is DK weight, Craft Yarn Council weight 3 (light). It's thinner than US worsted, which is 10 ply. Look for about 180 to 240 m per 100 g and 21 to 24 stitches in 10 cm."),
    ("What does DROPS yarn group C mean?", "DROPS group C is a yarn that knits 16 to 19 stitches in 10 cm, which DROPS labels 10 ply, aran or worsted. Any weight 4 yarn that matches that gauge can stand in, and two strands of group A held together also make group C."),
    ("Is UK aran the same as US worsted?", "Nearly. Both are weight 4 and about 10 ply, but aran is a little thicker. A worsted usually works in an aran pattern; knit or crochet a swatch and go up a needle or hook size if the fabric is too tight."),
]
