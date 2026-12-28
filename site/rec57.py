# 28 Dec 2026 RECOVERY run 57: /bullet-journal-setup-2027 "Bullet journal key: symbols and what they mean" (#key)
# + "How to migrate at the end of the month" (#migrate) + how-we-checked box + 4 FAQs.
# Executed from plan28.py just before the bullet journal SHOP_FOR/page() call; edits the finished `bj` string and extends bj_faq.
# Sources (read 27-28 Dec 2026):
#  bulletjournal.com FAQ "What is rapid logging? Understand rapid logging, bullets and signifiers" (29 Aug 2023):
#    task = dot, done = X, migrated = > (moved forward into the next Monthly Log or a Collection), scheduled = < (moved back into the
#    Future Log), event = O, note = dash, priority = * to the left of a bullet, inspiration = exclamation point, explore = eye; make your own.
#  Stevens Institute of Technology library guide "Bullet journal" (updated 27 May 2026): same task/X/>/</*/! set; at each week or month end
#    look back at what you didn't do and migrate it; "Don't migrate a task if it's not worth your time!"
#  Asian Efficiency "The bullet journal method" (30 Nov 2021): same set with open circle for events; struck-through dot = irrelevant task.
#  My Modern Met "How to keep a brilliant bullet journal": same set, eye for explore; monthly log's facing page for tasks migrated from last month.
# Dates worked out with Python: 1 Feb 2027 is a Monday, 31 Jan 2027 a Sunday.
import datetime as _d57
assert _d57.date(2027, 2, 1).weekday() == 0 and _d57.date(2027, 1, 31).weekday() == 6

def _bj57_sym(kind, x, y, c=_N4):
    if kind == "task":
        return f'<circle cx="{x}" cy="{y}" r="3.2" fill="{c}"/>'
    if kind == "done":
        return f'<path d="M{x-4} {y-4}L{x+4} {y+4}M{x+4} {y-4}L{x-4} {y+4}" stroke="{c}" stroke-width="2" stroke-linecap="round"/>'
    if kind == "mig":
        return f'<path d="M{x-3} {y-5}L{x+4} {y}L{x-3} {y+5}" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "sch":
        return f'<path d="M{x+3} {y-5}L{x-4} {y}L{x+3} {y+5}" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "event":
        return f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{c}" stroke-width="1.8"/>'
    if kind == "note":
        return f'<path d="M{x-4} {y}H{x+4}" stroke="{c}" stroke-width="2" stroke-linecap="round"/>'
    if kind == "prio":
        return _t4(x, y + 5, "*", 16, f=_B4, w="700")
    if kind == "insp":
        return _t4(x, y + 5, "!", 14, f=_B4, w="700")
    return ""

_BJ57_KEY = [("task", "Task (to do)"), ("done", "Done"), ("mig", "Migrated: moved on"), ("sch", "Scheduled: to future log"),
             ("event", "Event"), ("note", "Note"), ("prio", "Priority (left of a bullet)"), ("insp", "Inspiration (idea)")]
_BJ57_LOG = [(None, "task", "Order middle colours for blanket", _N4, False),
             (None, "done", "Wind first two skeins", _N4, False),
             (None, "mig", "Swatch new hook", _S4, False),
             (None, "sch", "Book yarn shop class (March)", _S4, False),
             (None, "event", "Mum's birthday lunch", _N4, False),
             (None, "note", "Low of 2°C: row 1 is navy", _N4, False),
             ("prio", "task", "Pay craft fair booth fee", _N4, False),
             ("insp", "note", "Idea: stripe the cuffs", _N4, False)]

def _bj57_svg():
    s = f'<rect x="0" y="0" width="520" height="300" rx="10" fill="#fffaf0" stroke="{_N4}" stroke-width="2"/><path d="M260 10V290" stroke="#d8cfbb" stroke-width="2"/>'
    for yy in range(18, 300, 14):
        for xx in range(14, 520, 14):
            s += f'<circle cx="{xx}" cy="{yy}" r=".9" fill="#c9c2b2"/>'
    s += _t4(130, 34, "Key", 16, f=_B4, w="700")
    for i, (k, n) in enumerate(_BJ57_KEY):
        y = 60 + i * 28
        s += _bj57_sym(k, 34, y) + _t4(52, y + 4, n, 12, a="start")
    s += _t4(390, 34, "Friday 1 January", 15, w="700")
    for i, (pre, k, t, c, _) in enumerate(_BJ57_LOG):
        y = 60 + i * 28
        if pre:
            s += _bj57_sym(pre, 280, y)
        s += _bj57_sym(k, 294, y, c) + _t4(306, y + 4, t, 11.5, a="start", f=c)
    return ('<svg viewBox="0 0 520 300" role="img" aria-label="A drawn bullet journal key on the left: dot for a task, X for done, right arrow for migrated, '
            'left arrow for scheduled, circle for an event, dash for a note, star for priority and exclamation mark for inspiration. On the right, a daily log '
            'for Friday 1 January 2027 uses each symbol once" style="max-width:600px;width:100%">' + s + '</svg>')

BJ57_KEY = f'''<h2 id="key">Bullet journal key: the symbols and what they mean</h2>
<p><strong>Short answer:</strong> a dot (&bull;) is a task, an X over the dot means done, &gt; means you moved it on, &lt; means you scheduled it for a later month, a circle is an event and a dash is a note. A star in front marks a priority and an exclamation mark marks an idea. Draw your key on the first page so you never have to remember it.</p>
<figure class="sb-fig" style="display:block;text-align:center;margin:16px 0">{_bj57_svg()}<figcaption class="sub">A key page and a first daily log for 2027 using every symbol (our drawing)</figcaption></figure>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Symbol</th><th scope="col">Means</th><th scope="col">How to use it</th></tr></thead><tbody>
<tr><th scope="row">&bull; dot</th><td>Task</td><td>Anything you need to do. Keep it short: "order yarn", not a paragraph</td></tr>
<tr><th scope="row">X over the dot</th><td>Done</td><td>Draw it straight over the dot when you finish, so the list shows what's left at a glance</td></tr>
<tr><th scope="row">&gt; over the dot</th><td>Migrated</td><td>You still want to do it, so you copied it forward into next month's log or a collection</td></tr>
<tr><th scope="row">&lt; over the dot</th><td>Scheduled</td><td>It belongs to a later month, so you copied it into the future log</td></tr>
<tr><th scope="row">&#9675; circle</th><td>Event</td><td>Something with a date: a birthday, an appointment, a class. Write what happened after, if you like</td></tr>
<tr><th scope="row">&ndash; dash</th><td>Note</td><td>Facts, thoughts and things to remember that aren't tasks</td></tr>
<tr><th scope="row">* star (in front)</th><td>Priority</td><td>Goes to the left of a bullet. Use it on two or three things a day at most, or it stops meaning anything</td></tr>
<tr><th scope="row">! (in front)</th><td>Inspiration</td><td>An idea worth coming back to: a project, a gift, a colour scheme</td></tr>
<tr><th scope="row">Eye</th><td>Explore</td><td>Something to look up or find out more about</td></tr>
</tbody></table></div>
<p>The key is yours to change. The method's own guide says you can add signifiers of your own, and some keys show a struck-through dot for a task that no longer matters. Crafters often add a small yarn ball for "making" or a heart for gifts. Add new symbols to the key page as soon as you invent them.</p>'''

BJ57_MIG = f'''<h2 id="migrate">How to migrate at the end of the month</h2>
<p>Migration is the monthly review that keeps a bullet journal useful. At the end of each month you look at every task still showing a plain dot and decide what happens to it. For 2027 it's easy to plan: <strong>31 January is a Sunday and 1 February is a Monday</strong>, so the last weekend of January is a natural time to set up February.</p>
<ol><li><strong>Set up the new month first</strong>: the monthly log for February and its task page.</li>
<li><strong>Go back through January</strong> and find every open dot.</li>
<li><strong>Ask if it's still worth doing.</strong> If not, cross it out and let it go. This is the step that stops a journal filling up with guilt.</li>
<li><strong>Still worth it and needed next month?</strong> Turn the dot into &gt; and copy the task onto February's task page.</li>
<li><strong>Belongs to a later month?</strong> Turn it into &lt; and write it in the future log under that month.</li>
<li><strong>Check the future log</strong> for anything filed under February and copy it into the new monthly log.</li></ol>
<p class="note">A task you migrate three months running is telling you something: break it into a smaller first step, give it a date, or drop it.</p>'''

BJ57_FAQ = [
    ("What do the symbols in a bullet journal mean?", "A dot is a task, an X over it means done, > means migrated to next month or a list, < means scheduled into the future log, a circle is an event and a dash is a note. A star in front marks a priority and ! marks an idea. You can add your own symbols to your key."),
    ("What does the arrow mean in a bullet journal?", "A right arrow (>) over a task means you moved it forward into the next monthly log or a collection. A left arrow (<) means you scheduled it into the future log for a later month."),
    ("How do I migrate tasks in a bullet journal?", "At the end of the month, set up the new monthly log, then go back through the old month's open tasks. Cross out anything no longer worth doing, mark tasks you'll do next month with > and copy them across, and mark tasks for a later month with < and write them in the future log."),
    ("Do I have to use the standard bullet journal key?", "No. The standard symbols are a good start, but the key is yours: add symbols for things you log often, like a heart for gifts or a yarn ball for craft projects, and draw them on your key page so you remember them."),
]

_bj57_anchor = '<h2>2027 bullet journal ideas</h2>'
assert bj.count(_bj57_anchor) == 1
bj = bj.replace(_bj57_anchor, BJ57_KEY + "\n" + BJ57_MIG + "\n" + _bj57_anchor)
_bj57_upd = "Updated 19 December 2026. Also on this page: "
assert _bj57_upd in bj
bj = bj.replace(_bj57_upd, 'Updated 28 December 2026. Also on this page: <a href="#key">the bullet journal key</a>, <a href="#migrate">monthly migration</a>, ')
_bj57_note_start = '<p class="note">Layouts and wording are our own; the calendar is worked out in your browser for 2027.'
assert bj.count(_bj57_note_start) == 1
_i0 = bj.index(_bj57_note_start)
_i1 = bj.index("</p>", _i0) + 4
bj = bj[:_i0] + ('<div class="note" style="margin:6px 0 18px"><strong>How we checked this page:</strong> the core method (key, index, future log, monthly log, rapid logging, migration) '
                 'follows bulletjournal.com\'s own guide to rapid logging, checked against the Stevens Institute of Technology library guide, Asian Efficiency and My Modern Met; '
                 'setup ideas compared with Masha Plans, Cloth and Paper and Bookbinders Design; fixes compared with Archer and Olive and Tiny Ray of Sunshine. '
                 'Every 2027 date and weekday is worked out by code, not typed by hand. Notebook size and dot spacing match common A5 dot grid notebooks (Leuchtturm1917, Archer and Olive). '
                 'Page counts are our own estimates. Layouts, drawings, printables and wording are our own. Last checked 28 December 2026.</div>') + bj[_i1:]
_bj57_pos = next(i for i, (q, _) in enumerate(bj_faq) if q.startswith("What goes in a bullet journal future log"))
bj_faq[_bj57_pos + 1:_bj57_pos + 1] = BJ57_FAQ
assert 'id="key"' in bj and 'id="migrate"' in bj and "Last checked 28 December 2026" in bj
