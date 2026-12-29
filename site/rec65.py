# 29 Dec 2026 RECOVERY run 65: improve /how-to-knit-in-the-round (exec'd from build.py just before its page() call).
# Patches krp (page body) and kr_faq in place. Drawings, tables, splitter tool and wording are ours.
# Sources (read 29 Dec 2026): Knit Picks tutorial "Magic Loop" (2009: 32 in or longer, 40/47/60 also work; halve the stitches,
# pull cable out between the halves, pull out the back tip, knit the front half, turn); Sheep and Stitch "How to knit magic loop
# for beginners" (Aug 2025: at least 32 in, 40 in preferred; tug the first stitch on each needle; flexible cable);
# LoveCrafts "Magic loop knitting method" (Sep 2026) and "How to use double pointed needles" (Sep 2026: 6 in / 15 cm DPNs for
# socks; tug on the second stitch; slide stitches to the middle); Yarnspirations "How to knit with 4 needles" (2011: sets of 4 or 5,
# divide over 3, triangle, cast-on edge inside, firm tug on the 2nd stitch of each needle); Dummies "Laddering: a potential problem
# in circular knitting" (upd. 2016: ladders form at needle changes, also on magic loop and two circulars; 5 DPNs ease the angle;
# tighten first two stitches; shift a few stitches to the next needle every few rounds); KnitPro "How to prevent ladders when
# knitting in the round" (Jan 2024: slippery yarns ladder more; move the last stitch onto the next needle to stagger; tug
# neighbouring stitches with a needle to even out a small ladder after the fact).
_N5, _B5, _T5, _G5, _M5 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"


def _t5(x, y, t, s=13, a="middle", f=_N5, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s * 1.45:.0f}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _sts5(x0, x1, y, col):
    # a row of stitches drawn as little loops sitting on a needle or cable
    out, x = "", x0
    while x <= x1:
        out += f'<ellipse cx="{x}" cy="{y}" rx="7" ry="11" fill="none" stroke="{col}" stroke-width="2.4"/>'
        x += 17
    return out


def _ml65_svg():
    s = '<rect width="600" height="300" fill="#fff"/>'
    s += _t5(300, 26, "Magic loop: ready to knit the front half", 14, w="700")
    # back half resting on the cable
    s += f'<path d="M190 110 H400" stroke="{_B5}" stroke-width="3" fill="none"/>'
    s += _sts5(205, 390, 110, _T5)
    # the loop between halves on the left
    s += f'<path d="M190 110 C110 108 70 130 70 145 C70 160 110 182 190 180" stroke="{_B5}" stroke-width="3" fill="none"/>'
    # front needle with stitches, tip pointing right
    s += f'<path d="M190 180 H200" stroke="{_B5}" stroke-width="3"/><path d="M200 180 H455 L478 180" stroke="{_G5}" stroke-width="6" stroke-linecap="round"/>'
    s += _sts5(215, 440, 180, _N5)
    # cable from back half to the free (working) tip
    s += f'<path d="M400 110 C470 108 540 120 545 160 C548 196 520 222 500 212" stroke="{_B5}" stroke-width="3" fill="none"/>'
    s += f'<path d="M500 212 L478 192" stroke="{_G5}" stroke-width="6" stroke-linecap="round"/>'
    # working yarn from the last back stitch
    s += f'<path d="M392 120 C420 150 470 150 482 186" stroke="{_M5}" stroke-width="2" stroke-dasharray="5 4" fill="none"/>'
    s += _t5(300, 74, "back half rests on the cable", 13, f=_T5, w="700")
    s += _t5(70, 212, "the loop", 13, f=_B5, w="700")
    s += _t5(320, 236, "front half: knit these", 13, w="700")
    s += _t5(520, 262, "free tip", 13, f=_G5, w="700")
    s += _t5(520, 284, "(working needle)", 12, f=_M5)
    s += _t5(415, 160, "yarn", 12, f=_M5, a="end")
    return f'<figure class="co-fig"><svg viewBox="0 0 600 300" role="img" aria-label="Magic loop drawing: half the stitches on the front needle, half resting on the cable, a loop of cable out to the left and the free needle tip ready to knit">{s}</svg><figcaption class="note">Our own drawing of magic loop on one long circular needle. Knit across, turn, slide the other half onto the tip and repeat.</figcaption></figure>'


def _dpn65_svg():
    s = '<rect width="600" height="270" fill="#fff"/>'
    s += _t5(300, 26, "Stitches on 3 needles, knit with the 4th", 14, w="700")
    A, B, C = (300, 55), (140, 225), (460, 225)
    def needle(p, q):
        (x1, y1), (x2, y2) = p, q
        dx, dy = x2 - x1, y2 - y1
        return f'<path d="M{x1 - dx * .12:.0f} {y1 - dy * .12:.0f} L{x2 + dx * .12:.0f} {y2 + dy * .12:.0f}" stroke="{_G5}" stroke-width="6" stroke-linecap="round"/>'
    s += needle(A, B) + needle(B, C) + needle(C, A)
    # stitches as dots along each side, cast-on edge inside the triangle
    for (x1, y1), (x2, y2) in ((A, B), (B, C), (C, A)):
        for k in range(1, 8):
            t = k / 8
            s += f'<circle cx="{x1 + (x2 - x1) * t:.0f}" cy="{y1 + (y2 - y1) * t:.0f}" r="6" fill="#fff" stroke="{_N5}" stroke-width="2.2"/>'
    s += f'<path d="M300 92 L180 212 L420 212 Z" fill="none" stroke="{_B5}" stroke-width="2" stroke-dasharray="6 4"/>'
    s += _t5(300, 182, "cast-on edge", 12, f=_B5, w="700")
    s += _t5(300, 198, "inside, no twist", 12, f=_B5)
    # the 4th (working) needle near corner C
    s += f'<path d="M505 150 L452 205" stroke="{_T5}" stroke-width="6" stroke-linecap="round"/>'
    s += _t5(490, 128, "4th needle", 13, f=_T5, w="700", a="start")
    s += _t5(455, 260, "tug 2nd stitch", 12, f=_M5)
    s += _t5(140, 260, "ladders start here", 12, f=_M5)
    return f'<figure class="co-fig"><svg viewBox="0 0 600 275" role="img" aria-label="Three double-pointed needles in a triangle with stitches and the cast-on edge inside, and a fourth needle ready to knit">{s}</svg><figcaption class="note">Our own drawing of a set of double-pointed needles.</figcaption></figure>'


_KR65_TOOL = '''<div class="tool"><div class="sheet">
<div class="row2"><div class="field"><label for="krs-n">Stitches in the round</label><input type="number" id="krs-n" value="64" min="6" max="1000" step="1" inputmode="numeric"></div>
<div class="field"><label for="krs-r">Stitch pattern repeat</label><select id="krs-r"><option value="1">None (stockinette)</option><option value="2">2 (k1, p1 rib)</option><option value="4" selected>4 (k2, p2 rib)</option><option value="6">6</option><option value="8">8</option><option value="12">12</option></select><span class="note">Keeps whole repeats on each needle so the rib never splits.</span></div></div>
</div><div class="result" aria-live="polite" id="krs-out"></div></div>'''

_kr65_ml = f'''<h2 id="magic-loop">How to knit magic loop, step by step</h2>
<p><strong>Short answer:</strong> cast on to a circular needle at least <strong>32 in (80 cm)</strong> long, 40 in (100 cm) is easier. Split the stitches in half, pull a loop of cable out between the halves, and slide both halves to the tips with the working yarn on the back half. Pull out the back tip, knit across the front half, turn and repeat (Knit Picks, Sheep and Stitch).</p>
{_ml65_svg()}
<ol><li><strong>Cast on and halve.</strong> Cast on all the stitches and push them onto the cable. Find the middle stitch, fold the cable there and pull a loop of cable out between the two halves.</li>
<li><strong>Line up the tips.</strong> Slide each half onto a needle tip, both tips pointing right. The working yarn should hang from the back half. Check the cast-on edge runs along the bottom with no twist.</li>
<li><strong>Pull out the back tip.</strong> Pull the back needle out so its stitches rest on the cable. This free tip is your working needle.</li>
<li><strong>Knit the front half.</strong> Knit the first stitch with the working yarn and tug it snug, then knit across to the end of the front needle.</li>
<li><strong>Turn and repeat.</strong> Turn the work round, slide the resting stitches back onto their tip, pull out the other tip and knit that half. Two halves = one round. A marker after the first stitch shows where rounds start.</li></ol>
<p>Our tip: the cable should cross over itself where it comes out at each loop (Dummies), and a soft, flexible cable makes the turn much easier. A stiff cable that kinks is the most common reason magic loop feels awkward.</p>
<h2 id="dpns">How to knit on double-pointed needles</h2>
<p><strong>Short answer:</strong> cast on to one needle, then share the stitches over <strong>3 needles</strong> (or 4 in a set of 5) and lay them in a triangle with the cast-on edge inside and no twist. Knit the first stitch with the spare needle, pull it snug, and knit each needle's stitches in turn (Yarnspirations).</p>
{_dpn65_svg()}
<ul><li><strong>Length:</strong> 6 in (15 cm) DPNs are handy for socks and mittens (LoveCrafts); 8 in (20 cm) suits hat crowns and sleeves with more stitches.</li>
<li><strong>4 or 5 needles:</strong> both work the same way. With 5 the corners are wider, which eases the strain at each change (Dummies).</li>
<li><strong>Taking a break:</strong> slide the stitches to the middle of each needle so they can't fall off the ends.</li></ul>
<h3 id="split">How to split your stitches</h3>
<p>Type your stitch count to see how many go on each needle for every method. Choose your rib or pattern repeat and the tool keeps whole repeats on each needle, so you never start a needle in the middle of a k2, p2.</p>
{_KR65_TOOL}
<h2 id="ladders">Ladders at the needle changes: why and how to stop them</h2>
<p><strong>Short answer:</strong> the loose column of stitches comes from slack where one needle meets the next. Pull the <strong>second</strong> stitch on each new needle firmly, and if a ladder still shows, move a stitch or two along to the next needle every few rounds so the change point never sits in the same place (Yarnspirations, Dummies, KnitPro).</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Fix</th><th scope="col">How</th><th scope="col">Works for</th></tr></thead><tbody>
<tr><td><strong>Tug the 2nd stitch</strong></td><td>Knit the first stitch on the new needle normally, then pull the yarn firm as you knit the second.</td><td>DPNs, magic loop, two circulars</td></tr>
<tr><td><strong>Knit close to the corner</strong></td><td>Bring the new needle in close, under the old one, so there is no long strand between them.</td><td>DPNs</td></tr>
<tr><td><strong>Shift the change point</strong></td><td>Every few rounds, knit 2 or 3 stitches from the next needle onto the one you're using. The ladder is spread out instead of stacked.</td><td>DPNs, two circulars</td></tr>
<tr><td><strong>Use 5 needles</strong></td><td>Spread the stitches over 4 needles and knit with the 5th: wider corners, less pull.</td><td>DPNs</td></tr>
<tr><td><strong>Cable crossing</strong></td><td>Let the cable cross over itself at the loop and keep the resting half on the cable, not the tip.</td><td>Magic loop, two circulars</td></tr>
<tr><td><strong>After it's knitted</strong></td><td>Ease the slack into the stitches either side with a blunt needle, a little at a time; blocking evens out the rest.</td><td>Small ladders only</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Slippery yarns such as cotton, silk and linen ladder more than wool (KnitPro), so give these a swatch in the round first. Easing slack after knitting is our tip for small ladders; a big one is quicker to fix by ripping back a few rounds.</p></div>
<div class="narrow prose">
<h2 id="which-method">Magic loop, DPNs or two circulars: which should I use?</h2></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">Method</th><th scope="col">You need</th><th scope="col">Good points</th><th scope="col">Watch out for</th></tr></thead><tbody>
<tr><td><strong>Magic loop</strong></td><td>One circular, 32 in (80 cm) or longer</td><td>One needle does every size, stitches can't fall off, easy to try on</td><td>A stiff cable; two ladder points</td></tr>
<tr><td><strong>DPNs</strong></td><td>A set of 4 or 5, 6-8 in (15-20 cm)</td><td>Classic for socks and crowns, short and light</td><td>Needles slipping out; three or four ladder points</td></tr>
<tr><td><strong>Two circulars</strong></td><td>Two circulars, same size, 16-24 in</td><td>Fewer turns than magic loop, half on each needle</td><td>Picking up the wrong needle; costs two needles</td></tr>
<tr><td><strong>16 in circular</strong></td><td>One short circular</td><td>Fastest: no needle changes at all</td><td>Only fits 16 in (40 cm) round or bigger</td></tr>
</tbody></table></div>
<p class="note" style="margin-top:12px">Needle lengths from Knit Picks, Sheep and Stitch and LoveCrafts; the good points and watch-outs are our own summary.</p></div>
<div class="narrow prose">
'''

_h = '<h2>Is knitting in the round the same as knitting flat?</h2>'
_i = krp.index(_h)
krp = krp[:_i] + _kr65_ml + _h + krp[_i + len(_h):]
_q = krp.index('</div>', krp.index('<div class="quick">')) + 6
krp = krp[:_q] + ('\n<p class="sub" style="margin-top:10px">Updated 29 December 2026. Also on this page: <a href="#magic-loop">magic loop step by step</a>, '
                  '<a href="#dpns">double-pointed needles</a>, <a href="#split">a stitch splitter</a> and <a href="#ladders">how to stop ladders</a>.</p>') + krp[_q:]
_end = krp.rindex('</div></section>')
krp = krp[:_end] + ('<div class="note" style="margin-top:18px"><strong>How we checked this page:</strong> needle lengths and the join from Knit Picks, Elizabeth Smith Knits, Berroco and Cocoknits; '
                    'magic loop steps from the Knit Picks magic loop tutorial, Sheep and Stitch and LoveCrafts; double-pointed needles from Yarnspirations and LoveCrafts; '
                    'ladder causes and fixes from Yarnspirations, Dummies and KnitPro, which agree on tightening the stitches at each needle change. '
                    'The drawings, tables, needle length finder and stitch splitter are our own. Last checked 29 December 2026.</div>') + krp[_end:]
assert all(x in krp for x in ('id="magic-loop"', 'id="dpns"', 'id="krs-out"', 'id="ladders"', 'id="which-method"', "Updated 29 December 2026", "Last checked 29 December 2026"))
kr_faq += [
    ("How long a circular needle do I need for magic loop?", "At least 32 inches (80 cm), and 40 inches (100 cm) is easier for most knitters because there is more cable to pull out. A soft, flexible cable matters more than the exact length."),
    ("How do I divide stitches on double-pointed needles?", "Share them as evenly as you can over 3 needles (or 4 in a set of 5), keeping whole pattern repeats on each needle. For 64 stitches in k2, p2 rib on 4 needles, put 16 on each."),
    ("How do I stop ladders when knitting in the round?", "Pull the second stitch on each new needle firmly, keep the needles close at the corners, and if a ladder still shows, move a couple of stitches onto the next needle every few rounds so the change point moves."),
    ("Is magic loop better than double-pointed needles?", "Neither is better: magic loop needs one long circular and stitches can't fall off, while DPNs are short, light and the classic choice for socks. Pick the one that feels comfortable; both make the same tube."),
]
