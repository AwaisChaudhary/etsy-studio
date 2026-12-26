# 26 Dec 2026 RECOVERY run 41: improve /how-to-fix-a-dropped-stitch (exec'd from build.py just before its page() call).
# Patches dsp (page body) and ds_faq in place. Drawings and tables are ours.
# Sources (read 26 Dec 2026): Dummies "How to find and secure a dropped stitch" (recent drop = a horizontal strand never pulled
# through; older drop = a ladder with the stray stitch at the bottom; stretch it out and hold with a safety pin);
# Nourish and Nestle "Dropped stitches: diagnose, prevent and cure them" (run like a nylon ladder; causes: no point protectors,
# stitches sliding off; prevention: look often, count often, point protectors; rungs behind the stitch for a knit);
# Cocoknits "How to fix dropped stitches part V: edge stitches" (edge loops are the ladder; straighten/pin them, start with the
# innermost stitch, pull the bottom of each outer loop through from behind); LoveCrafts "4 ways to pick up a dropped stitch"
# (8 Sep 2026: hook, working needles - fiddliest, spare needles, sew in after cast off); Sheep and Stitch "How to use lifelines"
# (updated 6 Apr 2025: smooth contrasting yarn or unwaxed floss, same weight or thinner, blunt tapestry needle through live stitches,
# before a new section or every few rows while learning, count after picking up); Yarnspirations "How to use a lifeline"
# (4 Jun 2023: smooth, thinner, won't bleed, longer than the work; about every 10 rows in difficult lace; back on without twisting).
_N1, _B1, _T1, _G1 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14"
def _t1(x, y, t, s=12, a="middle", f=_N1, w="400"): return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'

def _life_svg():
    s = '<rect width="560" height="260" fill="#fff"/>'
    s += _t1(280, 22, "A lifeline: a safety thread through one row of stitches", 13, w="700")
    heads = [("1. Thread it in", "smooth yarn through every live stitch"), ("2. Rip back to it", "the row on the thread can't unravel")]
    for p in range(2):
        ox = 8 + p * 276
        s += f'<rect x="{ox}" y="34" width="268" height="218" rx="12" fill="#fbf8f2" stroke="#e3ddd0"/>'
        s += _t1(ox + 134, 56, heads[p][0], 12, w="700") + _t1(ox + 134, 72, heads[p][1], 11)
        s += f'<rect x="{ox + 24}" y="{96 if p == 0 else 156}" width="220" height="{116 if p == 0 else 56}" rx="6" fill="#f2e6cf"/>'
        rows = 5 if p == 0 else 2
        top = 106 if p == 0 else 166
        for r in range(rows):
            for c in range(9):
                s += _kst(ox + 42 + c * 23, top + r * 22, _Y2, 2.4)
        if p == 0:
            s += _needle(ox + 14, 92, ox + 254, 92)
            for c in range(9):
                s += f'<ellipse cx="{ox + 42 + c * 23}" cy="92" rx="6" ry="9" fill="none" stroke="{_Y2}" stroke-width="2.4"/>'
            ly = top + 2 * 22 - 4
        else:
            for c in range(9):
                s += f'<ellipse cx="{ox + 42 + c * 23}" cy="146" rx="6" ry="10" fill="none" stroke="{_Y}" stroke-width="3"/>'
            ly = 146
            s += (f'<path d="M{ox + 226} 140 q14 -16 0 -30 q-14 -14 2 -26 q14 -10 4 -20" fill="none" stroke="{_Y}" stroke-width="2.6" stroke-linecap="round"/>'
                  + _t1(ox + 206, 100, "ripped yarn", 11, a="end", f=_B1, w="700"))
        d = f"M{ox + 26} {ly}"
        for c in range(9):
            x = ox + 42 + c * 23
            d += f" L{x - 5} {ly} M{x + 5} {ly}"
        d += f" L{ox + 242} {ly}"
        s += f'<path d="{d}" fill="none" stroke="{_T1}" stroke-width="3.4" stroke-linecap="round"/>'
        s += f'<path d="M{ox + 242} {ly} q12 4 14 18" fill="none" stroke="{_T1}" stroke-width="3.4" stroke-linecap="round"/>'
        s += _t1(ox + 30, 234 if p == 0 else 128, "lifeline (teal)", 11, a="start", f=_T1, w="700")
    return ('<svg viewBox="0 0 560 260" role="img" aria-label="Two panels. One: a teal lifeline threaded through every stitch of a row a few rows below the needle. Two: after ripping back, the stitches on the lifeline are held open as loops and nothing below it unravels.">' + s + '</svg>')

DS41_PROBS = [
    ("Fixed stitch looks bigger or looser than its neighbours", "A rung was skipped, or yarn bunched at the top", "Tug the fabric sideways and lengthways along that column; blocking evens out the rest"),
    ("Fixed stitch looks tight and pulls in", "Rungs pulled through too firmly, or a much smaller hook", "Ease yarn from the stitches either side with a needle tip, then block"),
    ("A purl bump in the middle of stockinette", "One rung was pulled through from the back", "Drop the stitch back down to that rung and pull it through from the front"),
    ("Legs cross at the base of the rescued stitch", "It went back on the needle twisted", "Knit it through the back loop, or slip it off and put it back the other way round"),
    ("A loose strand left over at the top", "A rung missed out near the top of the ladder", "Ladder down to it and redo, or pick it up as you knit the row and work it together with that stitch"),
    ("Still one stitch short after the fix", "Another stitch dropped elsewhere, often at the edge", "Count in tens and look along the row and edges for a loop or ladder"),
    ("One stitch too many", "A yarn over or a split strand was knitted as a stitch", "Knit two together at the spot, or tink back to it and drop the extra"),
    ("Ladder runs into a cable, decrease or lace", "That column has shaping above the drop", "Ladder up only to the shaping and rework it, or rip back to a lifeline"),
]
DS41_P = "".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in DS41_PROBS)

_ds41 = f'''<h2 id="spot">How do I know I've dropped a stitch?</h2>
<ul><li><strong>Your count is short.</strong> One fewer stitch at the end of a row is the most common first clue, so count every few rows.</li>
<li><strong>A loose horizontal strand.</strong> If the drop just happened, you'll see a strand of yarn across the gap that was never pulled through a loop (Dummies).</li>
<li><strong>A ladder.</strong> If it has run, there's a column of loose strands like a run in tights, with a loop sitting at the bottom (Dummies, Nourish and Nestle).</li>
<li><strong>A floppy loop at the edge.</strong> Edge stitches don't ladder in the middle of the fabric; the edge just looks loose and loopy (see below).</li></ul>
<p>Whatever you find, slip a stitch marker or safety pin through the loop straight away before you do anything else.</p>
<h2 id="one-row">Just dropped it? Fix it with your needles</h2>
<p>If the stitch has only fallen one row, you don't need a hook. With the knit side facing you:</p>
<ol><li>Find the loop and the loose strand just behind it.</li>
<li>Put the right needle into the loop from front to back, then under the loose strand.</li>
<li>With the left needle, lift the loop over the strand and off the right needle, like binding off. The strand is now a new stitch on the right needle.</li>
<li>Slip it onto the left needle so its front leg is nearer the tip, and knit on.</li></ol>
<p>LoveCrafts calls the needles-only way the fiddliest of the four methods, so for two rows or more switch to a crochet hook.</p>
<h2 id="edge">How do I fix a dropped edge stitch?</h2>
<p>An edge stitch has no ladder beside it. Instead, the edge turns into a row of big, twisted loops, and each loop is one row. Cocoknits' way: pin the work flat and straighten each edge loop so you can see its top and bottom. Put the hook into the dropped stitch from front to back, then reach for the <strong>bottom of the next edge loop from behind</strong> and pull it through. Repeat up the edge, then put the last loop back on the needle untwisted. If two stitches dropped at the edge, fix the inner one first.</p>
<h2 id="problems">Dropped stitch fix gone wrong? What you see and how to sort it</h2></div>
<div class="narrow"><div class="tbl-wrap"><table><thead><tr><th scope="col">What you see</th><th scope="col">Usual cause</th><th scope="col">Fix</th></tr></thead><tbody>{DS41_P}</tbody></table></div></div>
<div class="narrow prose">
<h2 id="lifeline">How do you put in a lifeline?</h2>
<p>A lifeline is a smooth thread run through one row of live stitches. If something goes wrong above it, you can rip back to that row and nothing below it unravels.</p>
<figure class="co-fig">{_life_svg()}<figcaption class="note">Our drawing.</figcaption></figure>
<ol><li><strong>Pick the thread.</strong> Smooth, contrasting yarn that is the same weight or thinner than yours, or unwaxed dental floss. Avoid fluffy yarn, and anything that could bleed colour (Sheep and Stitch, Yarnspirations).</li>
<li><strong>Thread it in.</strong> Cut a piece longer than the row. With a blunt tapestry needle, go through every stitch on the needle, leaving the stitches on, and leave both ends hanging. Go past stitch markers, not through them, so the markers can still move.</li>
<li><strong>Knit on as normal.</strong> Leave the lifeline in that row.</li>
<li><strong>If you need it,</strong> slide the needle out and rip back. The yarn stops at the lifeline. Put those stitches back on a needle (a smaller one is easier), with the front leg nearer the tip so they aren't twisted, and count them.</li>
<li><strong>Take it out</strong> by pulling one end once you're past the hard part or the piece is done.</li></ol>
<p>When? Before something new: a lace chart, cables, a hat's crown decreases or a colour change. In difficult lace, Yarnspirations suggests about every 10 rows.</p>
<p class="note">How we checked this page: the hook and knit/purl pickups against Dummies, LoveCrafts, Yarnspirations and Garnstudio (DROPS); spotting a drop against Dummies and Nourish and Nestle; edge stitches against Cocoknits; lifelines against Sheep and Stitch and Yarnspirations. The fix table and drawings are ours. Last checked 26 December 2026.</p>
'''

_anchor41 = '<h2>What if I find it after binding off?</h2>'
assert _anchor41 in dsp
dsp = dsp.replace(_anchor41, _ds41 + _anchor41, 1)
_lead_old = "<p>Our tip for next time: before a tricky section, thread a smooth waste yarn through every stitch of one row with a tapestry needle. That \"lifeline\" stops you ripping back further than that row.</p>"
assert _lead_old in dsp
dsp = dsp.replace(_lead_old, '<p>Our tip for next time: before a tricky section, put in a <a href="#lifeline">lifeline</a> so you never have to rip back further than that row.</p>', 1)
_q_old = dsp[dsp.index('<div class="quick">'):dsp.index('</div>', dsp.index('<div class="quick">')) + 6]
_q_new = ('<div class="quick"><strong>Quick answer:</strong> catch the loose loop with a stitch marker, then, with the knit side facing you, '
          'use a <strong>crochet hook</strong> to pull each loose strand of the ladder through the loop, <strong>starting with the lowest</strong>. '
          'Put the last loop back on the left needle untwisted, front leg nearer the tip, and knit on.</div>'
          '\n<p class="sub" style="margin-top:10px">Updated 26 December 2026. Also on this page: <a href="#spot">how to tell you dropped one</a>, '
          '<a href="#one-row">fixing it with just your needles</a>, <a href="#edge">dropped edge stitches</a>, '
          '<a href="#problems">when the fix looks wrong</a> and <a href="#lifeline">how to put in a lifeline</a>.</p>')
dsp = dsp.replace(_q_old, _q_new, 1)
ds_faq += [
    ("How do I know if I dropped a stitch?", "Your stitch count is one short, or you see a loose horizontal strand or a ladder of strands running down the fabric with a loop at the bottom. At the edge it shows as big floppy loops instead of a ladder."),
    ("Can I fix a dropped stitch without a crochet hook?", "Yes, if it only fell a row or two. Put the right needle into the loop and under the loose strand behind it, lift the loop over the strand with the left needle, then move the new stitch back to the left needle."),
    ("How do you fix a dropped stitch at the edge of knitting?", "Straighten the edge loops, put a hook into the dropped stitch from the front, and pull the bottom of each edge loop through in turn, working up the edge. Put the last loop back on the needle untwisted."),
    ("What is a lifeline in knitting?", "A smooth thread, such as thin contrasting yarn or unwaxed dental floss, run through every stitch of one row with a tapestry needle. If you rip back, the knitting stops unravelling at that row."),
]
