# 26 Dec 2026 RECOVERY run 45: improve /how-to-weave-in-ends (exec'd from build.py just before its page() call).
# Patches we (page body) and we_faq in place. Drawings and tables are ours.
# Sources (read 26 Dec 2026): Knit Picks "Russian join" (2 Dec 2009: thread the tail back through about 2 in inside the plies,
# more or less depending on how slippery the yarn is; small needle; works on yarns that can't be felted);
# Sheep and Stitch "How to join yarn in knitting: Russian join" (updated 12 Sep 2019: any fibre, weight or colour; pull the
# shorter tail to move bunching into the join); KnitFreedom "Run out of tail" (3 Oct 2010: put the tapestry needle through the
# stitches before threading the short tail, then pull); TECHknitting "Working in too-short ends" (27 Sep 2009: bring the needle to
# the yarn, pierce plies of several stitches, thread the end when the eye is opposite it, use a sharp needle; a hook or threader
# helps). Existing sources on the page: Make and Do Crew, MJ's Off The Hook Designs, Yarnspirations, Cocoknits.
_N5, _B5, _T5, _G5, _Y5 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#7a5a3a"
def _t5(x, y, t, s=12, a="middle", f=_N5, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'
def _vst(x, y, c="#c9b48f"):
    return f'<path d="M{x - 7} {y - 7} L{x} {y + 6} L{x + 7} {y - 7}" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'

def _short_svg():
    s = '<rect width="560" height="240" fill="#fff"/>'
    s += _t5(280, 22, "Weaving in a tail that is too short to thread", 13, w="700")
    heads = [("1. Needle in first", "empty needle under the stitches"), ("2. Then thread and pull", "thread the stub, pull the needle through")]
    for p in range(2):
        ox = 8 + p * 276
        s += f'<rect x="{ox}" y="34" width="268" height="198" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t5(ox + 134, 56, heads[p][0], 12, w="700") + _t5(ox + 134, 72, heads[p][1], 11)
        s += f'<rect x="{ox + 20}" y="88" width="228" height="120" rx="6" fill="#f2e6cf"/>'
        for r in range(4):
            for c in range(9):
                s += _vst(ox + 40 + c * 24, 106 + r * 28)
        # short tail stub coming out of the fabric near the left
        if p == 0:
            s += f'<path d="M{ox + 52} 164 q-6 10 -2 22" stroke="{_B5}" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
            s += _t5(ox + 66, 200, "1 to 2 in stub", 11, a="start", f=_B5, w="700")
            # needle lying under stitches, eye near the stub, point out at the right
            s += f'<line x1="{ox + 60}" y1="160" x2="{ox + 232}" y2="160" stroke="{_N5}" stroke-width="3.2" stroke-linecap="round" stroke-dasharray="0"/>'
            for c in range(3, 8):
                s += _vst(ox + 40 + c * 24, 162, "#c9b48f")
            s += f'<ellipse cx="{ox + 66}" cy="160" rx="6" ry="3" fill="#fbf8f2" stroke="{_N5}" stroke-width="2"/>'
            s += f'<path d="M{ox + 232} 160 l10 0" stroke="{_N5}" stroke-width="2" stroke-linecap="round"/>'
            s += _t5(ox + 200, 148, "point out here", 11, a="end", f=_T5, w="700")
        else:
            s += f'<path d="M{ox + 52} 164 q2 -6 10 -4 L{ox + 140} 160" stroke="{_B5}" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
            s += f'<line x1="{ox + 140}" y1="160" x2="{ox + 250}" y2="128" stroke="{_N5}" stroke-width="3.2" stroke-linecap="round"/>'
            s += f'<ellipse cx="{ox + 146}" cy="158" rx="6" ry="3" fill="#fbf8f2" stroke="{_N5}" stroke-width="2"/>'
            s += f'<path d="M{ox + 214} 118 l24 -6 l-8 18" fill="none" stroke="{_T5}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
            s += _t5(ox + 134, 200, "the tail is drawn into the fabric", 11, f=_B5, w="700")
    return f'<figure class="co-fig"><svg viewBox="0 0 560 240" role="img" aria-label="Two steps for weaving in a short tail: put the needle through first, then thread and pull">{s}</svg><figcaption class="note">Our own drawing.</figcaption></figure>'

def _russian_svg():
    s = '<rect width="560" height="230" fill="#fff"/>'
    s += _t5(280, 22, "Russian join: each tail is sewn back into its own yarn", 13, w="700")
    heads = [("1. Old yarn", "sew tail into itself"), ("2. New yarn", "through the loop, sew back"), ("3. Pull snug", "tug both, trim the tails")]
    for p in range(3):
        ox = 8 + p * 184
        s += f'<rect x="{ox}" y="34" width="176" height="188" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t5(ox + 88, 56, heads[p][0], 12, w="700") + _t5(ox + 88, 72, heads[p][1], 10)
        y = 140
        if p == 0:
            s += f'<path d="M{ox + 10} {y} L{ox + 110} {y}" stroke="{_T5}" stroke-width="5" stroke-linecap="round"/>'
            s += f'<path d="M{ox + 110} {y} q22 0 22 -14 q0 -14 -22 -14 L{ox + 64} {y - 26}" fill="none" stroke="{_T5}" stroke-width="3" stroke-linecap="round" stroke-dasharray="5 4"/>'
            s += _t5(ox + 88, 180, "tail runs inside the plies", 10, f=_T5, w="700")
            s += _t5(ox + 88, 196, "for about 2 in (5 cm)", 10, f=_T5)
        elif p == 1:
            s += f'<path d="M{ox + 10} {y} L{ox + 96} {y}" stroke="{_T5}" stroke-width="5" stroke-linecap="round"/>'
            s += f'<path d="M{ox + 96} {y} q20 0 20 -12 q0 -12 -20 -12" fill="none" stroke="{_T5}" stroke-width="5" stroke-linecap="round"/>'
            s += f'<path d="M{ox + 166} {y + 4} L{ox + 104} {y + 4} q-18 0 -18 -14 q0 -14 18 -14 L{ox + 124} {y - 24}" fill="none" stroke="{_B5}" stroke-width="5" stroke-linecap="round"/>'
            s += _t5(ox + 88, 180, "new loop links the old one", 10, f=_B5, w="700")
            s += _t5(ox + 88, 196, "like two chain links", 10, f=_B5)
        else:
            s += f'<path d="M{ox + 10} {y} L{ox + 86} {y}" stroke="{_T5}" stroke-width="5" stroke-linecap="round"/>'
            s += f'<path d="M{ox + 80} {y} L{ox + 96} {y}" stroke="{_N5}" stroke-width="8" stroke-linecap="round"/>'
            s += f'<path d="M{ox + 92} {y} L{ox + 166} {y}" stroke="{_B5}" stroke-width="5" stroke-linecap="round"/>'
            s += f'<path d="M{ox + 88} {y - 10} l0 -18" stroke="{_G5}" stroke-width="2.4"/>'
            s += _t5(ox + 88, y - 34, "slightly thicker", 10, f=_N5, w="700")
            s += _t5(ox + 88, 180, "no ends to weave in", 10, f=_T5, w="700")
    return f'<figure class="co-fig"><svg viewBox="0 0 560 230" role="img" aria-label="Three steps of a Russian join">{s}</svg><figcaption class="note">Our own drawing. Teal is the old yarn, berry the new yarn.</figcaption></figure>'

WE_PROB = [
    ("A tail pokes out after washing", "Woven in one direction only, or trimmed before the fabric was stretched", "Pull it to the wrong side with a hook, weave a third direction through different strands, stretch, then trim"),
    ("The tail shows on the right side", "Weaving went through the full stitch, or across a colour line", "Weave through the back bumps or posts only, in stitches of the same colour"),
    ("The fabric puckers where the end is", "Tail pulled too tight while weaving", "Stretch the fabric gently before trimming so the tail lies at the same tension as the stitches"),
    ("A lump where the end sits", "Thick yarn woven in as one strand", "Split the plies and weave each one separately, in different directions"),
    ("The tail slides back out", "Slippery yarn (superwash, silk, bamboo, cotton) or too few stitches", "Weave 5 to 7 stitches each way, split the plies on the way back, three directions"),
    ("A hole or gap at a colour change", "The two tails were woven away from each other", "Before weaving, cross the two tails once to close the gap, then weave each into its own colour"),
    ("The edge has gone stiff or wavy", "Many ends all woven into the same few edge stitches", "Spread them out: weave some along the edge, others diagonally into the fabric"),
    ("The tail is too short to thread", "Cut too close, or ran out of yarn", "Use the needle-first trick below, or a needle threader or small hook"),
]

_we45 = f'''<h2 id="russian-join">How do I do a Russian join?</h2>
<p>A Russian join links a new ball to the old one so there are <strong>no ends to weave in</strong> later. It works on any fibre, including superwash and cotton that won't felt for a spit splice.</p>
{_russian_svg()}
<ol><li>Thread the old yarn on a small, sharp tapestry needle. Bend the tail back and sew it into the middle of its own plies for about <strong>2 in (5 cm)</strong>, leaving a small loop. Go a little further for slippery yarn.</li>
<li>Pull the needle off, smoothing the bunched yarn along the tail.</li>
<li>Thread the new yarn, pass it through the loop of the old yarn, then sew its tail back into its own plies the same way.</li>
<li>Pull both main strands so the loops close up like two chain links. If the join looks baggy, tug the shorter tail.</li>
<li>Trim the two little tails close.</li></ol>
<p>The join is a little thicker for about 2 in. In a single colour that rarely shows. For a <strong>colour change</strong>, time it so the join sits at the end of the row, or the two colours will mix in the middle of a row.</p>
<h2 id="stripes">How do I weave in ends in stripes and colourwork?</h2>
<ul><li><strong>Weave each tail into its own colour.</strong> A red tail in a white stripe shows through, especially in open stitches.</li>
<li><strong>Close the gap first.</strong> Cross the old and new tails once at the colour change, then weave each one away in opposite directions.</li>
<li><strong>Go sideways, not up.</strong> In narrow stripes, weave along the row inside the stripe rather than across it.</li>
<li><strong>In stranded knitting</strong>, weave the tail through the back of the floats or purl bumps of the same colour, so it can't peek between stitches.</li></ul>
<h2 id="short">What if the tail is too short?</h2>
<p>If you cut too close and can't thread the needle, don't thread it yet. <strong>Put the empty needle in first.</strong></p>
{_short_svg()}
<ol><li>Run the unthreaded tapestry needle through the stitches on the wrong side, starting right next to the stub, so its eye ends up beside the stub.</li>
<li>Thread the stub through the eye. A needle threader, dental floss loop or tiny crochet hook helps.</li>
<li>Hold the stub and pull the needle the rest of the way through. The tail is dragged into the stitches and drops out of the eye.</li>
<li>A sharp needle that splits the plies grips better than a blunt one for this.</li></ol>
<p>A tail of about 1 to 2 in (3 to 5 cm) is usually enough this way. Next time, leave 6 in.</p>
<h2 id="problems">Ends coming loose or showing? Fix it here</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Likely cause</th><th scope="col">Fix</th></tr></thead><tbody>
{"".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in WE_PROB)}</tbody></table></div>
<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> tail lengths and weaving methods from Make and Do Crew, MJ's Off The Hook Designs, Yarnspirations and Cocoknits; the Russian join from Knit Picks and Sheep and Stitch; the short-tail trick from KnitFreedom and TECHknitting. The fix table, drawings and helper are ours. Last checked 26 December 2026.</div>
'''
_anchor45 = '<p>What next? Learn the neatest way to finish knitting'
assert _anchor45 in we
we = we.replace(_anchor45, _we45 + _anchor45, 1)
_rj_old = '<li><strong>Join same-colour yarn with a Russian join or spit splice</strong> (for wool that felts), which leaves no ends at all.</li>'
assert _rj_old in we
we = we.replace(_rj_old, '<li><strong>Join same-colour yarn with a <a href="#russian-join">Russian join</a> or spit splice</strong> (spit splice only for wool that felts), which leaves no ends at all.</li>', 1)
_q_old = we[we.index('<div class="quick">'):we.index('</div>', we.index('<div class="quick">')) + 6]
_q_new = ('<div class="quick"><strong>Quick answer:</strong> leave a tail of about <strong>6 in (15 cm)</strong> and, on the <strong>wrong side</strong>, '
          'sew it with a tapestry needle through 1 to 2 in of stitches of the same colour, then <strong>change direction</strong> and go back through different strands. '
          'Stretch the fabric gently and trim close; weave in before blocking and skip the knots.</div>'
          '\n<p class="sub" style="margin-top:10px">Updated 26 December 2026. Also on this page: <a href="#russian-join">the Russian join (no ends at all)</a>, '
          '<a href="#stripes">ends in stripes and colourwork</a>, <a href="#short">a tail that is too short</a> and '
          '<a href="#problems">ends that come loose or show</a>.</p>')
we = we.replace(_q_old, _q_new, 1)
we_faq += [
    ("How do you do a Russian join?", "Sew the tail of the old yarn back into its own plies for about 2 in, leaving a loop. Pass the new yarn through that loop and sew its tail back into itself the same way. Pull both strands snug and trim. There are no ends to weave in."),
    ("How do you weave in an end that is too short?", "Put the empty tapestry needle through the stitches first, with its eye next to the short tail. Then thread the tail and pull the needle through. A tail of 1 to 2 in is usually enough."),
    ("Why do my ends keep coming out?", "They were woven in one direction only, through too few stitches, or the yarn is slippery. Weave through different strands in two or three directions, split the plies, and stretch the fabric before trimming."),
    ("How do you weave in ends when changing colours?", "Cross the two tails once to close the gap, then weave each tail into stitches of its own colour, going along the stripe rather than across it, so it doesn't show on the front."),
]
