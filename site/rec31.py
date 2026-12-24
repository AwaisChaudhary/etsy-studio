# 24 Dec 2026 RECOVERY run 31: new blocks for /journal-prompts (JP31_*) and /blanket-size-calculator (BK31_*).
# Executed from build.py just before the journal prompts page (BK31_* need bk_yd, so they are built by bk31() later).
# Sources (read or checked 24 Dec 2026):
# - Resizing by stitch multiple: Yarnspirations / Red Heart "The math behind patterns: what does a multiple of 3 + 2 mean?"
#   (stitches per inch from the pattern, inches to add x stitches per inch, round to the nearest whole repeat, add the same
#   number of chains to the foundation chain, check the new stitches per inch). AllFreeCrochet "How to make a crochet blanket
#   bigger or smaller" (add or subtract rows, swatch, a border adds a few inches all round, note every change).
#   FaveCrafts "How to resize crochet afghan patterns" (add chains, a bigger hook or bulkier yarn makes it bigger and changes the yarn).
# - Yarn for a resized blanket scaled by area (our maths; none of the guides gives a formula, so it is labelled an estimate).
# - Journal prompts and the word-of-the-year method are our own words. SERP 24 Dec ('new year journal prompts', 'january 2027
#   journal prompts'): Templacity printable January 2027 prompts, Calm, Day One, The Everygirl -> printable month calendar is the gap.

JP31_JAN = [
    "Write down three things you want to remember from last year.",
    "What does a good ordinary day look like for you?",
    "List the small things that make winter better.",
    "One thing you want to learn this year, and the first step.",
    "Describe the view from your window this morning.",
    "A recipe you want to cook more often this year.",
    "Glue in a receipt and write the story behind it.",
    "Who do you want to see more of this year?",
    "A habit you are letting go of, and why.",
    "Your word of the year: write it big and decorate it.",
    "Ten things that are going well right now.",
    "A place near home you have never visited.",
    "Something you made with your hands last year.",
    "The book by your bed and what it is teaching you.",
    "Halfway through January: what is working so far?",
    "A letter to someone you miss.",
    "The song you keep playing this month.",
    "Make a page of the colours you want around you this year.",
    "What do you need less of?",
    "A winter memory from when you were small.",
    "A kind note to yourself for a hard day.",
    "Plan one small adventure for the spring.",
    "Three things you love about your home.",
    "A skill someone taught you, and who it was.",
    "Collect five words you love and say why.",
    "Your perfect slow Sunday, hour by hour.",
    "One tiny goal for February.",
    "Something that made you laugh this week.",
    "What would \"enough\" look like for you this year?",
    "Glue in a ticket, wrapper or tag from this month.",
    "Look back at January: one sentence for each week.",
]
JP31_BACK = ["Your best day of 2026, and why it was good.", "Three things you learned this year.", "A moment you were braver than usual.",
             "The people who made the year better.", "One photo that sums up the year: print it small and glue it in.",
             "Everything you finished, made or mended.", "One thing you would do differently.", "What you are ready to leave in 2026."]
JP31_AHEAD = ["Three words for how you want 2027 to feel.", "One thing to start, one to stop, one to keep.", "Places you want to see in 2027.",
              "One unfinished project you will finish, and by when.", "A letter to open on 31 December 2027.",
              "One small goal for each month of the year.", "What would make January feel calm?", "How you will celebrate small wins."]
JP31_WORD = ["What do you want more of this year?", "Which word keeps coming back when you think about it?", "How will you see the word every day?",
             "What would a day lived by this word look like?", "Which word did you pick last year, and how did it go?", "Who could you share the word with?"]

# Seasonal month list: own prompts for January, other months combine the matching season set (its questions and themes) with
# the memories and self-care questions, in order, so every month has 31 prompts.
_JP31_SET = {x["id"]: x for x in D["prompts"]["sets"]}
_JP31_SEA = {1: "newyear", 2: "winter", 3: "spring", 4: "spring", 5: "spring", 6: "summer", 7: "summer", 8: "summer",
             9: "autumn", 10: "autumn", 11: "autumn", 12: "winter"}
def _jp31_month(m):
    if m == 1: return JP31_JAN
    if m == 2:  # the winter set is Christmas-heavy, so February uses memory and self-care prompts only
        a, b = _JP31_SET["selfcare"], _JP31_SET["memories"]
        L = list(a["write"]) + list(b["write"]) + ["Make a spread about: " + t[0].lower() + t[1:] + "." for t in list(a["theme"]) + list(b["theme"])]
        return L[:31]
    s = _JP31_SET[_JP31_SEA[m]]
    L = list(s["write"]) + ["Make a spread about: " + t[0].lower() + t[1:] + "." for t in s["theme"]] + list(_JP31_SET["memories"]["write"]) + list(_JP31_SET["selfcare"]["write"])
    return L[:31]
JP31_JS = json.dumps({str(m): _jp31_month(m) for m in range(1, 13)}, separators=(",", ":"), ensure_ascii=False)
_jp31_months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
_jp31_opts = "".join(f'<option value="{i + 1}"{" selected" if i == 0 else ""}>{n} 2027</option>' for i, n in enumerate(_jp31_months))
_li = lambda L: "".join(f"<li>{e(x)}</li>" for x in L)

JP31_QUICK = '''<div class="quick"><strong>Quick answer:</strong> a good journal prompt gives you a theme, one thing to glue in and one question to answer, such as "the first frost of the year" with a card envelope and a few lines on the smell of winter. For the new year, try "your best day of 2026" and "three words for how you want 2027 to feel", or print the free 31-day January 2027 prompt calendar below.</div>'''
JP31_SUB = '<p class="sub" style="margin-top:10px">Updated 24 December 2026. Also on this page: <a href="#new-year">New Year prompts for 2027</a>, a <a href="#calendar">printable month of prompts</a> and <a href="#word">how to pick a word of the year</a>.</p>'

JP31_NEWYEAR = f'''<section style="padding-top:0" id="new-year"><div class="narrow prose"><h2>New Year journal prompts for 2027</h2>
<p>Split a New Year spread in two: one page looking back at 2026, one looking ahead. Pick two or three prompts from each list rather than all of them, and glue in something real from the year, like a ticket, a finished calendar page or a photo printed small.</p>
<h3>Looking back at 2026</h3><ul>{_li(JP31_BACK)}</ul>
<h3>Looking ahead to 2027</h3><ul>{_li(JP31_AHEAD)}</ul>
<div class="callout"><strong>Make it a pocket page.</strong> Write the "letter to open on 31 December 2027" on a card, seal it in an envelope and glue the envelope to the page. Our <a href="{href("junk-journal-pockets.html")}">junk journal pockets guide</a> shows easy ones to make.</div>
</div></section>'''

JP31_CAL = f'''<section style="padding-top:0" id="calendar"><div class="narrow prose"><h2>31 days of January journal prompts (printable)</h2>
<p>One small prompt a day keeps a month-long journal going without having to decide what to make. Pick the month, check the list, and print it on one page to keep inside your journal. January uses our own new year prompts; the other months mix the season's prompts with memory and self-care questions.</p></div>
<div class="narrow"><div class="tool"><div class="sheet">
<div class="field"><label for="jpc-m">Month</label><select id="jpc-m">{_jp31_opts}</select></div>
<div class="field"><span class="label" id="jpc-p-l">Paper</span><div class="seg" role="group" aria-labelledby="jpc-p-l" id="jpc-p"><button type="button" data-v="letter" aria-pressed="true">US letter</button><button type="button" data-v="a4" aria-pressed="false">A4</button></div></div>
<p><button type="button" class="btn" id="jpc-print">Print this month</button></p>
<p class="note">Ticks you make are saved on this device, so you can keep track of the days you've done.</p>
</div><div class="result" aria-live="polite"><h3 id="jpc-h">January 2027 prompts</h3><p class="sub" id="jpc-c">31 prompts, one a day</p><ol class="jpc-list" id="jpc-out"></ol></div></div>
<p class="note" style="margin-top:12px">The list prints on its own, without the rest of this page. Skip any day you don't fancy: the prompts work in any order.</p></div></section>'''

_JP31_SVG = '''<svg viewBox="0 0 360 200" role="img" aria-label="A word of the year spread: the word in big letters on the left page, with a tag of reasons and a small calendar on the right page">
<rect x="6" y="8" width="348" height="184" rx="10" fill="#f2ede3" stroke="#1f2a44" stroke-width="2"/>
<line x1="180" y1="8" x2="180" y2="192" stroke="#1f2a44" stroke-width="2" stroke-dasharray="4 4"/>
<rect x="24" y="30" width="138" height="96" rx="6" fill="#fff" stroke="#c9a14a" stroke-width="2" transform="rotate(-3 93 78)"/>
<text x="93" y="88" text-anchor="middle" font-family="Georgia, serif" font-size="30" fill="#a8325e">calm</text>
<rect x="40" y="138" width="106" height="12" fill="#2a8c82" opacity=".6" transform="rotate(2 93 144)"/>
<text x="93" y="172" text-anchor="middle" font-size="11" fill="#1f2a44">1. the word, big</text>
<path d="M200 34 h96 l18 18 v52 h-114 z" fill="#fff" stroke="#1f2a44" stroke-width="1.5"/><circle cx="302" cy="52" r="4" fill="none" stroke="#1f2a44"/>
<line x1="212" y1="58" x2="290" y2="58" stroke="#8a93a8"/><line x1="212" y1="72" x2="290" y2="72" stroke="#8a93a8"/><line x1="212" y1="86" x2="270" y2="86" stroke="#8a93a8"/>
<text x="257" y="124" text-anchor="middle" font-size="11" fill="#1f2a44">2. why this word</text>
<g transform="translate(200 134)"><rect width="96" height="44" rx="3" fill="#fff" stroke="#1f2a44"/>
<g fill="#c9a14a">''' + "".join(f'<rect x="{6 + (i % 7) * 12.6:.1f}" y="{6 + (i // 7) * 12}" width="9" height="8" rx="1.5"/>' for i in range(21)) + '''</g></g>
<text x="308" y="152" font-size="11" fill="#1f2a44">3. tick</text><text x="308" y="166" font-size="11" fill="#1f2a44">it daily</text>
</svg>'''

JP31_WORDSEC = f'''<section style="padding-top:0" id="word"><div class="narrow prose"><h2>How do I pick a word of the year?</h2>
<p>A word of the year is one word you choose to guide the year instead of a list of resolutions, such as <em>calm</em>, <em>make</em>, <em>brave</em> or <em>enough</em>. It works well in a journal because it's easy to come back to on any page.</p>
<ol><li><strong>Brainstorm</strong> ten words that describe how you want the year to feel, not what you want to get done.</li>
<li><strong>Cross out</strong> any that sound like a chore. Keep the ones you'd be happy to see every day.</li>
<li><strong>Answer the questions</strong> below for your last two or three words, then pick the one with the best answers.</li>
<li><strong>Make a spread</strong>: the word in big letters on one page, your reasons on a tag on the other.</li>
<li><strong>Check in monthly</strong>: one line at the end of each month on how the word showed up.</li></ol>
<figure class="r31-fig">{_JP31_SVG}<figcaption class="note">A simple word of the year spread. Our own drawing.</figcaption></figure>
<h3>Word of the year journal prompts</h3><ul>{_li(JP31_WORD)}</ul>
<p>Planning the year as well? Our <a href="{href("2027-goal-planner-printable.html")}">2027 goal planner</a> and <a href="{href("bullet-journal-setup-2027.html")}">2027 bullet journal setup</a> go with these prompts, and the <a href="{href("2027-calendar-printable.html")}">2027 calendar</a> prints a year or month page to glue in.</p>
</div></section>'''

JP31_FAQ = [
    ("What should I write in my journal on New Year's?", "Look back and look ahead: write your best day of the past year, three things you learned and what you want to leave behind, then three words for how you want the new year to feel and one small goal for January."),
    ("What are good January journal prompts?", "Simple daily ones work best: three things to remember from last year, your word of the year, a habit to let go of, ten things going well, and a look back at January in one sentence a week. The printable calendar on this page has 31."),
    ("What is a word of the year?", "One word you choose to guide the year instead of a list of resolutions, such as calm, brave or make. Write it big on a journal page and check in once a month on how it showed up."),
]


def bk31():
    """Blanket page blocks. Built after bk_yd/bk_rng exist."""
    g = globals()
    BK = g["D"]["blankets"]; byid = {b["id"]: b for b in BK}
    # Skeins chart: worsted crochet and knit, plain stitches, high end of the range + nothing else (buy for the high end).
    sk_sizes = [170, 200, 364]
    def sk(b, craft, L): return int(-(-g["bk_yd"](b, 4, craft) * 1.12 // L))
    rows = "".join(f'<tr><th scope="row">{e(b["name"])}<br><span class="muted">{b["w"]} × {b["l"]} in</span></th>' +
                   "".join(f"<td>{sk(b, 1.27, L)}</td>" for L in sk_sizes) + "".join(f"<td>{sk(b, 1.0, L)}</td>" for L in (200, 364)) + "</tr>"
                   for b in BK if b["id"] in ("lovey", "baby", "crib", "lap", "throw", "twin", "full", "queen", "king"))
    th = byid["throw"]; qn = byid["queen"]
    g["BK31_THROW200"] = sk(th, 1.27, 200); g["BK31_THROW364"] = sk(th, 1.27, 364); g["BK31_QUEEN364"] = sk(qn, 1.27, 364)
    g["BK31_SKEINS"] = f'''<section style="padding-top:0" id="skeins"><div class="wrap"><h2>How many skeins for a blanket? (chart)</h2>
<p>Skeins to buy for each size in <strong>worsted weight</strong> yarn, plain stitches, at the high end of our estimate so you don't run short. A crocheted throw takes about <strong>{g["BK31_THROW200"]} skeins of 200 yards</strong> or {g["BK31_THROW364"]} big 364-yard skeins.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Blanket</th><th scope="col">Crochet, 170 yd skeins</th><th scope="col">Crochet, 200 yd</th><th scope="col">Crochet, 364 yd</th><th scope="col">Knit, 200 yd</th><th scope="col">Knit, 364 yd</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note" style="margin-top:12px">Our estimates from this page's model, rounded up, before borders or fringe (add about 1 skein in 10 for a border). Check the yards on your own label: 170, 200 and 364 yards are common worsted skein lengths. Other yarn weights: use the calculator above.</p>
</div></section>'''

    svg = ('<svg viewBox="0 0 360 190" role="img" aria-label="Making a blanket wider by adding whole pattern repeats: a pattern blanket of four repeats next to a wider one of six repeats">'
           '<g font-size="11" fill="#1f2a44">')
    def blank(x, n, lab):
        s = ""
        for i in range(n):
            c = "#a8325e" if i % 2 == 0 else "#2a8c82"
            s += f'<rect x="{x + i * 22}" y="40" width="22" height="100" fill="{c}" opacity="{0.85 if i < 4 else 0.45}"/>'
            s += "".join(f'<path d="M{x + i * 22 + 3} {48 + r * 12} l8 6 l8 -6" fill="none" stroke="#fff" stroke-width="1.6"/>' for r in range(8))
        s += f'<rect x="{x - 4}" y="40" width="4" height="100" fill="#c9a14a"/><rect x="{x + n * 22}" y="40" width="4" height="100" fill="#c9a14a"/>'
        s += f'<text x="{x + n * 11}" y="160" text-anchor="middle">{lab}</text>'
        return s
    svg += blank(24, 4, "Pattern: 4 repeats + edge")
    svg += blank(178, 6, "Wider: 6 repeats + same edge")
    svg += ('<text x="24" y="28">Repeat = one stitch multiple</text><text x="178" y="28">Add whole repeats only</text>'
            '<path d="M134 90 h32" stroke="#1f2a44" stroke-width="2" marker-end="url(#bk31a)"/>'
            '<defs><marker id="bk31a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#1f2a44"/></marker></defs>'
            '<text x="180" y="182" text-anchor="middle">The "+ edge" stitches stay the same</text></g></svg>')
    bopts = "".join(f'<option value="{b["id"]}"{" selected" if b["id"] == "twin" else ""}>{e(b["name"])} ({b["w"]} × {b["l"]} in)</option>' for b in BK) + '<option value="custom">My own size</option>'
    g["BK31_JS"] = json.dumps({b["id"]: [b["w"], b["l"]] for b in BK}, separators=(",", ":"))
    g["BK31_RESIZE"] = f'''<section style="padding-top:0" id="resize"><div class="narrow prose"><h2>How do I resize a blanket pattern?</h2>
<p>Work out how many stitches the pattern gets per inch, multiply by the inches you want to add, and round to the nearest <strong>whole pattern repeat</strong> (the "multiple of X" in the pattern). Add that many stitches to the cast-on or the foundation chain, and work rows until it's long enough. The resizer below does the maths and scales the yarn too.</p>
<figure class="r31-fig">{svg}<figcaption class="note">Only add or take away whole repeats; the extra edge stitches stay as they are. Our own drawing.</figcaption></figure></div>
<div class="narrow"><div class="tool"><div class="sheet">
<div class="row2"><div class="field"><label for="bkr-w">Pattern width (in)</label><input id="bkr-w" type="number" min="4" max="140" step="any" value="50" inputmode="decimal"></div>
<div class="field"><label for="bkr-l">Pattern length (in)</label><input id="bkr-l" type="number" min="4" max="140" step="any" value="60" inputmode="decimal"></div></div>
<div class="row2"><div class="field"><label for="bkr-n">Cast-on or foundation chain</label><input id="bkr-n" type="number" min="4" max="2000" step="1" value="155" inputmode="numeric"></div>
<div class="field"><label for="bkr-m">Stitch multiple (repeat)</label><input id="bkr-m" type="number" min="1" max="60" step="1" value="6" inputmode="numeric"></div></div>
<div class="row2"><div class="field"><label for="bkr-y">Yarn the pattern uses</label><input id="bkr-y" type="number" min="0" step="any" value="2800" inputmode="decimal"></div>
<div class="field"><label for="bkr-u">Counted in</label><select id="bkr-u"><option value="yd">yards</option><option value="m">metres</option><option value="sk">skeins</option></select></div></div>
<div class="field"><label for="bkr-t">I want it to be</label><select id="bkr-t">{bopts}</select></div>
<div class="row2" id="bkr-c" hidden><div class="field"><label for="bkr-tw">Width (in)</label><input id="bkr-tw" type="number" min="4" max="140" step="any" value="60" inputmode="decimal"></div>
<div class="field"><label for="bkr-tl">Length (in)</label><input id="bkr-tl" type="number" min="4" max="140" step="any" value="80" inputmode="decimal"></div></div>
</div><div class="result" aria-live="polite" id="bkr-out"></div></div>
<p class="note" style="margin-top:12px">Stitches per inch come from the pattern's own count and width, so make a swatch if you change the yarn or hook. The yarn is scaled by area: an estimate, so buy a skein or two spare from one dye lot.</p></div>
<div class="narrow prose"><ul><li><strong>Length</strong>: keep working rows (or whole row repeats) until it's long enough, then add the border.</li>
<li><strong>Borders</strong> add a few inches all round, so take them off the size you want before you resize.</li>
<li><strong>Granny squares or C2C</strong>: add whole squares or tiles instead; see the <a href="{href("granny-square-blanket-calculator.html")}">granny square blanket calculator</a> and the <a href="{href("c2c-blanket-calculator.html")}">C2C blanket calculator</a>.</li>
<li><strong>Write it down</strong>: note your new count and rows on the pattern so the next blanket is easy.</li></ul></div></section>'''
    g["BK31_FAQ"] = [
        ("How do I make a blanket pattern bigger?", "Divide the pattern's cast-on or chain by its width to get stitches per inch, multiply by the inches to add, round to a whole stitch multiple and add that many stitches. Work extra rows for length. The resizer on this page does it and scales the yarn."),
        ("How many skeins of 364 yards do I need for a throw blanket?", f"About {g['BK31_THROW364']} skeins of 364-yard worsted yarn for a crocheted 50 × 60 in throw in plain stitches, or {g['BK31_THROW200']} skeins of 200 yards. That's the high end of our estimate, before a border."),
        ("How much more yarn does a bigger blanket need?", "Roughly in line with the area: a blanket twice the area needs about twice the yarn. Going from a 50 × 60 in throw to a 66 × 90 in twin is about twice the area, so about twice the yarn."),
    ]
