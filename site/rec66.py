# 29 Dec 2026 RECOVERY run 66: improve /how-to-knit-cables (exec'd from plan15.py just before its SHOP_FOR/page() call).
# Patches ckp (page body) and ck_faq in place. Drawings, tables, the bind-off planner and wording are ours.
# Sources (read 29 Dec 2026): Yarnspirations "Understanding knitting symbols" (4 Jun 2023, Craft Yarn Council symbols:
# 2/2 RC sl 2 to cn, hold in back, k2, k2 from cn; 2/2 LC hold in front, k2, k2 from cn; 2/2 RPC hold in back, k2, p2 from cn;
# 2/2 LPC hold in front, p2, k2 from cn; 1/1 RC = RT, 1/1 LC = LT; 2/1 and 3/3 versions); Brooklyn Tweed abbreviations (LT: sl 1 to cn,
# hold in front, k1, k1 from cn; RT: hold in back); Vogue Knitting "Terms & abbreviations" (cable needle to the front crosses left,
# to the back crosses right; LT/RT = one stitch crossed over another); LoveCrafts "Knitting abbreviations explained" (29 May 2026:
# LC/RC, cross 2 L / cross 2 R); Brooklyn Tweed "Binding off cabled fabrics" (stitches are compressed in cables but expand at the
# edge, so the bind-off flares; work 2 together out of every 4 stitches over the cables, or 1 in 3 for a firmer edge);
# Knitting WIP "How to prevent cable flare" (31 Oct 2012: k2tog over each cable on the row before the bind-off; the cast-on end
# can flare too). Mary Maxim "How to knit a cable decrease" (decrease worked inside a cable cross).
_N6, _B6, _T6, _G6, _P6 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#9a93a8"


def _t6(x, y, t, s=13, a="middle", f=_N6, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s * 1.45:.0f}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _purl6(x0, x1, y0, y1):
    out = ""
    for y in range(y0, y1, 16):
        for x in range(x0, x1, 18):
            out += f'<path d="M{x} {y + 5} q7 -7 14 0" fill="none" stroke="{_P6}" stroke-width="2.4"/>'
    return out


def _cross66_svg():
    s = '<rect width="660" height="300" fill="#fff"/>'
    # panel 1: 2/2 LC (C4F) knit over knit
    s += _purl6(20, 60, 50, 240) + _purl6(160, 200, 50, 240)
    s += f'<path d="M90 250 V200 C90 160 130 150 130 110 V40" stroke="{_T6}" stroke-width="26" fill="none" opacity=".55"/>'
    s += f'<path d="M130 250 V200 C130 160 90 150 90 110 V40" stroke="{_T6}" stroke-width="26" fill="none" stroke-linecap="butt"/>'
    s += f'<path d="M130 250 V200 C130 160 90 150 90 110 V40" stroke="#fff" stroke-width="2" fill="none" stroke-dasharray="4 8"/>'
    s += _t6(110, 26, "2/2 LC (C4F)", 13, w="700") + _t6(110, 280, "knit over knit", 12)
    # panel 2: 2/2 LPC knit travels left over purl
    s += _purl6(240, 420, 50, 240)
    s += f'<path d="M370 250 V210 C370 170 300 150 300 110 V40" stroke="#fff" stroke-width="34" fill="none"/>'
    s += f'<path d="M370 250 V210 C370 170 300 150 300 110 V40" stroke="{_B6}" stroke-width="26" fill="none"/>'
    s += f'<path d="M370 250 V210 C370 170 300 150 300 110 V40" stroke="#fff" stroke-width="2" fill="none" stroke-dasharray="4 8"/>'
    s += _t6(330, 26, "2/2 LPC", 13, w="700") + _t6(330, 280, "knit travels over purl", 12)
    # panel 3: 1/1 LT twist
    s += _purl6(470, 515, 50, 240) + _purl6(600, 645, 50, 240)
    for k in range(4):
        y = 230 - k * 48
        s += f'<path d="M565 {y + 20} C565 {y} 545 {y - 6} 545 {y - 28}" stroke="{_G6}" stroke-width="12" fill="none" opacity=".55"/>'
        s += f'<path d="M545 {y + 20} C545 {y} 565 {y - 6} 565 {y - 28}" stroke="{_G6}" stroke-width="12" fill="none"/>'
    s += _t6(555, 26, "1/1 LT", 13, w="700") + _t6(555, 280, "one over one, every row", 12)
    return ('<figure class="co-fig"><svg viewBox="0 0 660 300" role="img" aria-label="Three crossings side by side: a four-stitch left cable with knit over knit, '
            'a left purl cross where a knit band travels over purl stitches, and a one-over-one left twist">' + s +
            '</svg><figcaption class="note">Our own drawing. Grey arcs are purl bumps; the darker band is the one in front.</figcaption></figure>')


def _flare66_svg():
    s = '<rect width="620" height="290" fill="#fff"/>'
    def rope(cx, y0, y1):
        o = ""
        for y in range(y0, y1, 34):
            o += f'<path d="M{cx - 9} {y + 34} C{cx - 9} {y + 18} {cx + 9} {y + 16} {cx + 9} {y}" stroke="{_T6}" stroke-width="8" fill="none" opacity=".55"/>'
            o += f'<path d="M{cx + 9} {y + 34} C{cx + 9} {y + 18} {cx - 9} {y + 16} {cx - 9} {y}" stroke="{_T6}" stroke-width="8" fill="none"/>'
        return o
    # left: flared bind-off
    s += f'<path d="M50 250 L50 90 C50 70 30 62 22 52 L268 52 C260 62 240 70 240 90 L240 250 Z" fill="#f6f1e7" stroke="{_N6}" stroke-width="2.5"/>'
    s += rope(95, 80, 250) + rope(145, 80, 250) + rope(195, 80, 250)
    for cx in (95, 145, 195):
        s += f'<path d="M{cx - 9} 80 C{cx - 14} 70 {cx - 22} 60 {cx - 26} 54 M{cx + 9} 80 C{cx + 14} 70 {cx + 22} 60 {cx + 26} 54" stroke="{_T6}" stroke-width="8" fill="none"/>'
    s += f'<path d="M18 40 L50 40 M272 40 L240 40" stroke="{_B6}" stroke-width="2.5"/>'
    s += _t6(145, 30, "Plain bind-off", 16, w="700") + _t6(145, 280, "edge flares out", 16)
    # right: decreased before bind-off
    s += f'<rect x="380" y="52" width="190" height="198" fill="#f6f1e7" stroke="{_N6}" stroke-width="2.5"/>'
    s += rope(425, 52, 250) + rope(475, 52, 250) + rope(525, 52, 250)
    for cx in (425, 475, 525):
        s += f'<circle cx="{cx}" cy="60" r="5" fill="{_B6}"/>'
    s += _t6(475, 30, "k2tog over cables first", 16, w="700") + _t6(475, 280, "edge stays straight", 16)
    return ('<figure class="co-fig"><svg viewBox="0 0 620 290" role="img" aria-label="Two cabled swatches: the left one widens at the bound-off top edge, '
            'the right one, with a decrease over each cable before binding off, stays straight">' + s +
            '</svg><figcaption class="note">Our own drawing. The berry dots mark one decrease over each cable on the last row.</figcaption></figure>')


_CK66_TOOL = '''<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Bind-off decrease planner</h3>
<div class="row2"><div class="field"><label for="cfl-n">Number of cables across the row</label><input type="number" id="cfl-n" value="3" min="1" max="40" step="1" inputmode="numeric"></div>
<div class="field"><label for="cfl-w">Stitches in each cable</label><select id="cfl-w"><option value="4">4 (C4, 2/2)</option><option value="6" selected>6 (C6, 3/3)</option><option value="8">8 (C8, 4/4)</option><option value="10">10</option><option value="12">12 (C12, 6/6)</option></select></div></div>
<div class="row2"><div class="field"><label for="cfl-t">Stitches on the needle now (optional)</label><input type="number" id="cfl-t" value="" min="0" max="2000" step="1" inputmode="numeric" placeholder="e.g. 96"></div>
<div class="field"><span class="label" id="cfl-s-l">How firm</span><div class="seg" role="group" aria-labelledby="cfl-s-l" id="cfl-s"><button type="button" data-v="4" aria-pressed="true">1 in every 4</button><button type="button" data-v="3" aria-pressed="false">1 in every 3 (firmer)</button></div></div></div>
</div><div class="result" aria-live="polite" id="cfl-out"></div></div>'''

_ck66_abbr = f'''<h2 id="abbreviations">Cable abbreviations decoded: 2/2 LC, C4F, LPC, RPC, LT and RT</h2>
<p><strong>Short answer:</strong> the numbers say how many stitches cross: <strong>2/2</strong> means 2 stitches cross over 2. <strong>L</strong> (left, or F for front) holds the cable needle in front; <strong>R</strong> (right, or B for back) holds it behind. <strong>C</strong> means all the stitches are knitted. <strong>PC</strong> (purl cross) means the stitches that end up behind are purled, so a knit band travels across a purl background. These are the Craft Yarn Council symbols used by Yarnspirations; older patterns write the same moves as C4F, C4B, T4F or Cr4L, so always check the pattern's key.</p>
{_cross66_svg()}</div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Written as</th><th scope="col">You may also see</th><th scope="col">Cable needle</th><th scope="col">What you work</th></tr></thead><tbody>
<tr><td><strong>1/1 LT</strong></td><td>LT, 1/1 LC, 2-st LC</td><td>1 st, in front</td><td>k1, then k1 from the cable needle</td></tr>
<tr><td><strong>1/1 RT</strong></td><td>RT, 1/1 RC, 2-st RC</td><td>1 st, at the back</td><td>k1, then k1 from the cable needle</td></tr>
<tr><td><strong>2/2 LC</strong></td><td>C4F, C4L, cross 2 L</td><td>2 sts, in front</td><td>k2, then k2 from the cable needle</td></tr>
<tr><td><strong>2/2 RC</strong></td><td>C4B, C4R, cross 2 R</td><td>2 sts, at the back</td><td>k2, then k2 from the cable needle</td></tr>
<tr><td><strong>2/2 LPC</strong></td><td>often T4F or Cr4L</td><td>2 sts, in front</td><td><strong>p2</strong>, then k2 from the cable needle</td></tr>
<tr><td><strong>2/2 RPC</strong></td><td>often T4B or Cr4R</td><td>2 sts, at the back</td><td>k2, then <strong>p2</strong> from the cable needle</td></tr>
<tr><td><strong>2/1 LPC</strong></td><td>often T3F</td><td>2 sts, in front</td><td>p1, then k2 from the cable needle</td></tr>
<tr><td><strong>2/1 RPC</strong></td><td>often T3B</td><td>1 st, at the back</td><td>k2, then p1 from the cable needle</td></tr>
<tr><td><strong>3/3 LC, 3/3 RC</strong></td><td>C6F, C6B</td><td>3 sts, front / back</td><td>k3, then k3 from the cable needle</td></tr>
<tr><td><strong>4/4 LC, 4/4 RC</strong></td><td>C8F, C8B</td><td>4 sts, front / back</td><td>k4, then k4 from the cable needle</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Cross definitions from the Craft Yarn Council symbols on Yarnspirations and the Brooklyn Tweed abbreviation list. The "you may also see" names vary between designers (T, Tw and Cr are used for different things), so the pattern's own key always wins.</p></div>
<div class="narrow prose">
<p>An easy check: the stitch that ends up on <strong>top</strong> is the one that leans the way of the letter. A purl cross moves your cable sideways one step each time, which is how zigzag, diamond and honeycomb panels are built. Write out a plain rope with the <a href="#ckw-out">cable writer above</a>, or look up any other code in our <a href="{href("knitting-abbreviations.html")}">knitting abbreviations list</a>.</p>
'''

_ck66_flare = f'''<h2 id="flare">Why cables flare at the bind-off, and the fix</h2>
<p><strong>Short answer:</strong> cables squeeze the fabric in, but a bind-off lets every stitch lie flat, so the top edge springs out wider than the knitting below. Decrease over each cable as you bind off: Brooklyn Tweed works <strong>2 stitches together out of every 4</strong> cable stitches (or 1 in every 3 for a firmer edge). Knitting WIP does the same with a k2tog in each cable on the row before the bind-off. Leave the purl stitches between the cables as they are.</p>
{_flare66_svg()}
<ol><li><strong>Find the cable stitches</strong> on the last right-side row. Put a removable marker either side of each cable so you know where to decrease.</li>
<li><strong>Decrease inside each cable.</strong> Use the planner below for where the k2togs go. Work them on a row before the bind-off, or bind off and knit the k2tog as you reach it.</li>
<li><strong>Bind off in pattern</strong>, knitting the knits and purling the purls, not too tight. Check the edge is as wide as the body just below it.</li></ol>
<p>The cast-on edge of a cable piece can spread the same way. If it bothers you, cast on with a provisional cast-on and bind off that end later with the same decreases, as Knitting WIP did, so both ends match.</p>
{_CK66_TOOL}
'''

_h = '<h2>Best yarn and needles for a first cable project</h2>'
_i = ckp.index(_h)
ckp = ckp[:_i] + _ck66_abbr + _h + ckp[_i + len(_h):]
_h = '<h2>Cable knitting problems and fixes</h2>'
_i = ckp.index(_h)
ckp = ckp[:_i] + _ck66_flare + _h + ckp[_i + len(_h):]
ckp = ckp.replace('<li><strong>Lost count of rows:</strong>', '<li><strong>Top edge wider than the rest:</strong> that is cable flare; decrease over each cable as you bind off (<a href="#flare">see above</a>).</li>\n<li><strong>Lost count of rows:</strong>', 1)
_q = ckp.index('</div>', ckp.index('<div class="quick">')) + 6
ckp = ckp[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 29 December 2026. Also on this page: <a href="#abbreviations">cable abbreviations decoded</a> (LC, RC, LPC, RPC, LT, RT), '
                  '<a href="#flare">stopping flare at the bind-off</a> with a decrease planner.</p>') + ckp[_q:]
_old = ckp[ckp.index('<p class="note">Cable technique and chart conventions'):]
_old = _old[:_old.index('</p>') + 4]
ckp = ckp.replace(_old, '<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> the cable steps and chart reading were checked against LoveCrafts, Knit Picks and Dummies; '
                  'the abbreviation table against the Craft Yarn Council symbols on Yarnspirations, Brooklyn Tweed, Vogue Knitting and LoveCrafts; the bind-off fix against Brooklyn Tweed and Knitting WIP, '
                  'which both decrease over the cables before or during the bind-off. The extra-yarn figure is our own estimate. Drawings, tables, the cable writer and the decrease planner are our own. '
                  'Last checked 29 December 2026.</div>')
assert all(x in ckp for x in ('id="abbreviations"', 'id="flare"', 'id="cfl-out"', "Updated 29 December 2026", "Last checked 29 December 2026", "Top edge wider"))
assert 'Cable technique and chart conventions' not in ckp
ck_faq += [
    ("What does 2/2 LPC mean in knitting?", "Left purl cross: slip 2 stitches to a cable needle and hold it in front, purl 2 from the left needle, then knit the 2 from the cable needle. The knit stitches move one step to the left over the purl background."),
    ("What is the difference between C4F and T4F?", "Both hold the cable needle in front. In C4F you knit all 4 stitches, so two knit columns swap places. In a T4F-style cross the stitches that go behind are purled, so a knit band travels over purl. Check your pattern's key, as T codes vary between designers."),
    ("Why does my cable knitting flare at the bind-off?", "Cables pull the fabric in, but the bound-off stitches lie flat and spread out. Decrease over each cable as you bind off, about 1 stitch in every 4 cable stitches, and the edge stays as wide as the body."),
    ("How many stitches should I decrease over a cable when binding off?", "About 1 in every 4 cable stitches: 1 over a 4-stitch cable, 1 or 2 over a 6-stitch cable and 2 over an 8-stitch cable. For a firmer edge decrease 1 in every 3. Leave the purl stitches between cables alone."),
]
