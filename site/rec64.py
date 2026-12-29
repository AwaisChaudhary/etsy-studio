# 29 Dec 2026 RECOVERY run 64: improve /macrame-cord-calculator (exec'd from crafts.py just before its page() call).
# Patches mc (page body) and mc_faq in place. Drawing, tables, tool and wording are ours.
# Sources (read 29 Dec 2026): Marching North "How to estimate macrame cord length" (pub. 16 Jul 2021, mod. 19 Aug 2026:
# thicker cord needs more length; 3-ply uses more than single strand; tie test knots, mark where the cord leaves the knot,
# untie and measure); Marching North "Macrame troubleshooting: no more running out of cord" (pub. 11 Jul 2025, mod. 13 Jul 2026:
# bigger cord than the pattern -> cut longer; 4 mm in place of 3 mm -> about 33% longer; rope in place of string -> longer;
# unroll cord to measure its size); Sew Guide "How much cord for macrame" (upd. 5 May 2024: two square knots on 4 mm cord,
# mark, undo, measure, scale up; the thicker the cord the more you need); The Creative Folk "Macrame cord size chart"
# (mod. 11 Mar 2022: 1-2 mm jewellery/micro, 3-5 mm wall decor, plant holders, mandalas, placemats, bags; 6+ mm bold pieces,
# curtains); Gathered "Best macrame cords" (mod. 6 Jan 2025: single twist 1.5-9 mm, 3-ply 3-20 mm, braided usually 3 or 5 mm).
_N4, _B4, _T4, _M4, _C4 = "#1f2a44", "#b8326a", "#2f8f8a", "#6b6458", "#c9a874"


def _t4(x, y, t, s=12, a="start", f=_N4, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _sample64_svg():
    s = '<rect width="560" height="300" rx="12" fill="#f6f1e6"/>'
    s += _t4(150, 28, "1. Tie a short sample", 15, "middle", w="700")
    s += _t4(420, 28, "2. Untie it and measure", 15, "middle", w="700")
    # left: 4 cords with 3 square knots
    for x in (120, 140, 160, 180):
        s += f'<path d="M{x} 50 V250" stroke="{_C4}" stroke-width="6" stroke-linecap="round"/>'
    for i in range(3):
        y = 100 + i * 34
        s += f'<ellipse cx="150" cy="{y}" rx="42" ry="13" fill="{_C4}" stroke="#8a6a3a" stroke-width="1.5"/>'
        s += f'<path d="M112 {y} q38 -10 76 0" fill="none" stroke="#8a6a3a" stroke-width="1.5"/>'
    s += f'<path d="M100 82 h100 M100 186 h100" stroke="{_B4}" stroke-width="2.5" stroke-dasharray="5 3"/>'
    s += f'<path d="M214 82 V186" stroke="{_T4}" stroke-width="2"/><path d="M208 82 h12 M208 186 h12" stroke="{_T4}" stroke-width="2"/>'
    s += _t4(222, 130, "sample", 14) + _t4(222, 145, "length", 14)
    s += _t4(150, 274, "pen marks where the outer cord", 14, "middle", _M4) + _t4(150, 288, "goes in and comes out", 14, "middle", _M4)
    # right: straightened cord
    s += f'<path d="M420 50 V250" stroke="{_C4}" stroke-width="6" stroke-linecap="round"/>'
    s += f'<path d="M404 70 h32 M404 226 h32" stroke="{_B4}" stroke-width="2.5"/>'
    s += f'<path d="M456 70 V226" stroke="{_T4}" stroke-width="2"/><path d="M450 70 h12 M450 226 h12" stroke="{_T4}" stroke-width="2"/>'
    s += _t4(466, 142, "cord", 14) + _t4(466, 157, "used", 14)
    s += _t4(420, 274, "cord used ÷ sample length", 14, "middle", _M4) + _t4(420, 288, "= your own multiplier", 14, "middle", _M4, "700")
    return ('<figure class="ts-fig mc-fig"><svg viewBox="0 0 560 300" role="img" aria-label="Left: a short sinnet of three square knots with pen marks above and below it, '
            'and the sample length measured between them. Right: the outer cord untied and laid straight, with the cord used measured between the same two marks. '
            'Cord used divided by sample length is your own multiplier.">' + s +
            '</svg><figcaption class="note">Our own drawing. Measure the outer (working) cord: it uses the most.</figcaption></figure>')


_MC64_TOOL = '''<div class="tool"><div class="sheet" id="mct-form">
<div class="row2"><div class="field"><label for="mct-s">Sample length (knotted part)</label><input type="number" id="mct-s" value="2" min="0.1" step="0.1" inputmode="decimal"></div>
<div class="field"><label for="mct-c">Outer cord used for the sample</label><input type="number" id="mct-c" value="9" min="0.1" step="0.1" inputmode="decimal"><span class="note">Between your two pen marks, untied and straight.</span></div></div>
<div class="row2"><div class="field"><label for="mct-l">Finished length of your piece</label><input type="number" id="mct-l" value="18" min="1" step="0.5" inputmode="decimal"></div>
<div class="field"><label for="mct-f">Fringe length</label><input type="number" id="mct-f" value="6" min="0" step="0.5" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="mct-fold">Cords</label><select id="mct-fold"><option value="2">Folded in half (lark's head)</option><option value="1">Single</option></select></div>
<div class="field"><label for="mct-n">Number of cords</label><input type="number" id="mct-n" value="18" min="1" max="200" step="1" inputmode="numeric"></div></div>
<div class="field"><label for="mct-u">Units</label><select id="mct-u"><option value="in">inches</option><option value="cm">cm</option></select></div>
</div><div class="result" aria-live="polite" id="mct-out"></div></div>'''

_mc64_sample = f'''<h2 id="sample">Measure your own knots: the sample test</h2>
<p><strong>Short answer:</strong> tie a short sample of the main knot in your real cord, mark where it starts and ends, untie it and measure the outer cord. <strong>Cord used ÷ sample length</strong> is your own multiplier, which beats the 4× rule whenever your cord, knot or tension is different from the pattern's.</p>
{_sample64_svg()}
<ol><li><strong>Cut two to four cords</strong> of the cord you'll actually use, about 1 m (40 in) each.</li>
<li><strong>Tie a short sinnet</strong> of your main knot, such as 3 square knots, with your normal tension.</li>
<li><strong>Mark the outer cord</strong> with a pen where it goes into the first knot and comes out of the last, and measure the knotted sample.</li>
<li><strong>Untie it</strong>, lay the cord straight and measure between the marks. Put both numbers in the tool below.</li></ol>
{_MC64_TOOL}
<p class="note" style="margin-top:12px">Our maths: cut length = (finished length × your multiplier + fringe) × 2 for folded cords, with 10% spare on the total. For a piece with long gaps between knots, the unknotted parts only use their own length, so the result is on the safe side. The filler cords in the middle of a square knot use far less than the outer ones.</p>'''

_mc64_thick = '''<h2 id="thickness">Using a thicker or thinner cord than the pattern</h2>
<p><strong>Short answer:</strong> thicker cord takes more length per knot, so cut longer cords; thinner cord, shorter. As a rough guide, scale the pattern's cut lengths by <strong>your cord size ÷ the pattern's cord size</strong>: 4 mm cord in a 3 mm pattern needs about a third more. Then run a quick sample test, because cord type changes it too.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Pattern cord</th><th scope="col">Your cord</th><th scope="col">Rough change to each cut length</th><th scope="col">Pattern says 120 in, cut about</th></tr></thead><tbody>
''' + "".join(f'<tr><td>{a} mm</td><td>{b} mm</td><td>{"+" if b > a else "−"}{abs(round((b / a - 1) * 100))}%</td><td>{round(120 * b / a)} in ({round(120 * b / a * 2.54)} cm)</td></tr>' for a, b in ((3, 4), (3, 5), (4, 5), (4, 6), (5, 4), (5, 3))) + '''</tbody></table></div>
<p class="note">Our rough scaling; it matches Marching North's "about 33% longer" for 4 mm in place of 3 mm. Dense patterns may need a little more than this. Also note that the cord count changes: thicker cord fills the dowel with fewer cords (see <a href="#dowel">cords per dowel</a>), so check the pattern's width too.</p>
<ul><li><strong>Cord type matters as well.</strong> Stiffer cord uses more length than soft cord: single-strand string uses the least, braided cord more, and 3-ply rope the most, so add a little when you swap string for rope.</li>
<li><strong>Measure the cord itself, not the label.</strong> Unroll a length and measure it flat: cord wound on a spool is squashed and looks thinner than it is.</li>
<li><strong>Pulling tighter or looser</strong> than the pattern maker changes it too, which is another reason to tie a sample.</li></ul>
<h3>Which cord size for which project</h3>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Cord size</th><th scope="col">About</th><th scope="col">Good for</th></tr></thead><tbody>
<tr><td>1 to 2 mm</td><td>under 1/16 in</td><td>Jewellery, bracelets, micro macrame; fits through beads</td></tr>
<tr><td>2 to 3 mm</td><td>about 1/8 in</td><td>Keychains, feathers, earrings, small ornaments</td></tr>
<tr><td>3 to 5 mm</td><td>1/8 to 3/16 in</td><td>Wall hangings, plant hangers, mandalas, placemats, bags: the beginner range</td></tr>
<tr><td>6 mm and up</td><td>1/4 in and up</td><td>Big, bold wall hangings, curtains, chunky pieces that fill space fast</td></tr></tbody></table></div>
<p class="note">Size ranges from The Creative Folk and Gathered; inch sizes are our conversions, rounded. Single-strand string usually comes in about 1.5 to 9 mm, 3-ply rope 3 mm and up, and braided cord mostly in 3 or 5 mm.</p>'''

_i = mc.index('<h2 id="fix">')
mc = mc[:_i] + _mc64_sample + "\n" + _mc64_thick + "\n" + mc[_i:]
_e = mc.index('<p>See all ten beginner knots drawn step by step')
mc = mc[:_e] + ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> the 4× and 8× rules, the sample test and the advice on thicker cord '
                'were checked against Marching North\'s guides to estimating cord length and running out of cord, Sew Guide\'s cord length guide and beginner patterns '
                'from Sarah Maker, Mary Maxim and BHG; cord sizes against The Creative Folk\'s cord size chart and Gathered\'s cord buying guide; feather cut lists '
                'against the tutorials named in that table. Cords per dowel, spools, the size scaling and the cut lists are our own maths and are estimates. '
                'The drawings, tables and tools are our own. Last checked 29 December 2026.</div>\n') + mc[_e:]
mc = mc.replace("Updated 22 December 2026. Also on this page: ",
                'Updated 29 December 2026. Also on this page: <a href="#sample">the sample test</a>, <a href="#thickness">thicker or thinner cord</a>, ', 1)
assert all(x in mc for x in ('id="sample"', 'id="thickness"', 'id="mct-out"', "Updated 29 December 2026", "Last checked 29 December 2026"))

mc_faq += [
    ("How do I work out exactly how much macrame cord my knots use?", "Tie a short sample of your main knot in the real cord, mark the outer cord where it enters the first knot and leaves the last, then untie and measure it. Divide the cord used by the sample length to get your own multiplier, and multiply your finished length by it (then double it for folded cords and add the fringe)."),
    ("Does thicker macrame cord need longer cords?", "Yes. Thicker cord takes more length in every knot. As a rough guide, scale the pattern's lengths by your cord size divided by the pattern's: 4 mm cord in a 3 mm pattern needs about a third more, 5 mm about two thirds more."),
    ("Can I use 5 mm cord instead of 3 mm for a macrame pattern?", "Yes, but cut each cord about two thirds longer, and expect fewer cords to fit across the same dowel, so the piece will be wider or need fewer cords. Tie a quick sample to check before you cut them all."),
    ("Does 3-ply macrame rope use more cord than single strand?", "Yes. Stiffer cord takes up more length, so 3-ply rope uses the most, braided cord a bit less and soft single-strand string the least. Add a little extra when you swap string for rope."),
]
