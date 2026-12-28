# 28 Dec 2026 RECOVERY run 60: improve /how-to-knit-socks (exec'd from plan45.py just before its SHOP_FOR/page() call).
# Patches skn (page body) and skn_faq in place. Drawing, tables and wording are ours.
# Sources (read 28 Dec 2026): LoveCrafts "3 ways to knit a sock heel" (8 Sep 2026: short-row heel on half the stitches until
# about a quarter of the cast-on is unworked, same top-down or toe-up; afterthought heel: unpick one row later, pick up,
# decrease and graft; simulated flap: increase each side every other round, then turn); Knit Picks "Heels and toes glossary"
# (square/Dutch, round/French, short-row heels; short-row suits variegated yarn); addi "Which heel is the best for my foot?"
# (modified 30 Oct 2026: short-row heels rounder and shorter, suit short round feet, can gap if loose; flap-and-gusset suits
# longer feet and doesn't slip, gusset decreases change instep fit; fleegle-style increases adjust for a high instep);
# Quince & Co "Toe up vs cuff down" (22 Oct 2024) and SweetGeorgia Yarns "Top-down vs toe-up socks" (updated 6 Nov 2023);
# Darn Tough "Why you don't want 100% merino wool socks" (9 Apr 2024: nylon added for durability, a little elastane for fit).
_N6, _B6, _T6, _G6, _M6 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"


def _t6(x, y, t, s=12, a="middle", f=_N6, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _sock6(ox):
    # a sock seen from the side, cuff at top, toe to the right; ox = panel left edge
    return (f'<path d="M{ox + 40} 80 V170 Q{ox + 40} 214 {ox + 84} 214 H{ox + 150} Q{ox + 172} 214 {ox + 172} 194 '
            f'Q{ox + 172} 176 {ox + 150} 172 H{ox + 92} V80 Z" fill="#eaf4f3" stroke="{_T6}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<path d="M{ox + 40} 80 H{ox + 92}" stroke="{_T6}" stroke-width="2.5"/>'
            + "".join(f'<path d="M{ox + 44 + i * 6} 84 v16" stroke="{_T6}" stroke-width="2" opacity=".6"/>' for i in range(8)))


def _heels60_svg():
    s = '<rect width="600" height="260" fill="#fff"/>'
    s += _t6(300, 22, "Three common sock heels", 13, w="700")
    for k, (name, sub) in enumerate([("Heel flap and gusset", "flap, turn, pick up, decrease"),
                                      ("Short-row heel", "short rows down, then back up"),
                                      ("Afterthought heel", "knit the tube, add the heel last")]):
        ox = 8 + k * 196
        s += f'<rect x="{ox}" y="34" width="188" height="218" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t6(ox + 94, 54, name, 12, w="700") + _t6(ox + 94, 69, sub, 10, f=_M6)
        s += _sock6(ox)
        if k == 0:
            s += f'<path d="M{ox + 40} 140 V176 Q{ox + 40} 198 {ox + 60} 202 L{ox + 66} 140 Z" fill="{_G6}" opacity=".85"/>'
            s += f'<path d="M{ox + 66} 140 L{ox + 60} 202 L{ox + 98} 172 Z" fill="{_B6}" opacity=".55"/>'
            s += _t6(ox + 106, 132, "flap", 10, a="start", f=_N6)
            s += f'<path d="M{ox + 104} 129 L{ox + 58} 150" stroke="{_N6}" stroke-width="1" />'
            s += _t6(ox + 120, 160, "gusset", 10, a="start", f=_N6)
            s += f'<path d="M{ox + 118} 157 L{ox + 84} 176" stroke="{_N6}" stroke-width="1"/>'
            s += _t6(ox + 94, 236, "roomy over the instep", 10, f=_M6)
        elif k == 1:
            s += f'<path d="M{ox + 40} 160 L{ox + 64} 186 L{ox + 40} 204 Z" fill="{_G6}" opacity=".85"/>'
            s += f'<path d="M{ox + 40} 160 L{ox + 64} 186 L{ox + 88} 214 H{ox + 70} Q{ox + 44} 212 {ox + 40} 196 Z" fill="{_G6}" opacity=".5"/>'
            s += f'<path d="M{ox + 40} 160 L{ox + 64} 186 L{ox + 92} 214" fill="none" stroke="{_B6}" stroke-width="2" stroke-dasharray="4 3"/>'
            s += _t6(ox + 120, 150, "diagonal", 10, a="start", f=_N6) + _t6(ox + 120, 162, "line", 10, a="start", f=_N6)
            s += f'<path d="M{ox + 118} 156 L{ox + 72} 192" stroke="{_N6}" stroke-width="1"/>'
            s += _t6(ox + 94, 236, "like a shop-bought sock", 10, f=_M6)
        else:
            s += f'<path d="M{ox + 40} 172 Q{ox + 40} 214 {ox + 84} 214 H{ox + 92} V172 Z" fill="{_G6}" opacity=".7"/>'
            s += f'<path d="M{ox + 34} 172 H{ox + 100}" stroke="{_B6}" stroke-width="2.4" stroke-dasharray="5 3"/>'
            s += _t6(ox + 120, 150, "waste yarn", 10, a="start", f=_N6) + _t6(ox + 120, 162, "row", 10, a="start", f=_N6)
            s += f'<path d="M{ox + 118} 156 L{ox + 98} 170" stroke="{_N6}" stroke-width="1"/>'
            s += _t6(ox + 94, 236, "easy to reknit when worn", 10, f=_M6)
    return ('<figure class="co-fig"><svg viewBox="0 0 600 260" role="img" aria-label="Three socks seen from the side. Left: a heel flap down the back of the heel '
            'with a triangular gusset in front of it. Middle: a short-row heel shown as a diagonal line across the heel. Right: an afterthought heel added below a '
            'waste yarn row after the tube is knitted.">' + s + '</svg><figcaption class="note">Our own drawing.</figcaption></figure>')


SKN60_HEELS = [
    ("Heel flap and gusset (round heel)", "Flap on half the stitches, short-row turn, pick up along the flap, decrease the gusset", "Roomy over the instep; deep heel that doesn't slip; suits longer feet", "Usually cuff-down", "Our pick for a first sock: every step is visible"),
    ("Square (Dutch) heel", "Same flap, but the turn is worked over the centre stitches for a square base", "Boxier heel cup", "Cuff-down", "Old patterns; solid yarn shows the shape best"),
    ("Short-row heel", "Short rows on half the stitches until about a quarter of the cast-on is unworked, then back out", "Shallower and rounder; suits short, round feet; can gap if loose", "Either way, worked the same", "Variegated and striped yarn; no picking up"),
    ("Afterthought heel", "Knit a straight tube with a waste yarn row; later open that row, pick up and knit it like a toe, then graft", "Shallow, like a short-row heel", "Either way", "Stripes that run unbroken; easy to unpick and reknit when worn"),
    ("Gusset-increase heel (fleegle, simulated flap)", "Increase each side of the sole every other round, then turn the heel over half the stitches", "Adjust the increases for a high instep", "Mostly toe-up", "Toe-up knitters who want flap-style fit with no picking up"),
]
_skn60_hr = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e_}</td></tr>" for a, b, c, d, e_ in SKN60_HEELS)

_skn60_heels = f'''<h2 id="heels">Which sock heel should I knit?</h2>
<p><strong>Short answer:</strong> for a first pair, knit a <strong>heel flap and gusset</strong>. It fits most feet, gives room over the instep and every step can be seen and counted. Try a short-row heel next if you knit toe-up or use striped yarn.</p>
{_heels60_svg()}
<div class="tbl-wrap"><table><thead><tr><th scope="col">Heel</th><th scope="col">How it's made</th><th scope="col">Fit</th><th scope="col">Direction</th><th scope="col">Good for</th></tr></thead><tbody>{_skn60_hr}</tbody></table></div>
<p>A high instep (the top of the foot rises steeply) needs extra room in front of the heel: on a flap heel, pick up a few more gusset stitches or knit the flap a little longer. Short-row heels have no gusset, so they can feel tight there.</p>
'''

_skn60_dir = '''<h2 id="toe-up">Cuff-down or toe-up socks?</h2>
<p><strong>Short answer:</strong> start <strong>cuff-down</strong> (the way this page and the writer work): the cast on is familiar and there are more beginner patterns. Toe-up is worth learning once you want to try socks on as you go or use up every bit of a skein.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col"></th><th scope="col">Cuff-down</th><th scope="col">Toe-up</th></tr></thead><tbody>
<tr><td><strong>Start</strong></td><td>Ordinary cast on at the cuff (cast on loosely)</td><td>A special toe cast on, such as Judy's Magic Cast On</td></tr>
<tr><td><strong>Heel</strong></td><td>Heel flap and gusset is usual</td><td>Short-row or gusset-increase heel is usual</td></tr>
<tr><td><strong>Finish</strong></td><td>Graft the toe with Kitchener stitch</td><td>Bind off the cuff: it must be stretchy</td></tr>
<tr><td><strong>Trying on</strong></td><td>From the heel onwards</td><td>All the way, from the toe</td></tr>
<tr><td><strong>Using all the yarn</strong></td><td>Harder: the foot must fit in what's left</td><td>Easy: weigh the yarn into two halves and knit the leg until it runs out</td></tr>
<tr><td><strong>Picking up stitches</strong></td><td>Yes, along the heel flap</td><td>Usually none</td></tr>
</tbody></table></div>
'''

_skn60_yarn = f'''<h2 id="sock-yarn">What yarn is best for knitting socks?</h2>
<p><strong>Short answer:</strong> a <strong>fingering-weight wool and nylon blend</strong>, often sold as "sock yarn" (many are about 75% wool and 25% nylon), and <strong>superwash</strong> if the socks will go in the washing machine. For a first pair, the same kind of blend in DK is quicker.</p>
<ul><li><strong>Why nylon?</strong> Wool is warm and springy but wears through at the heel and ball of the foot. A share of nylon makes the yarn tougher; shop-bought wool socks add it for the same reason.</li>
<li><strong>Superwash</strong> wool is treated so it doesn't felt in a gentle machine wash. Plain (non-superwash) wool socks need hand washing in cool water.</li>
<li><strong>Cotton, bamboo and acrylic</strong> are less springy than wool, so socks in them sag and slide down. If you need to avoid wool, look for a sock yarn blend with some stretch in it.</li>
<li><strong>Self-striping yarn</strong> makes stripes on its own. A short-row or afterthought heel keeps them neat; a heel flap breaks the pattern.</li>
<li><strong>How much?</strong> One 100 g skein of fingering sock yarn (about 400 to 460 yards) usually knits an adult pair of crew socks; see the <a href="{href("sock-size-chart.html")}">sock size chart</a> for amounts by size.</li></ul>
'''

_skn60_problems = '''<h2 id="problems">Sock knitting problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td><strong>Cuff won't go over the heel</strong></td><td>Tight cast on</td><td>Cast on again over two needles held together or a needle 2 sizes bigger, or use a stretchy cast on</td></tr>
<tr><td><strong>Ladders down the leg</strong></td><td>Loose stitches where two needles meet</td><td>Pull the first two stitches on each needle snug; move the gap a couple of stitches every few rounds</td></tr>
<tr><td><strong>Holes at the gusset corners</strong></td><td>A gap between the flap and the instep stitches</td><td>Pick up 1 or 2 extra stitches in the corner and knit them through the back loop; decrease them on the next round</td></tr>
<tr><td><strong>Tight over the top of the foot</strong></td><td>High instep</td><td>Longer heel flap or a few more gusset stitches, decreased more slowly</td></tr>
<tr><td><strong>Sock slides down or wrinkles</strong></td><td>Too many stitches or loose gauge</td><td>Socks need about 10% negative ease: fewer stitches or a smaller needle</td></tr>
<tr><td><strong>Foot too long or short</strong></td><td>Toe started at the wrong point</td><td>Unpick the toe; start it when the foot reaches the base of the little toe</td></tr>
<tr><td><strong>Little points at the toe corners</strong></td><td>The ends of the Kitchener graft</td><td>Take the tail through the corner stitch on the inside and pull gently before weaving in</td></tr>
<tr><td><strong>Second sock a different size</strong></td><td>Different needles, or tension changed</td><td>Use the same needles, write down every round count, or knit both socks at once</td></tr>
<tr><td><strong>Holes wearing at the heel</strong></td><td>Friction in plain stockinette</td><td>Use a slip-stitch heel flap and a nylon blend yarn; darn thin spots early</td></tr>
</tbody></table></div>
'''

_h_tips = '<h2>First-sock tips</h2>'
_i = skn.index(_h_tips)
skn = skn[:_i] + _skn60_heels + _skn60_dir + _skn60_yarn + '<h2 id="tips">First-sock tips</h2>' + skn[_i + len(_h_tips):]
_h_gifts = '<h2>Gifts and sets</h2>'
_i = skn.index(_h_gifts)
skn = skn[:_i] + _skn60_problems + _h_gifts + skn[_i + len(_h_gifts):]
_n0 = skn.index('<p class="note">Pattern, writer and drawings are our own. The method (cuff-down sock')
_n1 = skn.index('</p>', _n0) + 4
skn = skn[:_n0] + ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> the cuff-down method (heel flap, round heel, picked-up gusset, wedge toe, Kitchener graft) '
                   'checked against LoveCrafts, Nimble Needles, B.Hooked, HGTV and Knitty sock tutorials; foot sizes from the Craft Yarn Council; heel types from LoveCrafts "3 ways to knit a sock heel", '
                   'the Knit Picks heels and toes glossary and addi "Which heel is best for my foot?"; cuff-down vs toe-up from Quince &amp; Co and SweetGeorgia Yarns; why sock yarn has nylon from Darn Tough. '
                   'Needle sizes are a little under the CYC ranges for a firm sock fabric. Stitch counts, yarn and time are our estimates, so try the sock on as you go. Drawings, tables and wording are our own. Last checked 28 December 2026.</div>') + skn[_n1:]
_q1 = skn.index('</div>', skn.index('<div class="quick">')) + 6
skn = skn[:_q1] + ('\n<p class="sub" style="margin-top:10px">Updated 28 December 2026. Also on this page: <a href="#heels">which sock heel to knit</a>, '
                   '<a href="#toe-up">cuff-down vs toe-up</a>, <a href="#sock-yarn">the best yarn for socks</a> and <a href="#problems">sock problems and fixes</a>.</p>') + skn[_q1:]
assert all(x in skn for x in ('id="heels"', 'id="toe-up"', 'id="sock-yarn"', 'id="problems"', "Updated 28 December 2026", "Last checked 28 December 2026"))
skn_faq += [
    ("What is the easiest sock heel for beginners?", "A heel flap and gusset. You knit a flap on half the stitches, turn it with a few short rows, then pick up stitches along its sides. Each step can be counted, and it fits most feet without gaps."),
    ("Should I knit socks toe-up or cuff-down?", "Cuff-down for a first pair: the cast on is familiar and most beginner patterns work that way. Toe-up lets you try the sock on from the start and use up all the yarn, but needs a special toe cast on and a stretchy bind off."),
    ("What yarn is best for socks?", "A fingering-weight wool and nylon blend sold as sock yarn, often about 75% wool and 25% nylon. The nylon helps the heels and toes last; choose superwash if the socks will be machine washed."),
    ("How do I stop holes at the gusset of my socks?", "Pick up one or two extra stitches in the corner between the heel flap and the instep, knit them through the back loop to twist them closed, and decrease them away on the next round."),
]
