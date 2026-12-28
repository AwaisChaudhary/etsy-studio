# 28 Dec 2026 RECOVERY run 58: /hat-size-chart
# + own measuring drawing (#measure), "Know their shop hat size?" fitted-size converter table (#cap-sizes),
# jump links, how-we-checked box, 4 FAQs. Executed from build.py just before the hat-size-chart page() call;
# edits the finished `ht` string and extends ht_faq.
# Sources (read 28 Dec 2026):
#  New Era Cap "New Era cap size guide": 7 = 22 in (55.8 cm), 7 1/8 = 22 3/8, 7 1/4 = 22 3/4, ... 8 = 25 in (63.5 cm):
#    each 1/8 fitted size = 3/8 in; measure level about 1 in above the eyebrows, above the ears, round the widest part at the back;
#    no tape: use string and a ruler; between sizes round up.
#  Village Hat Shop "How to determine your hat size": S 6 3/4-6 7/8 (54-55 cm), M 7-7 1/8 (56-57), L 7 1/4-7 3/8 (58-59),
#    XL 7 1/2-7 5/8 (60-61), XXL 7 3/4-7 7/8 (62-63); measure where the hat sits, round up between sizes.
#  Barbour "Hats & caps size guide": tape where the hat sits, about 2.5 cm (1 in) above eyebrows and ears; flat cap 57 cm = 7,
#    letter sizes S 54-56 / M 57-58 / L 59-60 / XL 61-62 cm (brands differ by about 1 cm).
#  Craft Yarn Council head circumference chart (already cited on the page) for the craft sizes.
# Fitted size -> head: New Era's rule (22 in at size 7, +3/8 in per 1/8 size), about fitted size x 3.14. Cast-on is our maths.
_N8, _B8, _T8, _G8, _M8 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"
def _t8(x, y, t, s=12, a="middle", f=_N8, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

def _frac8(v):
    w = int(v); n = round((v - w) * 8)
    if n == 8: return str(w + 1)
    if n == 0: return str(w)
    from math import gcd
    g = gcd(n, 8)
    return f"{w}&nbsp;{n // g}/{8 // g}"

_HT58_LET = {6.75: "S", 6.875: "S", 7: "M", 7.125: "M", 7.25: "L", 7.375: "L", 7.5: "XL", 7.625: "XL", 7.75: "XXL", 7.875: "XXL", 8: "XXXL"}
_ht58_rows = ""
for _fs in (6.75, 6.875, 7, 7.125, 7.25, 7.375, 7.5, 7.625, 7.75, 7.875, 8):
    _hd = 22 + (_fs - 7) * 3
    _ht58_rows += (f'<tr><td><strong>{_frac8(_fs)}</strong></td><td>{_frac8(_hd)} in<br><span class="muted">{_hd * 2.54:.0f} cm</span></td>'
                   f'<td>{_HT58_LET[_fs]}</td><td>{_hd * 0.88:.1f} in</td><td>{ht_co(_hd, 18)}</td></tr>')
assert "<td><strong>7&nbsp;1/4</strong></td><td>22&nbsp;3/4 in" in _ht58_rows and "<td><strong>8</strong></td><td>25 in" in _ht58_rows

def _ht58_svg():
    s = ['<figure class="ht-fig"><svg viewBox="0 0 560 250" role="img" aria-label="Two drawings. Left: a head seen from the side with the tape measure level across the forehead about one inch above the eyebrows, above the ear and round the widest part at the back. Right: a hat the person already wears laid flat, measured straight across and from the brim edge to the top; double the width to get the distance around.">']
    # left: head profile
    s.append('<path d="M150 40 C205 38 236 78 232 128 C230 152 222 170 214 184 L212 214 L160 214 L158 196 C140 196 120 192 116 178 L112 160 L100 152 L110 140 L104 126 C102 80 112 42 150 40Z" fill="#fbf8f1" stroke="' + _N8 + '" stroke-width="2"/>')
    s.append(f'<path d="M180 120 C190 112 202 116 202 128 C202 142 192 150 182 146" fill="none" stroke="{_N8}" stroke-width="2"/>')  # ear
    s.append(f'<path d="M112 108 Q122 104 132 108" fill="none" stroke="{_M8}" stroke-width="2" stroke-linecap="round"/>')  # eyebrow
    s.append(f'<circle cx="124" cy="118" r="2.6" fill="{_N8}"/>')
    s.append(f'<path d="M106 92 C150 84 200 86 234 96" fill="none" stroke="{_G8}" stroke-width="7" stroke-linecap="round"/>')
    s.append(f'<path d="M106 92 C150 84 200 86 234 96" fill="none" stroke="{_N8}" stroke-width="1" stroke-dasharray="2 6"/>')
    s.append(f'<path d="M96 92 V108" stroke="{_B8}" stroke-width="1.5"/><path d="M92 92 H100 M92 108 H100" stroke="{_B8}" stroke-width="1.5"/>')
    s.append(_t8(88, 104, "about 1 in", 11, "end", _B8))
    s.append(_t8(244, 90, "widest part", 11, "start", _N8))
    s.append(_t8(244, 104, "at the back", 11, "start", _N8))
    s.append(_t8(170, 238, "Tape level, snug, above the ears", 12, "middle", _N8, "700"))
    # right: flat hat
    s.append(f'<path d="M370 196 V110 C370 60 410 44 440 44 C470 44 510 60 510 110 V196 Z" fill="{_T8}" fill-opacity="0.18" stroke="{_T8}" stroke-width="2"/>')
    for i in range(7):
        x = 380 + i * 20
        s.append(f'<path d="M{x} 170 V196" stroke="{_T8}" stroke-width="1.5"/>')
    s.append(f'<path d="M370 214 H510" stroke="{_B8}" stroke-width="2"/><path d="M370 208 V220 M510 208 V220" stroke="{_B8}" stroke-width="2"/>')
    s.append(_t8(440, 232, "across, flat: double it", 12, "middle", _B8, "700"))
    s.append(f'<path d="M528 44 V196" stroke="{_G8}" stroke-width="2"/><path d="M522 44 H534 M522 196 H534" stroke="{_G8}" stroke-width="2"/>')
    s.append(_t8(548, 124, "height", 11, "middle", _N8).replace("<text ", '<text transform="rotate(-90 548 124)" '))
    s.append(_t8(440, 24, "Or measure a hat they wear", 12, "middle", _N8, "700"))
    s.append('</svg><figcaption class="note">Our drawing. Left: where the tape goes. Right: a hat that already fits, laid flat without stretching.</figcaption></figure>')
    return "".join(s)

# 1) updated line + jump links right after the quick answer
_ht58_q = 'Make the hat 10 to 15 percent smaller than the head so it stays on.</div>'
assert ht.count(_ht58_q) == 1
ht = ht.replace(_ht58_q, _ht58_q + '<p class="note" style="margin-top:10px">Updated 28 December 2026. Also on this page: <a href="#measure">how to measure a head</a>, '
                '<a href="#cap-sizes">shop hat sizes (7 1/4, M, L) to head size</a>, the cast-on table and hat yarn amounts.</p>')

# 2) measuring section: replace the short paragraph with a fuller one + drawing
_ht58_m0 = '<h2>How do I measure a head for a hat?</h2>\n<p>Wrap a soft tape measure'
_i0 = ht.index(_ht58_m0); _i1 = ht.index('<h2>Why is a hat smaller than the head?</h2>')
ht = ht[:_i0] + ('<h2 id="measure">How do I measure a head for a hat?</h2>'
    '<p>Wrap a soft tape measure round the head where the hat will sit: across the forehead about 1 inch (2.5 cm) above the eyebrows, '
    'just above the ears and round the widest part at the back. Keep it level and snug, not tight. Hat shops and craft charts measure the same way, so the number works for both.</p>'
    + _ht58_svg() +
    '<ul><li><strong>No tape measure?</strong> Wrap a piece of string or yarn the same way, pinch where it meets, then lay it along a ruler.</li>'
    '<li><strong>Measure twice</strong> and use the larger number. Between two sizes, go up.</li>'
    '<li><strong>A surprise gift?</strong> Lay a hat they already wear flat without stretching it, measure straight across and double it. '
    'That gives the hat size, not the head, so use that number as your finished hat width and skip the ease. Or ask for their shop hat size and use the table below.</li>'
    '<li><strong>Babies:</strong> measure, or go by age in the chart above. A baby head grows several inches in the first year, so make it a little bigger rather than smaller.</li></ul>') + ht[_i1:]

# 3) shop / fitted hat size converter, placed before "How tall should a hat be?"
_ht58_h = '<h2>How tall should a hat be?</h2>'
assert ht.count(_ht58_h) == 1
ht = ht.replace(_ht58_h, '<h2 id="cap-sizes">Know their shop hat size? Convert it to head size</h2>'
    '<p><strong>Short answer:</strong> a fitted hat size is roughly the head size in inches divided by 3.14. Size 7 is a 22 in (56 cm) head, and each 1/8 size up adds about 3/8 in (1 cm). '
    'So if someone wears a 7&nbsp;1/4 cap, their head is about 22&nbsp;3/4 in, and you can knit or crochet for that.</p>'
    '<div class="tbl-wrap"><table><thead><tr><th scope="col">Fitted hat size</th><th scope="col">Head around</th><th scope="col">Usual letter size</th>'
    '<th scope="col">Knit beanie width (12% smaller)</th><th scope="col">Worsted cast-on (18 sts / 4 in)</th></tr></thead><tbody>' + _ht58_rows + '</tbody></table></div>'
    '<p class="note" style="margin-top:12px">Fitted sizes and inches follow New Era\'s cap size guide; letter sizes follow Village Hat Shop\'s chart. '
    'Brands differ by about 1 cm (Barbour, for example, calls 57 cm a size 7), and letter sizes are not standard, so treat S, M and L as a guide. '
    'The beanie width and cast-on (rounded to a multiple of 8) are our own maths, the same as the calculator at the top of the page.</p>'
    '<p>"One size fits most" knitted hats are usually made for heads of about 21 to 23 in, the Craft Yarn Council\'s average adult range. '
    'For a man with a large head (size 7&nbsp;1/2 or more) use the large adult size or type his head measurement into the calculator.</p>'
    + _ht58_h)

# 4) how-we-checked box at the end of the prose section
_ht58_end = 'works out the cast-on the same way.</p></div></section>'
assert ht.count(_ht58_end) == 1
ht = ht.replace(_ht58_end, 'works out the cast-on the same way.</p>'
    '<div class="note" style="margin:18px 0 6px"><strong>How we checked this page:</strong> head ranges come from the Craft Yarn Council\'s head circumference chart and hat heights from Knit Picks; '
    'the measuring method and fitted hat sizes were checked against New Era, Village Hat Shop and Barbour\'s size guides, which agree to within about 1 cm. '
    'Ease, cast-on counts, crown sizes and yarn amounts are our own calculations and say so where they appear. Drawings, tables and wording are our own. Last checked 28 December 2026.</div></div></section>')
assert 'id="measure"' in ht and 'id="cap-sizes"' in ht and "Last checked 28 December 2026" in ht

ht_faq += [
    ("What is hat size 7 1/4 in inches?", "About 22 3/4 inches (58 cm) around the head. Each 1/8 hat size is about 3/8 inch, so 7 is 22 in and 7 1/2 is 23 1/2 in. For a knitted beanie for that head, make the hat about 20 inches around."),
    ("What head size is a medium hat?", "Usually about 22 to 22 1/4 inches (56 to 57 cm), fitted size 7 to 7 1/8. Letter sizes are not standard, so check the brand's own chart when you can."),
    ("How do I find someone's hat size without asking?", "Lay a knitted hat they already wear flat without stretching it, measure straight across and double it. Use that as the finished hat width. You can also check the size label inside a cap they wear and convert it with the table on this page."),
    ("Where do you measure your head for a hat?", "Round the forehead about 1 inch above the eyebrows, just above the ears and over the widest part at the back, keeping the tape level and snug. If you are between sizes, go up."),
]
