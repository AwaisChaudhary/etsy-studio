# 28 Dec 2026 RECOVERY run 62: improve /how-to-read-crochet-patterns (exec'd from stockread.py just before its SHOP_FOR/page() call).
# Patches rp (page body) and rp_faq in place. Drawing, tables and wording are ours.
# Sources (read 28 Dec 2026): Lion Brand "Glossary: turning chain" (sc 1, hdc 2, dc 3, tr 4; for sc the chain does not count;
# when it counts it takes the place of the first stitch and you work into it at the end of the next row); Dummies "How to crochet
# a turning chain" (Brittain & Manthey, upd. 2017: sl st 0, sc 1, hdc 2, dc 3, tr 4, dtr 5; almost always counts except for sc);
# Moogly "All about turning chains" (2012, mod. 2018: chains = stitch height 9 times out of 10; some use ch 2 for dc);
# Moogly "Circles: rounds vs spirals" (mod. 11 Feb 2025: joined rounds = sl st join + chain up, seam to hide; spirals continuous,
# need a marker, amigurumi mostly spirals, rounds for a flat or even edge).
_N2, _B2, _T2, _G2, _M2 = "#1f2a44", "#b8326a", "#2f8f8a", "#e39a14", "#6b6458"


def _t2(x, y, t, s=12, a="middle", f=_N2, w="400"):
    return f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="{f}" font-weight="{w}" font-family="Inter,sans-serif">{t}</text>'


def _tch62_svg():
    s = '<rect width="600" height="220" fill="#fff"/>'
    s += _t2(300, 24, "Turning chain = the height of the next row's stitches", 13, w="700")
    base = 150
    cols = [("sc", 1, "ch 1", "doesn't count"), ("hdc", 2, "ch 2", "pattern decides"), ("dc", 3, "ch 3", "usually counts"), ("tr", 4, "ch 4", "usually counts")]
    for i, (st, n, chl, cnt) in enumerate(cols):
        cx = 75 + i * 150
        # row below
        s += f'<rect x="{cx - 55}" y="{base}" width="110" height="10" rx="3" fill="#eaf4f3" stroke="{_T2}" stroke-width="1.5"/>'
        # chain ovals stacked
        for k in range(n):
            s += f'<ellipse cx="{cx - 22}" cy="{base - 12 - k * 24}" rx="7" ry="11" fill="none" stroke="{_B2}" stroke-width="2.2"/>'
        top = base - n * 24
        # stitch post of matching height
        if st != "sc":
            s += f'<path d="M{cx + 22} {base} V{top}" stroke="{_N2}" stroke-width="3" stroke-linecap="round"/>'
            s += f'<path d="M{cx + 12} {top} H{cx + 32}" stroke="{_N2}" stroke-width="3" stroke-linecap="round"/>'
        for k in range(max(0, n - 2)):
            yy = top + 18 + k * 12
            s += f'<path d="M{cx + 15} {yy + 5} L{cx + 29} {yy - 5}" stroke="{_N2}" stroke-width="2.2"/>'
        if st == "sc":
            s += f'<path d="M{cx + 14} {top + 2} L{cx + 30} {base - 4} M{cx + 30} {top + 2} L{cx + 14} {base - 4}" stroke="{_N2}" stroke-width="2.2"/>'
        s += _t2(cx - 22, base + 30, chl, 12, f=_B2, w="700") + _t2(cx + 22, base + 30, st, 12, w="700")
        s += _t2(cx, base + 50, cnt, 11, f=_M2)
    return ('<figure class="co-fig"><svg viewBox="0 0 600 220" role="img" aria-label="Four turning chains drawn beside the stitch they '
            'match: 1 chain next to a single crochet, 2 chains next to a half double crochet, 3 chains next to a double crochet and 4 chains '
            'next to a treble crochet. The chain for single crochet does not count as a stitch; for double and treble it usually does.">' + s +
            '</svg><figcaption class="note">Our own drawing. Each chain is about as tall as one "step" of the stitch, so taller stitches need more chains.</figcaption></figure>')


_rp62_tch = f'''<h2 id="turning-chain">Turning chains: how many, and do they count?</h2>
<p><strong>Short answer:</strong> chain 1 for single crochet, 2 for half double, 3 for double and 4 for treble. The chain 1 before single crochet never counts as a stitch; a chain 3 or 4 usually does, and a chain 2 depends on the pattern, so check the notes.</p>
{_tch62_svg()}
<p>Most "my stitch count is off by one" problems come from the turning chain. If it counts, it <em>is</em> the first stitch, so you skip the first stitch of the row and work your last stitch into the top of the turning chain from the row before. If it doesn't count, you work into the very first stitch and ignore the chain at the end.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Row of</th><th scope="col">Turning chain</th><th scope="col">Counts as a stitch?</th><th scope="col">First stitch goes</th><th scope="col">Last stitch goes</th></tr></thead><tbody>
<tr><td><strong>Single crochet (sc)</strong></td><td>Ch 1</td><td>No</td><td>Into the first stitch</td><td>Into the last stitch (not the chain)</td></tr>
<tr><td><strong>Half double (hdc)</strong></td><td>Ch 2</td><td>Pattern decides</td><td>First stitch if it doesn't count, second if it does</td><td>Top of the ch 2 only if it counts</td></tr>
<tr><td><strong>Double (dc)</strong></td><td>Ch 3</td><td>Usually, "ch 3 (counts as dc)"</td><td>Into the second stitch</td><td>Into the top of the ch 3</td></tr>
<tr><td><strong>Treble (tr)</strong></td><td>Ch 4</td><td>Usually</td><td>Into the second stitch</td><td>Into the top of the ch 4</td></tr>
<tr><td><strong>Double treble (dtr)</strong></td><td>Ch 5</td><td>Usually</td><td>Into the second stitch</td><td>Into the top of the ch 5</td></tr>
<tr><td><strong>Slip stitch (sl st)</strong></td><td>None</td><td>-</td><td>Into the first stitch</td><td>Into the last stitch</td></tr>
</tbody></table></div>
<p class="note">Some patterns use ch 2 for a double crochet row, or a "stacked" or chainless first stitch, because ch 3 can leave a gappy edge. The pattern's notes win over this table. These are US names; in UK patterns the same rows are dc, htr, tr and dtr.</p>
<h2 id="spiral">Joined rounds or a spiral: how to tell</h2>
<p><strong>Short answer:</strong> if each round ends with "join with sl st to first st" and the next starts with a chain, you're working joined rounds. If rounds just run on ("Rnd 3: [sc, inc] x 6 (18)") with no join and no chain, it's a spiral, so put a marker in the first stitch of every round.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col"></th><th scope="col">Joined rounds</th><th scope="col">Spiral (continuous) rounds</th></tr></thead><tbody>
<tr><td><strong>The pattern says</strong></td><td>"Join with sl st", "ch 1 (or ch 3)" at the start of each round</td><td>No join, no chain up; often "do not join" or "work in a spiral"</td></tr>
<tr><td><strong>Start of round</strong></td><td>The chain shows you where it is</td><td>Invisible: move a stitch marker up every round</td></tr>
<tr><td><strong>Look</strong></td><td>A faint seam line where the rounds join</td><td>No seam, but a small step where the last round ends</td></tr>
<tr><td><strong>Stitch count</strong></td><td>The join and starting chain usually aren't counted</td><td>Every stitch counts; nothing extra</td></tr>
<tr><td><strong>Used for</strong></td><td>Granny squares, coasters, mandalas, hats with stripes, anything needing a level edge</td><td>Amigurumi, most toys and many beanies</td></tr>
<tr><td><strong>Finishing</strong></td><td>Join the last round and fasten off</td><td>Work a few shorter stitches (hdc, sc, sl st) to smooth the step, then fasten off</td></tr>
</tbody></table></div>
<p>Building a circle or hat crown? The <a href="{href("crochet-circle-calculator.html")}">crochet circle calculator</a> writes every round of a flat circle for you.</p>
<h2 id="stuck">When a line doesn't make sense</h2>
<div class="tbl-wrap"><table><thead><tr><th scope="col">What happens</th><th scope="col">Likely reason</th><th scope="col">Try this</th></tr></thead><tbody>
<tr><td><strong>One stitch too many at the end of a row</strong></td><td>You worked into the first stitch when the turning chain counts, or into the turning chain when it doesn't</td><td>Check the notes, then use the turning chain table above</td></tr>
<tr><td><strong>One stitch too few</strong></td><td>You skipped the top of a counting turning chain, or the last stitch hid under it</td><td>Put a marker in the last stitch of every row</td></tr>
<tr><td><strong>Your round count keeps drifting</strong></td><td>Spiral rounds with no marker, or counting the join as a stitch</td><td>Marker in the first stitch; don't count joins or starting chains</td></tr>
<tr><td><strong>The stitches look far too tall or short</strong></td><td>A UK pattern read with US names (or the other way)</td><td>Look for sc (US) or htr (UK); see <a href="{href("crochet-terms.html")}">US vs UK crochet terms</a></td></tr>
<tr><td><strong>The repeat doesn't fit the row</strong></td><td>Wrong count from the row before, or "3 more times" read as 3 in total</td><td>Paste the line in the explainer above with your last count</td></tr>
<tr><td><strong>"Ch-sp" with nowhere to go</strong></td><td>You're looking for a stitch on top of the chain</td><td>Work into the gap under the chain, not into the chain itself</td></tr>
<tr><td><strong>The piece is too big or small</strong></td><td>Your gauge differs from the pattern's</td><td>Swatch, then change hook size; see the <a href="{href("gauge-converter.html")}">gauge converter</a></td></tr>
<tr><td><strong>A row truly can't be worked as written</strong></td><td>A mistake in the pattern</td><td>Search the pattern name with "errata" or check the designer's page before you rip back</td></tr>
</tbody></table></div>
'''

_h_tips = '<h2>Tips for your first pattern</h2>'
_i = rp.index(_h_tips)
rp = rp[:_i] + _rp62_tch + _h_tips + rp[_i + len(_h_tips):]
_e = rp.index('</div></div></section>', rp.index('id="stuck"'))
rp = rp[:_e] + ('<div class="note" style="margin-top:14px"><strong>How we checked this page:</strong> pattern layout, skill levels and chart symbols follow the Craft Yarn Council standards. '
                'Turning chain heights and when they count were checked against Lion Brand\'s glossary, Dummies "How to crochet a turning chain" and Moogly "All about turning chains", which agree on 1, 2, 3 and 4 chains for sc, hdc, dc and tr; '
                'joined and spiral rounds against Moogly "Circles: rounds vs spirals". Patterns differ, so a pattern\'s own notes come first. '
                'The drawings, tables and line explainer are our own. Last checked 28 December 2026.</div>\n') + rp[_e:]
_q1 = rp.index('</div>', rp.index('<div class="quick">')) + 6
rp = rp[:_q1] + ('\n<p class="sub" style="margin-top:10px">Updated 28 December 2026. Also on this page: <a href="#turning-chain">turning chains and when they count</a>, '
                 '<a href="#spiral">joined rounds or a spiral</a> and <a href="#stuck">what to do when a line makes no sense</a>.</p>') + rp[_q1:]
assert all(x in rp for x in ('id="turning-chain"', 'id="spiral"', 'id="stuck"', "Updated 28 December 2026", "Last checked 28 December 2026"))
rp_faq += [
    ("How many chains do I need to turn in crochet?", "Match the height of the next row: chain 1 for single crochet, 2 for half double, 3 for double, 4 for treble and 5 for double treble (US terms). Some patterns use one fewer for a neater edge."),
    ("Why do I keep gaining or losing a stitch at the end of crochet rows?", "Usually the turning chain. If it counts as a stitch, skip the first stitch and work the last one into the top of the turning chain; if it doesn't, work into the first stitch and ignore the chain."),
    ("How do I know if I should join my crochet rounds?", "If the pattern says 'join with sl st' and starts each round with a chain, join. If rounds run on with no join or chain, as in most amigurumi, work in a spiral with a stitch marker in the first stitch."),
    ("Does the join or starting chain count in the stitch count of a round?", "Usually not. The slip stitch join never counts, and a ch 1 at the start doesn't either; a ch 3 that says 'counts as dc' is the one exception and is included in the count."),
]
