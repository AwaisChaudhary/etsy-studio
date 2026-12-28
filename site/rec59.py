# 28 Dec 2026 RECOVERY run 59: /2027-calendar-printable gets Scotland, Northern Ireland and Australia holiday options in the maker
# (CAL_JS modes "sc", "ni", "au" in crafts.py) plus a UK nations comparison table, an Australia national + by-state table,
# a "how we checked" box and 4 FAQs. Executed from build.py right after rec32.py.
# Sources (read 28 Dec 2026): gov.scot "Bank holidays" (2027 dates added 14 Dec 2026) and mygov.scot "Scotland bank holidays"
# (Mon 4 Jan = 2 January substitute; 27/28 Dec substitutes); Privy Council proclamations of 8 July 2026 (Scotland: 4 Jan, 31 May 2027;
# England, Wales and NI: 1 Jan, 3 May, 28 Dec 2027, NI 12 Jul 2027); nibusinessinfo.co.uk "Bank and public holidays in Northern Ireland";
# Fair Work Ombudsman "2027 public holidays" (Australia, by state) cross-checked with officeholidays.com Australia 2027
# (national dates agree; regional days where they disagree are left out).

_Y, _N = "&#10003;", '<span class="sub">no</span>'
_UKROWS = [
    ("Fri 1 Jan", "New Year's Day", _Y, _Y, _Y),
    ("Mon 4 Jan", "2 January (substitute day)", _N, _Y, _N),
    ("Wed 17 Mar", "St Patrick's Day", _N, _N, _Y),
    ("Fri 26 Mar", "Good Friday", _Y, _Y, _Y),
    ("Mon 29 Mar", "Easter Monday", _Y, _N, _Y),
    ("Mon 3 May", "Early May bank holiday", _Y, _Y, _Y),
    ("Mon 31 May", "Spring bank holiday", _Y, _Y, _Y),
    ("Mon 12 Jul", "Battle of the Boyne (Orangemen's Day)", _N, _N, _Y),
    ("Mon 2 Aug", "Summer bank holiday (Scotland)", _N, _Y, _N),
    ("Mon 30 Aug", "Summer bank holiday", _Y, _N, _Y),
    ("Tue 30 Nov", "St Andrew's Day", _N, _Y, _N),
    ("Mon 27 Dec", "Christmas Day (substitute day)", _Y, _Y, _Y),
    ("Tue 28 Dec", "Boxing Day (substitute day)", _Y, _Y, _Y),
]
_UKT = ('<div class="tbl-wrap"><table><thead><tr><th scope="col">Date (2027)</th><th scope="col">Bank holiday</th>'
        '<th scope="col">England and Wales</th><th scope="col">Scotland</th><th scope="col">Northern Ireland</th></tr></thead><tbody>'
        + "".join(f"<tr><td><strong>{d}</strong></td><td>{n}</td><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for d, n, a, b, c in _UKROWS)
        + '</tbody></table></div>')

CL59_SCNI = f'''<h2 id="scotland-ni">2027 bank holidays in Scotland and Northern Ireland</h2>
<p><strong>Short answer:</strong> Scotland has <strong>9</strong> bank holidays in 2027 and Northern Ireland has <strong>10</strong>, against 8 in England and Wales. Scotland adds <strong>Monday 4 January</strong> (2 January falls on a Saturday) and <strong>St Andrew's Day, Tuesday 30 November</strong>, has its summer bank holiday on <strong>2 August</strong> and has no Easter Monday. Northern Ireland adds <strong>St Patrick's Day (Wednesday 17 March)</strong> and <strong>Monday 12 July</strong>.</p>
<p>Pick <strong>Scotland bank holidays</strong> or <strong>Northern Ireland bank holidays</strong> in the maker above to mark the right days on your printout. Here is how the four nations compare, day by day:</p>
{_UKT}
<p class="note">Bank holidays are the days banks close; many employers follow them, but your contract decides whether you get the day off. In Scotland some towns keep their own local holidays as well (for example spring and autumn Mondays), so check with your council if you plan a market stall or class.</p>'''

_AUNAT = [("Fri 1 Jan", "New Year's Day"), ("Tue 26 Jan", "Australia Day"), ("Fri 26 Mar", "Good Friday"), ("Mon 29 Mar", "Easter Monday"),
          ("Sun 25 Apr", "Anzac Day (Monday 26 April is also a day off in ACT, NSW, NT, Queensland and WA)"),
          ("Sat 25 Dec", "Christmas Day"), ("Sun 26 Dec", "Boxing Day (Proclamation Day in SA)"),
          ("Mon 27 Dec", "Extra public holiday for Christmas Day"), ("Tue 28 Dec", "Extra public holiday for Boxing Day")]
_AUST = [("Labour Day", "Mon 1 Mar (WA); Mon 8 Mar (Vic; Eight Hours Day in Tas); Mon 3 May (Qld; May Day in NT); Mon 4 Oct (NSW, ACT, SA)"),
         ("King's Birthday", "Mon 14 Jun in most states and territories; Mon 27 Sep in WA; Mon 4 Oct in Queensland"),
         ("Easter Saturday and Sunday", "27 and 28 Mar in ACT, NSW, NT, Qld, SA and Vic (WA has Easter Sunday; Tasmania neither)"),
         ("Canberra Day / Adelaide Cup", "Mon 8 Mar (ACT / SA)"),
         ("Western Australia Day", "Mon 7 Jun (WA)"),
         ("Melbourne Cup", "Tue 2 Nov (metro Melbourne; some regional Victoria swaps it for a local day)")]

CL59_AU = f'''<h2 id="australia">2027 public holidays in Australia</h2>
<p><strong>Short answer:</strong> every state and territory has <strong>New Year's Day (Fri 1 Jan)</strong>, <strong>Australia Day (Tue 26 Jan)</strong>, <strong>Good Friday (26 Mar)</strong>, <strong>Easter Monday (29 Mar)</strong> and <strong>Anzac Day (Sun 25 Apr)</strong>. Christmas and Boxing Day fall on a weekend, so <strong>Monday 27 and Tuesday 28 December</strong> are extra days off. Labour Day and the King's Birthday move from state to state.</p>
<p>Choose <strong>Australia public holidays (national)</strong> in the maker to mark the national days plus the King's Birthday on 14 June, which most states use. Add your own state's Labour Day with a pen, or use the table below.</p>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Date (2027)</th><th scope="col">Holiday (all states and territories)</th></tr></thead><tbody>{"".join(f"<tr><td><strong>{d}</strong></td><td>{n}</td></tr>" for d, n in _AUNAT)}</tbody></table></div>
<h3>Days that change by state</h3>
<div class="tbl-wrap"><table><thead><tr><th scope="col">Holiday</th><th scope="col">2027 date and where</th></tr></thead><tbody>{"".join(f"<tr><td><strong>{a}</strong></td><td>{b}</td></tr>" for a, b in _AUST)}</tbody></table></div>
<p class="note">Australia's seasons are flipped, so a 2027 calendar there runs from summer holidays in January to the next summer in December. Plan cool-weather makes like beanies and blankets for March to May, before winter sets in.</p>
<div class="callout"><strong>How we checked this page</strong><br>Every date is worked out by our own code from the holiday rules, then compared with official lists read on 28 December 2026: the US Office of Personnel Management federal holiday rules, GOV.UK and the Privy Council proclamations of 8 July 2026 (England, Wales, Scotland and Northern Ireland), gov.scot and mygov.scot (Scotland), nibusinessinfo.co.uk (Northern Ireland), the Fair Work Ombudsman's 2027 list (Australia) and the Canada Labour Code via Employment Hero. Where two sources disagreed on a small regional day, we left it out rather than guess. Tables and calendar designs are ours. Spotted a wrong date? Tell us via the <a href="{href("about.html")}">About page</a>.</div>'''

CL59_FAQ = [
    ("Is 4 January 2027 a bank holiday in Scotland?", "Yes. 2 January is a bank holiday in Scotland, and in 2027 it falls on a Saturday, so Monday 4 January 2027 is the substitute day. It isn't a bank holiday in England, Wales or Northern Ireland."),
    ("How many bank holidays are there in 2027 in the UK?", "England and Wales have 8, Scotland 9 and Northern Ireland 10. Scotland adds 4 January and St Andrew's Day but has no Easter Monday; Northern Ireland adds St Patrick's Day and 12 July."),
    ("Is Anzac Day 2027 on a Sunday?", "Yes, Anzac Day is Sunday 25 April 2027. ACT, New South Wales, the Northern Territory, Queensland and Western Australia also give Monday 26 April off; South Australia, Tasmania and Victoria don't."),
    ("When is the King's Birthday holiday in 2027 in Australia?", "Monday 14 June 2027 in most states and territories. Western Australia has it on Monday 27 September and Queensland on Monday 4 October."),
]

CL23_QUICK = CL23_QUICK.replace("Updated 25 December 2026.", "Updated 28 December 2026.").replace('<a href="#canada">Canada holidays</a> and', '<a href="#scotland-ni">Scotland and Northern Ireland</a>, <a href="#canada">Canada holidays</a>, <a href="#australia">Australia holidays</a> and')
