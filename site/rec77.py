# 30 Dec 2026 RECOVERY run 77: improve /how-to-block-knitting-crochet (exec'd from plan11.py just before its page() call).
# Patches bkp (page body) and bk_faq in place. Drawing, tables, the block-to-size checker and wording are ours.
# Sources (read 30 Dec 2026): A Yarn Story "How to block knitting: a fibre-by-fibre guide" (21 May 2025: lukewarm soak 15-20 min,
# wool has memory, alpaca grows unsupported, silk wet or spritz and distilled water for spots, cotton/linen little memory and can
# shrink, acrylic block won't hold and heavy steam kills it, wires mean fewer pins and go in dry); Southern Skeins "Wash, block,
# repeat" (8 Apr 2025: superwash grows when wet, alpaca don't over-soak, silk avoid aggressive pinning, blends follow the main fibre,
# light felting: conditioner soak and gentle stretch, results vary); Wool Warehouse "How to guide: blocking" (mod. 16 Jun 2025: wool
# weaker wet, superwash stretchier, alpaca won't revert once stretched, cotton can shrink up to 20% when dry, mohair fragile wet,
# cashmere spray block, too-hot steam can melt nylon/acrylic, dry fully or it springs back, avoid spiky pinned points);
# Knitty "Wiseknit" (Spring+Summer 2026: cotton, linen, hemp and synthetics have no memory and shrink back when dry; wool forgets the
# stretch at the next wash; don't stretch negative-ease hats and socks; steaming cotton does little); Tin Can Knits "Blocking basics"
# (mod. 23 Jun 2023: soak ~15 min, roll and stomp, a day or two to dry, over three days start again; stainless T-pins);
# Pacific Knit Co "Blocking 101" (19 May 2025: more pins = straighter edges, far-apart pins pull points; blocking won't fix float
# tension or large gaps; dye transfer uncommon, test a swatch). Stretch limits in the checker are our own guidance, labelled.
_N77, _B77, _T77, _G77, _P77 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#f4c6d4"


def _t77(x, y, t, s=24, a="middle", f=_N77, w="600"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _pin77(x, y):
    return (f'<line x1="{x}" y1="{y}" x2="{x + 9}" y2="{y - 14}" stroke="{_N77}" stroke-width="3"/>'
            f'<circle cx="{x + 10}" cy="{y - 16}" r="6" fill="{_B77}"/>')


def _pins77_svg():
    s = '<rect width="880" height="420" fill="#fff"/>'
    # mats
    for x0 in (30, 470):
        s += f'<rect x="{x0}" y="40" width="380" height="270" rx="8" fill="#e7ebf5" stroke="#9aa6c4" stroke-width="3"/>'
        s += "".join(f'<line x1="{x0 + i}" y1="40" x2="{x0 + i}" y2="310" stroke="#c4cbe0" stroke-width="1.5"/>' for i in range(40, 380, 40))
    # left: pins far apart, top edge pulled into points (scallops)
    top = "M80 90 " + " ".join(f"Q{100 + i * 80} 120 {140 + i * 80} 90" for i in range(4))
    s += (f'<path d="{top} L380 90 L380 260 L80 260 Z" fill="{_P77}" stroke="{_B77}" stroke-width="3"/>')
    for i in range(5):
        s += _pin77(80 + i * 75 if i < 4 else 380, 92)
    s += _t77(220, 360, "Pins far apart", 28) + _t77(220, 398, "edge pulls into points", 24, f=_B77, w="400")
    # right: wire through the edge, straight
    s += f'<rect x="520" y="90" width="300" height="170" fill="{_P77}" stroke="{_B77}" stroke-width="3"/>'
    s += f'<line x1="505" y1="92" x2="835" y2="92" stroke="{_N77}" stroke-width="4"/>'
    for x in (515, 670, 825):
        s += _pin77(x, 100)
    s += _t77(670, 76, "blocking wire", 22, f=_T77, w="500")
    s += _t77(670, 360, "Wire or close pins", 28) + _t77(670, 398, "straight edge, 3 pins", 24, f=_T77, w="400")
    return ('<figure class="co-fig"><svg viewBox="0 0 880 420" role="img" aria-label="Two pieces pinned out on blocking mats. Left: pins spaced far apart, so the top edge '
            'dries into a row of points between the pins. Right: a blocking wire threaded along the top edge and held with three pins, so the edge dries straight." '
            'style="width:100%;height:auto">' + s + '</svg><figcaption><strong>Why edges go wavy.</strong> Each pin pulls a point; the yarn between them sags. '
            'Pin closer, or thread a wire along the edge and pin the wire. Our own drawing.</figcaption></figure>')


_bk77_fibre = '''<h2 id="by-fibre">How to block each yarn fibre</h2>
<p><strong>Short answer:</strong> wool and other animal fibres remember the shape you pin them to, so wet block them. Superwash wool and alpaca stretch when wet, so support them and don't pull. Cotton, linen and acrylic have little memory: blocking evens the stitches but won't change the size for long. Check the label of a blend and block it like its main fibre.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Fibre</th><th scope="col">Best method</th><th scope="col">Holds the new size?</th><th scope="col">Watch out for</th></tr></thead><tbody>
<tr><td>Wool, merino (not superwash)</td><td>Wet block, lukewarm water, 15 to 30 min</td><td>Yes, until it gets wet again</td><td>Felting from hot water or rubbing; weaker when wet, so don't overstretch</td></tr>
<tr><td>Superwash wool</td><td>Wet or spray block; squeeze out well</td><td>Partly: it grows when wet</td><td>Lay flat and push it back to size; never hang it</td></tr>
<tr><td>Alpaca</td><td>Short soak or spray; steam suits wool blends</td><td>Partly</td><td>Stretches when wet and doesn't spring back; lift it supported</td></tr>
<tr><td>Mohair</td><td>Spray, or steam held high</td><td>Yes, with wool</td><td>Fragile wet; steam flattens the halo if held too close</td></tr>
<tr><td>Silk, cashmere</td><td>Spray, or a gentle wet block</td><td>Yes</td><td>Pin gently; distilled water if your tap water leaves spots</td></tr>
<tr><td>Cotton, linen, hemp</td><td>Wet block or a light steam</td><td>No: shrinks back as it dries</td><td>Can shrink, up to about 20% for cotton; block to even the stitches, not to resize</td></tr>
<tr><td>Acrylic, nylon</td><td>Steam held above, or wash and lay flat</td><td>Only with heat, and permanently</td><td>Too much heat makes it limp and shiny, and an iron on it melts it</td></tr>
<tr><td>Metallic and novelty yarns</td><td>Spray or skip</td><td>No</td><td>No stretch; tidy with your fingers</td></tr>
</tbody></table></div>
<p>Wool Warehouse, A Yarn Story, Southern Skeins and Knitty's Wiseknit column agree on these behaviours; the method column is our summary. Kate Atherley's point in Knitty is worth remembering: wool forgets a stretch at its next wash, so a shawl that was pinned wide has to be pinned again after washing.</p>
'''

_bk77_tool = '''<h2 id="block-to-size">Will it block to size?</h2>
<p><strong>Short answer:</strong> blocking opens lace a lot and can stretch wool a few percent, but it can't make a piece noticeably smaller, and cotton, linen and acrylic drift back to their knitted size. Measure the piece now, enter the size the pattern wants, and the checker says whether blocking will get you there.</p>
<div class="tool"><div class="sheet">
<h3 style="margin-top:0">Block-to-size checker</h3>
<div class="row2"><div class="field"><label for="bts-now">Measures now (unblocked)</label><input type="number" id="bts-now" value="36" min="0.5" max="1000" step="0.25" inputmode="decimal"></div>
<div class="field"><label for="bts-want">Size you want</label><input type="number" id="bts-want" value="38" min="0.5" max="1000" step="0.25" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="bts-f">Yarn</label><select id="bts-f"><option value="wool">Wool, alpaca, mohair, silk</option><option value="sw">Superwash wool</option><option value="plant">Cotton, linen, hemp, bamboo</option><option value="acr">Acrylic or nylon</option></select></div>
<div class="field"><label for="bts-k">Fabric</label><select id="bts-k"><option value="plain">Plain: stockinette, garter, sc, dc</option><option value="lace">Lace or open mesh</option><option value="tex">Ribbing or cables</option><option value="fit">Hat, socks or mittens (meant to stretch)</option></select></div></div>
<p class="sub">Use the same unit for both, inches or cm, and measure flat without stretching.</p>
</div><div class="result" aria-live="polite" id="bts-out"></div></div>
<p class="note" style="margin-top:12px">The stretch limits are our own guidance from the fibre behaviour above, not a rule from one source: try it on your blocked swatch first.</p>
'''

_bk77_pins = f'''<h2 id="pinning">How to pin so the edges dry straight</h2>
<p><strong>Short answer:</strong> pin the corners and the middle of each side first, then fill in every 1 to 2 in, closer on lace points. Wavy, pointed edges mean the pins are too far apart; a blocking wire through the edge fixes that with far fewer pins.</p>
{_pins77_svg()}
<ul><li><strong>Squeeze it first.</strong> Pinning a dripping piece stretches it and slows drying.</li>
<li><strong>Pin into the edge stitches, not between them,</strong> and don't split the yarn.</li>
<li><strong>Thread wires while the piece is dry,</strong> then soak it with the wires in, or weave them in after the squeeze.</li>
<li><strong>Leave ribbing alone.</strong> Pinning rib open on a hat or cuff kills its stretch.</li></ul>
'''

_bk77_fix = '''<h2 id="problems">Blocking problems and fixes</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
<tr><td>Sprang back after unpinning</td><td>Unpinned while still damp, or a fibre with no memory</td><td>Leave it until bone dry; for cotton, linen and acrylic, accept the size or use steam on acrylic</td></tr>
<tr><td>Superwash piece grew far too big</td><td>Superwash stretches under the weight of water</td><td>Re-wet, squeeze hard in a towel, lay flat and push it in; never hang it</td></tr>
<tr><td>Wavy or pointed edges</td><td>Pins too far apart</td><td>Re-wet the edge, pin every 1 in or use a blocking wire</td></tr>
<tr><td>Acrylic went limp and shiny</td><td>Too much steam, or the iron touched it</td><td>Can't be undone; next time hold the iron higher and test on the swatch</td></tr>
<tr><td>Fuzzy, matted or smaller</td><td>Hot water, rubbing or a sudden temperature change felted the wool</td><td>Lukewarm water, no rubbing; a light felt sometimes eases with a conditioner soak and a gentle stretch</td></tr>
<tr><td>Brown marks by the pins</td><td>Pins that rust</td><td>Use stainless T-pins or blocking pins only</td></tr>
<tr><td>Still damp after 3 days, or smells</td><td>Too much water left in</td><td>Start again: rinse, roll in a towel and stand on it, dry with a fan</td></tr>
<tr><td>Colour ran into a lighter yarn</td><td>Loose dye in a saturated colour</td><td>Rare, but soak a swatch first; use cool water and lift it out as soon as the water colours</td></tr>
<tr><td>Stockinette edges still curl</td><td>Stockinette always curls; blocking only calms it</td><td>Add a garter, seed or rib border, or seam the edge</td></tr>
<tr><td>Ribbing lost its stretch</td><td>The rib was pinned open</td><td>Wet it again and let it dry unpinned so it pulls back in</td></tr>
</tbody></table></div>
<p>Blocking can't fix everything: Pacific Knit Co notes it won't cure tight floats or large gaps in colourwork, and Tin Can Knits says to start the soak again if a piece takes more than three days to dry.</p>
'''

_bk77_box = ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> methods were checked against LoveCrafts, Gathered, DMC, Purl Soho, '
             'Annie\'s, Wool Warehouse, Tin Can Knits, Pacific Knit Co and Crocheting For Dummies; fibre behaviour against Wool Warehouse, A Yarn Story, Southern Skeins '
             'and Knitty\'s Wiseknit column; acrylic steam blocking against Mary Maxim, Herrschners and Yarnspirations. The stretch limits in the checker, the method '
             'summary, and pin and mat counts are our estimates. Drawings, tables and both helpers are our own. Last checked 30 December 2026.</div>')

_old_note = bkp[bkp.index('<p class="note">Blocking methods as taught'):]
_old_note = _old_note[:_old_note.index('</p>') + 4]
bkp = bkp.replace(_old_note, _bk77_box)
_i = bkp.index('<h2>What you need</h2>')
bkp = bkp[:_i] + _bk77_fibre + bkp[_i:]
_i = bkp.index('<h2>How to steam block</h2>')
bkp = bkp[:_i] + _bk77_pins + bkp[_i:]
_i = bkp.index('<h2>How to block granny squares</h2>')
bkp = bkp[:_i] + _bk77_tool + bkp[_i:]
_i = bkp.index('<h2>Blocking a gauge swatch</h2>')
_j = bkp.index('<p>Before you block, finish the ends')
bkp = bkp[:_j] + _bk77_fix + bkp[_j:]
_q = bkp.index('</div>', bkp.index('<div class="quick">')) + 6
bkp = bkp[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 30 December 2026. Also on this page: '
                  '<a href="#by-fibre">how to block each fibre</a>, <a href="#pinning">pinning straight edges</a>, '
                  '<a href="#block-to-size">will it block to size?</a> and <a href="#problems">blocking problems and fixes</a>.</p>') + bkp[_q:]
assert all(x in bkp for x in ('id="by-fibre"', 'id="pinning"', 'id="block-to-size"', 'id="bts-out"', 'id="problems"', "Updated 30 December 2026", "Last checked 30 December 2026"))
assert bkp.count('id="problems"') == 1 and "Blocking methods as taught" not in bkp
bk_faq += [
    ("Can blocking make knitting bigger?", "A little. Wool and other animal fibres can be pinned a few percent larger and hold it until the next wash, and lace opens up a lot. Cotton, linen and acrylic shrink back as they dry, so they can't be blocked bigger for long."),
    ("Can you block knitting smaller?", "Not really. Blocking stretches more easily than it shrinks. You can push a grown superwash piece back while it's wet, and cotton often tightens as it dries, but for a real size change reknit with fewer stitches or a smaller needle or hook."),
    ("Why didn't my blocking hold?", "Usually because it was unpinned before it was completely dry, or the yarn has no memory: cotton, linen and acrylic drift back to their knitted size. Wool also forgets the stretch when it's washed again, so pin it out after each wash."),
    ("How far apart should blocking pins be?", "Every 1 to 2 in along the edges, closer on lace points. If the edge dries in waves or points the pins were too far apart; a blocking wire through the edge keeps it straight with only a few pins."),
]
