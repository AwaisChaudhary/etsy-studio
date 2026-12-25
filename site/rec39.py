# 26 Dec 2026 RECOVERY run 39: /temperature-blanket-planner gets a free printable 2027 tracker (app.js tbt-*), 3 FAQs,
# updated date and a "how we checked this page" note. Executed from build.py right after rec24.py.
# Sources (read 19 Dec 2026 for run 24, re-used): The Crochet Crowd "Avoid obscene crochet temperature blankets";
# LoveCrafts "How to make a temperature blanket". SERP 26 Dec 'temperature blanket tracker printable 2027': Ravelry pattern
# listings, an Etsy listing and phone apps, no free tracker built from your own colour key. Calendar maths is ours.
TB24_QUICK = TB24_QUICK.replace("Updated 19 December 2026. Also on this page: ", 'Updated 26 December 2026. Also on this page: <a href="#tracker">printable 2027 tracker</a>, ')
_tbt_months = "".join(f'<option value="{i}">{m} 2027</option>' for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]))
TB39_TRACKER = f'''<h2 id="tracker">Free printable 2027 temperature blanket tracker</h2>
<p>A paper log is the easiest way to keep up: write each day's temperature, colour its box with a pencil that matches the yarn, and you always know which rows are still to make. This tracker uses the colour key you set in the planner above, so the ranges on the sheet match your blanket. Print the whole year on one page, or a page a month with room for the high, the low and notes.</p>
<div class="sheet"><div class="tbt-ctl">
<div class="field"><label for="tbt-lay">Layout</label><select id="tbt-lay"><option value="year">Whole year on one page</option><option value="months">A page a month (12 pages)</option></select></div>
<div class="field"><label for="tbt-start">Start month</label><select id="tbt-start">{_tbt_months}</select></div>
<div class="field"><label for="tbt-cols">Log</label><select id="tbt-cols"><option value="h">One temperature a day</option><option value="hl">High and low</option></select></div>
<div class="field"><label for="tbt-name">Title (optional)</label><input type="text" id="tbt-name" maxlength="60" placeholder="My 2027 temperature blanket"></div></div>
<label class="chk"><input type="checkbox" id="tbt-fill" checked> Fill in and colour any temperatures I pasted into the planner (first line = first day of the start month)</label>
<p class="btns" style="margin-top:12px"><button type="button" class="btn gold sm" id="tbt-print">Print or save as PDF</button></p>
<div class="tbt-wrap"><div class="tbt-paper" id="tbt-out" aria-live="polite"></div></div>
<p class="note" style="margin-top:8px">Greyed boxes are dates that don't exist (like 30 February). Starting later than January? Pick your start month and the sheet runs for 12 months from there, into 2028. Your settings stay in this browser only.</p></div>
<h3>How to use the tracker</h3>
<ol><li><strong>Fill in the key first.</strong> Write the yarn shade name on the line next to each colour, so you never have to look it up again.</li>
<li><strong>Log every day</strong>, at the same time, from the same source: the forecast high in the morning or the recorded high the next day. Mixing the two makes the stripes inconsistent.</li>
<li><strong>Colour the box</strong> when you write the number. A full column of colour is a quick check that a month is ready to crochet.</li>
<li><strong>Tick off the rows</strong> you've made (on the monthly pages), or mark a month's heading when its rows are done. Catching up a week at a time is normal.</li>
<li><strong>Keep it with the yarn.</strong> One sheet in the project bag means the colours, the key and the log stay together.</li></ol>
<p class="note">How we checked this page: blanket lengths against The Crochet Crowd's measured year of worsted single crochet (and the shorter result on a smaller hook); high, low or average, end colours and garter and square layouts against LoveCrafts' temperature blanket guide; colour counts, yarn and lengths marked as estimates are our own maths, shown in the tables. The 2027 calendar (starts on a Friday, 365 days) is worked out in the page. Last checked 26 December 2026.</p>'''
TB24_FAQ = list(TB24_FAQ) + [
    ("Is there a free printable temperature blanket tracker for 2027?", "Yes. The tracker on this page prints the whole year on one sheet (12 months by 31 days) or a page a month, with your own colour key and ranges from the planner. Choose a start month if you don't begin in January."),
    ("How do I keep track of temperatures for a temperature blanket?", "Write down one number a day from the same source, such as the daily high from your weather app or a weather history site, and colour it in to match your yarn. If you miss days, look them up later in the weather history."),
    ("Can I paste my temperatures into the tracker?", "Yes. Paste them into the planner's 'Paste real temperatures' box, one day per line, and tick 'Fill in and colour' on the tracker. The sheet shows each number in its colour, ready to crochet from."),
]
