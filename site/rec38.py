# 25 Dec 2026 RECOVERY run 38: improve /how-to-bind-off-knitting (exec'd from build.py just before its page() call).
# Patches bo (page body) and bo_faq in place. Drawings and tables are ours.
# Sources (read 25 Dec 2026): Cocoknits "How to work Jeny's stretchy bind-off" (yarn over backward before a knit, normal
# yarn over before a purl, pass the earlier stitch over; used on sweater and sleeve hems; a commenter measured ~6.25 x the width);
# Knitty Fall 2009 "Jeny's surprisingly stretchy bind-off" (reverse yarn over for knits, usual for purls; yarn over and the
# previous stitch go over together; hats, necks, toe-up socks); Ysolda "3 easy stretchy bind-offs" (27 May 2021: JSSBO rounder
# and stretchier, ribbing, toe-up cuffs, neckbands; p2tog and k2tog-tbl bind offs; size up if you knit tightly; pull the last
# loop through to avoid an ear; tubular for the most elastic rib); Tin Can Knits "How to knit an i-cord edge" (13 Jan 2022: add
# 2-4 stitches with a knitted or backward-loop cast on, k2, k2tog tbl, slip 3 back untwisted, repeat; k3tog tbl every 2nd or 3rd
# repeat if the edge ruffles; graft or sew the ends; necklines, shawls, blankets).
_N8, _B8, _T8, _G8, _S8 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#5b6b94"
def _t8(x, y, t, s=12, a="middle", f=_N8, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

def _jssbo_svg():
    s = '<defs><marker id="ar38" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1 L9 5 L1 9" fill="none" stroke="#b8326a" stroke-width="2"/></marker></defs>'
    s += '<rect width="560" height="250" fill="#fff"/>'
    s += _t8(280, 22, "Jeny's stretchy bind off: the yarn over changes direction", 13, w="700")
    def panel(ox, title1, title2, rev):
        p = f'<rect x="{ox+4}" y="34" width="176" height="180" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        p += _t8(ox+92, 56, title1, 12, w="700") + _t8(ox+92, 72, title2, 12)
        # right needle seen end-on, you at the bottom (front), work behind (back)
        p += f'<circle cx="{ox+92}" cy="138" r="13" fill="{_T8}"/>'
        p += _t8(ox+28, 142, "front", 11, f=_S8, w="700") + _t8(ox+156, 142, "back", 11, f=_S8, w="700") + _t8(ox+92, 200, "needle tip towards you", 10, f=_S8)
        if rev:  # back -> over the top -> front
            p += f'<path d="M{ox+122} 152 C{ox+130} 112 {ox+60} 104 {ox+60} 140" fill="none" stroke="{_B8}" stroke-width="3" marker-end="url(#ar38)"/>'
            p += _t8(ox+92, 180, "back, over, to the front", 10, f=_B8)
        else:    # front -> over the top -> back
            p += f'<path d="M{ox+62} 152 C{ox+54} 112 {ox+124} 104 {ox+124} 140" fill="none" stroke="{_B8}" stroke-width="3" marker-end="url(#ar38)"/>'
            p += _t8(ox+92, 180, "front, over, to the back", 10, f=_B8)
        return p
    s += panel(4, "Before a knit stitch:", "yarn over backwards", True)
    s += panel(188, "Before a purl stitch:", "normal yarn over", False)
    ox = 372
    s += f'<rect x="{ox+4}" y="34" width="176" height="180" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
    s += _t8(ox+92, 56, "Then lift both over", 12, w="700") + _t8(ox+92, 72, "the newest stitch", 12)
    s += f'<line x1="{ox+20}" y1="150" x2="{ox+168}" y2="150" stroke="{_T8}" stroke-width="6" stroke-linecap="round"/>'
    for x, c, lab in ((ox+52, _N8, "old"), (ox+92, _B8, "yo"), (ox+132, _G8, "new")):
        p_ = f'<ellipse cx="{x}" cy="150" rx="9" ry="16" fill="none" stroke="{c}" stroke-width="3.2"/>'
        s += p_ + _t8(x, 186, lab, 11, f=c, w="700")
    s += f'<path d="M{ox+52} 128 C{ox+70} 92 {ox+120} 92 {ox+140} 124" fill="none" stroke="{_N8}" stroke-width="2.4" stroke-dasharray="4 4" marker-end="url(#ar38)"/>'
    s += _t8(280, 236, "Teal: right needle. Our own drawing, right-handed, not to scale.", 11, f=_S8)
    return ('<svg viewBox="0 0 560 250" role="img" aria-label="Jeny\'s surprisingly stretchy bind off: before a knit stitch wrap the yarn over backwards, from back to front over the right needle; before a purl stitch do a normal yarn over from front to back; then lift the old stitch and the yarn over together over the newest stitch.">' + s + '</svg>')

def _icord_svg():
    s = '<rect width="560" height="230" fill="#fff"/>'
    s += _t8(280, 22, "I-cord bind off: 3 extra stitches eat the edge one stitch at a time", 13, w="700")
    def loops(ox, n_i, n_e, hi=None):
        o = f'<line x1="{ox+14}" y1="140" x2="{ox+170}" y2="140" stroke="{_S8}" stroke-width="6" stroke-linecap="round"/>'
        xs = []
        for k in range(n_i + n_e):
            x = ox + 156 - k * 20
            c = _T8 if k < n_i else _N8
            if hi is not None and k in hi: c = _B8
            o += f'<ellipse cx="{x}" cy="140" rx="7" ry="14" fill="none" stroke="{c}" stroke-width="3"/>'
            xs.append(x)
        return o, xs
    titles = [("1. Cast on 3 stitches", "onto the left needle"), ("2. Knit 2, then k2tog tbl", "(last cord st + 1 edge st)"), ("3. Slip the 3 stitches", "back to the left needle")]
    for i in range(3):
        ox = 4 + i * 184
        s += f'<rect x="{ox+4}" y="34" width="176" height="166" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t8(ox+92, 56, titles[i][0], 12, w="700") + _t8(ox+92, 72, titles[i][1], 11)
        if i == 0:
            o, xs = loops(ox, 3, 4)
            s += o + _t8(ox+136, 176, "cord", 11, f=_T8, w="700") + _t8(ox+52, 176, "edge stitches", 11, f=_N8, w="700")
        elif i == 1:
            o, xs = loops(ox, 3, 4, hi={2, 3})
            s += o + f'<path d="M{xs[3]-4} 116 Q{(xs[2]+xs[3])/2} 100 {xs[2]+4} 116" fill="none" stroke="{_B8}" stroke-width="2.4"/>'
            s += _t8((xs[2]+xs[3])/2, 176, "together", 11, f=_B8, w="700")
        else:
            o, xs = loops(ox, 3, 3)
            s += o + f'<path d="M{ox+168} 108 L{ox+120} 108" stroke="{_G8}" stroke-width="3" fill="none"/><path d="M{ox+124} 102 L{ox+114} 108 L{ox+124} 114" fill="none" stroke="{_G8}" stroke-width="3"/>'
            s += _t8(ox+92, 176, "one edge stitch fewer", 11, f=_N8, w="700")
    s += _t8(280, 218, "Teal: cord stitches. Navy: stitches still to bind off. Our own drawing, not to scale.", 11, f=_S8)
    return ('<svg viewBox="0 0 560 230" role="img" aria-label="I-cord bind off in three steps: cast on 3 extra stitches onto the left needle, knit 2 and knit the third cord stitch together through the back loop with one edge stitch, then slip the 3 stitches back to the left needle and repeat.">' + s + '</svg>')

BO38_PROBS = [
    ("Edge pulls in and won't stretch as far as the fabric", "Tugging each stitch, or binding off on the working needle", "Rip back the bind-off row only, then redo it with a needle 1 or 2 sizes larger, or use a stretchy bind off"),
    ("Edge flares or goes wavy", "Needle much too big, or a very stretchy bind off on a firm, non-ribbed edge", "Use the working needle or 1 size up and the basic bind off; save Jeny's for rib and cuffs"),
    ("Rib edge pulls in at the knits or splays at the purls", "Bound off knitwise all the way across", "Bind off in pattern: knit the knits, purl the purls"),
    ("Big loop or a little ear on the last corner", "The last stitch stretched as the tail went through", "Knit the last 2 together before the final lift-over, or pull the last loop itself through (Ysolda's tip), then tug"),
    ("A stitch fell off while lifting over", "Lifted the wrong stitch, or both came off together", "Catch it on the left needle straight away before it ladders; see our dropped stitch guide if it ran"),
    ("Ran out of yarn half way along", "Not enough kept for the bind off", "Undo the bound stitches back to the row start, join the new ball there, and bind off again"),
    ("A step where the round started", "The last stitch sits a row higher than the first", "Make a fake stitch with the tail: under both legs of the first bound stitch, back into the last"),
    ("I-cord edge ruffles or pulls tight", "Cord tension doesn't match the edge", "If it ruffles, work k3tog tbl every 2nd or 3rd repeat; if tight, use a bigger needle for the cord"),
]
BO38_P = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in BO38_PROBS)

_bo38 = f'''<h2 id="jeny">How do you do Jeny's surprisingly stretchy bind off?</h2>
<p>It's the basic lift-over bind off with one extra step: a yarn over before every stitch, which gets lifted off with the old stitch. That extra loop is what lets the edge stretch. Use it on toe-up sock cuffs, top-down sleeve cuffs, hems and necklines.</p>
<figure class="co-fig">{_jssbo_svg()}<figcaption class="note">Our drawing, right-handed, seen from the side with the right needle's tip pointing at you.</figcaption></figure>
<ol><li>Work the first stitch as it looks (knit a knit, purl a purl), with a yarn over first as in steps 2 and 3.</li>
<li><strong>Before a knit stitch:</strong> yarn over <em>backwards</em>, taking the yarn from the back, over the top of the right needle, to the front. Then knit the stitch.</li>
<li><strong>Before a purl stitch:</strong> do a normal yarn over, from the front, over the needle to the back and round to the front again. Then purl the stitch.</li>
<li>Lift the yarn over and the stitch before it over the newest stitch together, so only one stitch stays on the right needle.</li>
<li>Repeat steps 2 to 4 to the end, then cut the yarn and pull it through the last loop.</li></ol>
<p>It eats yarn: one knitter quoted by Cocoknits measured about 6¼ times the edge width, roughly twice a basic bind off. If your edge flares, the yarn overs are too big: keep them snug, or use a smaller needle for this row.</p>
<h2 id="icord">How do you do an i-cord bind off?</h2>
<p>An i-cord bind off finishes the edge with a small knitted tube, a neat rounded rope that doesn't curl. It's popular on blanket edges, shawls and necklines and looks the same from both sides.</p>
<figure class="co-fig">{_icord_svg()}<figcaption class="note">Our drawing. Work on the right side, with the yarn behind.</figcaption></figure>
<ol><li>Cast on 3 stitches at the start of the left needle with the knitted cast on (see our <a href="{href("how-to-cast-on-knitting.html")}#knitted">cast on guide</a>). Use 2 for thick yarn, 4 for thin.</li>
<li>Knit 2, then knit the next 2 together through the back loops (k2tog tbl). That joins the last cord stitch to one stitch of your edge and binds the edge stitch off.</li>
<li>Slip the 3 stitches from the right needle back to the left, one at a time, without twisting them. Pull the yarn across the back and repeat from step 2.</li>
<li>When only the 3 cord stitches are left, bind them off and sew the cord's ends together, or graft them for an invisible join on a round edge.</li></ol>
<p>It uses much more yarn than a basic bind off, because you knit 3 stitches for every one bound off: keep at least 4 times what a normal row takes (our estimate).</p>
<h2 id="problems">Bind off problems and how to fix them</h2>
<p>A bind off is only one row, so redoing it is quick. Find what you see on the left.</p></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>{BO38_P}</tbody></table></div></div>
<div class="narrow prose">
<p class="note">How we checked this page: the basic and in-pattern bind offs against Wikipedia's binding off article and Purl Soho; Jeny's stretchy bind off against Cocoknits, Knitty (Fall 2009) and Ysolda; the i-cord bind off against Tin Can Knits; tight-edge and last-stitch fixes against Ysolda and Purl Soho. Yarn amounts marked as estimates are ours. Last checked 25 December 2026.</p>
'''

_anchor38 = '<p>What next? Weave the tail in neatly'
assert _anchor38 in bo
bo = bo.replace(_anchor38, _bo38 + _anchor38, 1)
_note38 = '<p class="note">Our own drawings. "Bind off" (US) and "cast off" (UK) are the same thing.</p>'
assert _note38 in bo
bo = bo.replace(_note38, _note38 + '\n<p class="sub" style="margin-top:10px">Updated 25 December 2026. Also on this page: <a href="#jeny">Jeny\'s stretchy bind off step by step</a>, <a href="#icord">the i-cord bind off</a> and <a href="#problems">bind off problems and fixes</a>.</p>', 1)
bo_faq += [
    ("How do you do Jeny's surprisingly stretchy bind off?", "Before each knit stitch wrap a yarn over backwards (back to front), before each purl stitch a normal yarn over, then work the stitch and lift the yarn over and the previous stitch over it together. Repeat to the end."),
    ("How do you do an i-cord bind off?", "Cast on 3 stitches at the start of the left needle, knit 2, knit 2 together through the back loops, then slip the 3 stitches back to the left needle. Repeat until 3 stitches are left, then bind them off and join the ends."),
    ("Why does my bind off flare out?", "The needle is too big, or you used a very stretchy bind off on a firm edge. Bind off with the working needle or one size up, and keep stretchy bind offs for ribbing and cuffs."),
    ("How do I stop a big loop at the end of my bind off?", "Knit the last two stitches together before the final lift-over, or pull the last loop itself through instead of threading the tail, then tug it closed."),
]
