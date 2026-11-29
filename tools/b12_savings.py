"""Savings Challenge Printable Bundle (batch 12, lane b): 26 pages, US Letter + A4.
100 Envelope ($5,050), $10k / $5k / $1k / $500 colour-in challenges (amounts verified to add up), 52-week + reverse, 365-day penny,
biweekly paycheck, emergency fund thermometer, goal jar, vacation + holiday funds, sinking funds (trackers + log), no-spend month and
year, cash envelope budget, deposit log, 2 DIY blank challenges, debt-free colour-in, and 8 A6 cash-binder cards (4 per page).
All artwork drawn here (SVG/CSS)."""
import random, sys
sys.path.insert(0, ".")
from render import render

INK, SAGE, DSAGE, BLUSH, CREAM, GOLD, MUTE = "#2f3a35", "#7f9f89", "#4f6f5b", "#e8b4a2", "#fbf7f0", "#c9a24a", "#8b948f"
CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Poppins, "Liberation Sans", sans-serif; color: #2f3a35; }
.page { width: var(--pw); height: var(--ph); position: relative; overflow: hidden; page-break-after: always; background: #fbf7f0; contain: strict; }
.serif { font-family: Lora, serif; }
.h { position: absolute; left: 0.6in; right: 0.6in; top: 0.5in; text-align: center; }
.h .k { font-size: 8pt; letter-spacing: .32em; color: #4f6f5b; font-weight: 600; }
.h .t { font-family: Lora, serif; font-style: italic; font-weight: 700; font-size: 30pt; line-height: 1.05; margin-top: 4pt; }
.h .s { font-size: 9.5pt; color: #6b746f; margin-top: 4pt; }
.box { position: absolute; left: 0.6in; right: 0.6in; }
.row { display: flex; gap: 0.16in; }
.fld { flex: 1; font-size: 8.5pt; color: #4f6f5b; font-weight: 600; letter-spacing: .06em; border-bottom: 1.2px solid #2f3a35; padding-bottom: 14pt; }
.cell { border-radius: 50%; border: 1.4px solid #7f9f89; display: flex; align-items: center; justify-content: center; font-weight: 600; color: #2f3a35; background: #fff; }
.foot { position: absolute; bottom: 0.22in; left: 0; right: 0; text-align: center; font-size: 6.5pt; color: #a7aea9; letter-spacing: .16em; }
table { border-collapse: collapse; width: 100%; }
td, th { border: 1px solid #c9d6cc; font-size: 8.5pt; padding: 0 5pt; height: 0.27in; text-align: left; }
th { background: #e6eee8; color: #4f6f5b; font-size: 7.5pt; letter-spacing: .08em; }
.chk { width: 10pt; height: 10pt; border: 1.3px solid #7f9f89; border-radius: 3px; display: inline-block; }
.cut { outline: 1px dashed rgba(0,0,0,.35); outline-offset: 0; }
svg { display: block; }
"""

def sprig(x, y, s=1, rot=0, col=SAGE):
    leaves = "".join(f'<ellipse cx="{8 + i * 14}" cy="{-7 if i % 2 else 7}" rx="9" ry="4.5" fill="{col}" transform="rotate({-30 if i % 2 else 30} {8 + i * 14} {-7 if i % 2 else 7})"/>' for i in range(5))
    return (f'<svg style="position:absolute;left:{x}in;top:{y}in;width:{1.1 * s}in;height:{0.4 * s}in;transform:rotate({rot}deg)" viewBox="-4 -16 86 32">'
            f'<path d="M0 0 Q40 -4 80 0" stroke="{DSAGE}" stroke-width="1.6" fill="none"/>{leaves}</svg>')

def head(k, t, s=""):
    return f'<div class="h"><div class="k">{k}</div><div class="t">{t}</div>{f"<div class=s>{s}</div>" if s else ""}</div>'

def foot(t="SAVINGS CHALLENGE BUNDLE"):
    return f'<div class="foot">PURL &amp; PAPER · {t} · COLOUR ONE IN EVERY TIME YOU SAVE</div>'

def fields(*names, top=1.55):
    return f'<div class="box row" style="top:{top}in">' + "".join(f'<div class="fld">{n}</div>' for n in names) + "</div>"

def page(body, bg=CREAM):
    return f'<div class="page" style="background:{bg}">{body}</div>'

def amounts(spec, seed):
    a = [v for n, v in spec for _ in range(n)]
    random.Random(seed).shuffle(a)
    return a

def fmt(v):
    return f"${v:,.0f}" if float(v).is_integer() else f"${v:,.2f}"

def grid(vals, cols, top, size, fs, bottom=None, gap=0.07, blank=False, cents=False, rgap=None):
    cells = "".join(f'<div class="cell" style="width:{size}in;height:{size}in;font-size:{fs}pt">{"" if blank else (f"{v}¢" if cents else (fmt(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0 and not str(v).isdigit() else v))}</div>' for v in vals)
    return f'<div class="box" style="top:{top}in;display:grid;grid-template-columns:repeat({cols},{size}in);gap:{rgap or gap}in {gap}in;justify-content:center">{cells}</div>'

def challenge(total_label, title, vals, cols, size, fs, sub, money=True, seedtxt="", rgap=None):
    shown = [fmt(v) if money else str(v) for v in vals]
    body = head("SAVINGS CHALLENGE", title, sub) + fields("GOAL", "START DATE", "SAVED SO FAR") + \
        grid(shown, cols, 2.25, size, fs, rgap=rgap) + \
        f'<div class="box" style="bottom:0.5in;text-align:center;font-size:9pt;color:{MUTE}">{len(vals)} spaces · total <b style="color:{INK}">{total_label}</b> · colour in any space, in any order</div>' + foot()
    return page(body)

def cover():
    chips = ["100 Envelope", "$10K", "52 Week", "Sinking funds", "No spend", "A6 binder cards"]
    fill = {3, 7, 8, 12, 15, 21, 22, 26, 30, 31, 34, 38, 41, 44, 45, 47}
    cols = [SAGE, BLUSH, GOLD, DSAGE]
    mini = "".join(f'<div class="cell" style="width:0.5in;height:0.5in;font-size:7pt;{f"background:{cols[i % 4]};border-color:{cols[i % 4]};color:#fff" if i in fill else ""}">${i + 1}</div>' for i in range(50))
    coins = (f'<div style="position:absolute;left:1.35in;top:5.0in;width:5.8in;padding:0.22in;background:#fff;border-radius:12px;box-shadow:0 6px 18px rgba(47,58,53,.14);transform:rotate(-2deg)">'
             f'<div class="serif" style="font-style:italic;font-weight:700;font-size:14pt;text-align:center;margin-bottom:8pt">100 Envelope Challenge</div>'
             f'<div style="display:grid;grid-template-columns:repeat(10,0.5in);gap:0.06in;justify-content:center">{mini}</div>'
             f'<div style="text-align:right;font-size:8pt;color:{DSAGE};margin-top:8pt;font-weight:600">saved so far: $440</div></div>')
    return page(f'{sprig(0.7, 0.7, 1.6, -10)}{sprig(6.1, 0.75, 1.6, 190)}'
                f'<div class="box" style="top:1.6in;text-align:center"><div style="font-size:9pt;letter-spacing:.38em;color:{DSAGE};font-weight:600">PRINTABLE · COLOUR-IN · 26 PAGES</div>'
                f'<div class="serif" style="font-size:52pt;font-style:italic;font-weight:700;line-height:1;margin-top:12pt">Savings<br>Challenges</div>'
                f'<div style="font-size:12pt;color:#6b746f;margin-top:12pt">Save a little, colour a little, watch it add up.</div>'
                f'<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6pt;margin-top:18pt">' +
                "".join(f'<span style="border:1.3px solid {SAGE};border-radius:20px;padding:3pt 10pt;font-size:9pt;color:{DSAGE}">{c}</span>' for c in chips) +
                f'</div></div>{coins}<div class="box" style="bottom:0.9in;text-align:center;font-size:9pt;color:{MUTE}">Print at 100% / actual size. US Letter and A4 included.</div>{foot()}')

def guide():
    rows = [("100 Envelope Challenge", "$5,050", "100 deposits of $1-$100", "3"), ("$10,000 Challenge", "$10,000", "100 deposits of $50-$150", "4"),
            ("$5,000 Challenge", "$5,000", "100 deposits of $10-$90", "5"), ("$1,000 Challenge", "$1,000", "50 deposits of $5-$40", "6"),
            ("$500 Challenge", "$500", "50 deposits of $5-$15", "7"), ("52 Week Challenge", "$1,378", "$1 more each week", "8"),
            ("52 Week Reverse", "$1,378", "start big, finish small", "9"), ("365 Day Penny Challenge", "$667.95", "1¢ to $3.65 a day", "10"),
            ("Biweekly Paycheck", "you choose", "26 paydays", "11"), ("DIY challenges", "you choose", "100 or 50 blank spaces", "22-23")]
    trs = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>p. {d}</td></tr>" for a, b, c, d in rows)
    tips = ["Pick ONE challenge to start. Small and finished beats big and abandoned.", "Every time you save, colour in a space (any space, any order). Match it to what you can spare that day.",
            "Keep cash in envelopes or a binder, or move it to a savings account and colour in the amount you moved.", "Use the trackers (emergency fund, goal jar, vacation, holiday, sinking funds) for the things you are saving FOR.",
            "Pages 24-25 are cash-binder cards: true A6 in the A4 file, 4.1 x 5.3 in in the Letter file. Cut on the dashed lines and hole-punch."]
    return page(head("START HERE", "Choose your challenge", "Totals checked: every colour-in grid adds up exactly to its goal")
                + f'<div class="box" style="top:1.7in"><table><tr><th>CHALLENGE</th><th>TOTAL</th><th>HOW</th><th>PAGE</th></tr>{trs}</table></div>'
                + f'<div class="box" style="top:5.45in;font-size:9.5pt;line-height:1.55"><div class="serif" style="font-size:15pt;font-style:italic;font-weight:700;margin-bottom:6pt">How to use</div>'
                + "".join(f'<div style="display:flex;gap:8pt;margin-bottom:5pt"><span style="color:{SAGE};font-weight:700">{i + 1}</span><span>{t}</span></div>' for i, t in enumerate(tips))
                + f'</div>{sprig(5.9, 9.6, 1.4, 190)}{foot()}')

def weeks_table(title, sub, rev=False):
    def half(a, b):
        tr = ""
        for w in range(a, b + 1):
            dep = 53 - w if rev else w
            tot = sum((53 - x if rev else x) for x in range(1, w + 1))
            tr += f'<tr><td>{w}</td><td></td><td>${dep}</td><td>${tot:,}</td><td><span class="chk"></span></td></tr>'
        return f'<table><tr><th>WEEK</th><th>DATE</th><th>SAVE</th><th>TOTAL</th><th>✓</th></tr>{tr}</table>'
    return page(head("52 WEEK MONEY CHALLENGE", title, sub) + f'<div class="box" style="top:1.6in;display:flex;gap:0.25in">{half(1, 26)}{half(27, 52)}</div>'
                + f'<style>.page td{{height:0.255in}}</style>' + foot())

def penny():
    cells = "".join(f'<div style="height:0.3in;border:1px solid #c9d6cc;background:#fff;font-size:6.5pt;display:flex;align-items:center;justify-content:center;color:{INK}">{i}¢</div>' for i in range(1, 366))
    return page(head("365 DAY CHALLENGE", "365 Day Penny Challenge", "Save the number of cents in the box, any box, once a day. Total $667.95")
                + f'<div class="box" style="top:1.55in;display:grid;grid-template-columns:repeat(15,1fr);gap:0.03in">{cells}</div>' + foot())

def paycheck():
    tr = "".join(f'<tr><td>{i}</td><td></td><td></td><td></td><td></td><td><span class="chk"></span></td></tr>' for i in range(1, 27))
    return page(head("26 PAYDAYS", "Biweekly Paycheck Challenge", "Save a set amount (or a %) from every paycheck for a year") + fields("SAVE PER PAYCHECK", "GOAL", "START DATE")
                + f'<div class="box" style="top:2.2in"><table><tr><th>#</th><th>PAYDAY</th><th>PAYCHECK</th><th>SAVED</th><th>RUNNING TOTAL</th><th>✓</th></tr>{tr}</table></div>' + foot())

def thermometer():
    segs = "".join(f'<div style="height:0.3in;border-bottom:1px solid #c9d6cc;display:flex;align-items:center;justify-content:flex-end;padding-right:6pt;font-size:7pt;color:{MUTE}">{100 - i * 5}%</div>' for i in range(20))
    lines = "".join(f'<div style="height:0.3in;border-bottom:1px solid #c9d6cc;font-size:7.5pt;color:{MUTE};display:flex;align-items:flex-end">$______</div>' for i in range(20))
    return page(head("EMERGENCY FUND", "Emergency Fund Tracker", "Aim for 3-6 months of essential costs. Colour up as you save.") + fields("GOAL", "MONTHLY ESSENTIALS", "TARGET DATE")
                + f'<div style="position:absolute;left:2.7in;top:2.3in;width:1.1in;height:6.05in;border:2.5px solid {DSAGE};border-radius:0.55in 0.55in 0 0;border-bottom:none;background:#fff">{segs}</div>'
                + f'<div style="position:absolute;left:2.52in;top:8.15in;width:1.46in;height:1.46in;border-radius:50%;border:2.5px solid {DSAGE};background:{BLUSH}"></div>'
                + f'<div style="position:absolute;left:4.2in;top:2.3in;width:1.6in">{lines}</div>' + foot())

def jar():
    import math
    coins = ""
    k = 0
    for r in range(10):
        for c in range(5):
            x = 2.22 + c * 0.76 + (0.38 if r % 2 else 0)
            y = 4.2 + r * 0.52
            coins += f'<div class="cell" style="position:absolute;left:{x}in;top:{y}in;width:0.62in;height:0.62in;font-size:6pt;color:{MUTE}">$____</div>'
    return page(head("SAVINGS GOAL", "Fill the Jar", "Write an amount in each coin, then colour it in when it's saved") + fields("SAVING FOR", "GOAL", "BY")
                + f'<svg style="position:absolute;left:1.85in;top:2.25in;width:4.8in;height:7.4in" viewBox="0 0 480 740"><rect x="120" y="0" width="240" height="44" rx="10" fill="{SAGE}"/>'
                f'<path d="M150 44 L150 80 Q30 110 30 220 L30 690 Q30 730 70 730 L410 730 Q450 730 450 690 L450 220 Q450 110 330 80 L330 44" fill="#ffffff" stroke="{DSAGE}" stroke-width="5"/>'
                f'<path d="M60 200 Q60 150 120 130" stroke="{BLUSH}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/></svg>{coins}' + foot())

def vacation():
    stamps = "".join(f'<div style="border:1.5px dashed {SAGE};border-radius:6px;height:0.62in;background:#fff;font-size:6.5pt;color:{MUTE};display:flex;align-items:flex-end;justify-content:center;padding-bottom:3pt">$_____</div>' for _ in range(30))
    plane = (f'<svg style="position:absolute;left:0.55in;top:0.4in;width:0.85in" viewBox="0 0 120 80"><path d="M10 50 L100 20 Q114 16 112 28 L30 62 Z" fill="{SAGE}"/><path d="M50 38 L40 10 L52 8 L72 31Z M34 56 L26 74 L36 74 L50 52Z" fill="{DSAGE}"/>'
             f'<path d="M4 64 Q30 70 50 60" stroke="{BLUSH}" stroke-width="3" fill="none" stroke-dasharray="4 5"/></svg>')
    return page(head("TRAVEL FUND", "Vacation Savings Tracker", "Each stamp is a deposit toward your trip") + plane + fields("DESTINATION", "GOAL", "TRIP DATE")
                + f'<div class="box" style="top:2.25in;display:grid;grid-template-columns:repeat(6,1fr);gap:0.12in">{stamps}</div>'
                + f'<div class="box" style="top:6.7in"><div class="serif" style="font-size:14pt;font-style:italic;font-weight:700">Trip budget</div><table style="margin-top:5pt">'
                + "".join(f'<tr><td style="width:45%">{x}</td><td>$</td></tr>' for x in ["Travel / flights", "Stay", "Food", "Activities", "Spending money", "Extras", "TOTAL"]) + "</table></div>" + foot())

def holiday():
    baubles = ""
    pos = [(r, c) for r in range(6) for c in range(r + 1)]
    for r, c in pos[:21]:
        x = 4.25 - r * 0.42 + c * 0.84 - 0.27
        y = 2.6 + r * 0.95
        col = [BLUSH, SAGE, GOLD][(r + c) % 3]
        baubles += f'<div class="cell" style="position:absolute;left:{x}in;top:{y}in;width:0.56in;height:0.56in;border:2px solid {col};font-size:5.5pt;color:{MUTE}">$___</div>'
    tree = (f'<svg style="position:absolute;left:1.4in;top:2.0in;width:5.7in;height:6.9in" viewBox="0 0 570 690"><path d="M285 20 L560 610 L10 610 Z" fill="#e6eee8" stroke="{DSAGE}" stroke-width="4"/>'
            f'<rect x="250" y="610" width="70" height="60" fill="{BLUSH}"/><path d="M285 0 l10 24 h26 l-21 15 8 25 -23 -15 -23 15 8 -25 -21 -15 h26z" fill="{GOLD}"/></svg>')
    return page(head("HOLIDAY FUND", "Christmas Savings Tracker", "Save through the year so December is paid for") + fields("GOAL", "SAVE PER MONTH", "SAVED") + tree + baubles
                + f'<div class="box" style="bottom:0.55in;text-align:center;font-size:8.5pt;color:{MUTE}">21 baubles: write an amount in each, colour it in when it\'s saved</div>' + foot())

def sinking():
    def one():
        dots = "".join(f'<div class="cell" style="width:0.28in;height:0.28in;font-size:5pt"></div>' for _ in range(20))
        return (f'<div style="border:1.4px solid {SAGE};border-radius:10px;padding:0.12in;background:#fff">'
                f'<div style="display:flex;gap:8pt;font-size:7.5pt;font-weight:600;color:{DSAGE}"><span style="flex:2;border-bottom:1px solid {INK};padding-bottom:9pt">FUND</span><span style="flex:1;border-bottom:1px solid {INK}">GOAL</span><span style="flex:1;border-bottom:1px solid {INK}">DUE</span></div>'
                f'<div style="font-size:7pt;color:{MUTE};margin:6pt 0 4pt">Each dot = 5% of your goal</div><div style="display:grid;grid-template-columns:repeat(10,0.28in);gap:0.05in">{dots}</div></div>')
    return page(head("SINKING FUNDS", "Sinking Funds Tracker", "Car repairs, gifts, school, insurance: save for known costs before they arrive")
                + f'<div class="box" style="top:1.6in;display:grid;grid-template-columns:1fr 1fr;gap:0.2in">{"".join(one() for _ in range(8))}</div>' + foot())

def sinking_log():
    tr = "".join("<tr>" + "<td></td>" * 7 + "</tr>" for _ in range(25))
    return page(head("SINKING FUNDS", "Sinking Funds Log", "Write your fund names across the top, then log every deposit")
                + f'<div class="box" style="top:1.55in"><table><tr><th style="width:15%">DATE</th>' + "".join(f"<th>FUND {i}</th>" for i in range(1, 7)) + f"</tr>{tr}"
                + '<tr><td><b>TOTAL</b></td>' + "<td></td>" * 6 + "</tr></table></div>" + foot())

def nospend_month():
    cells = "".join(f'<div style="border:1.3px solid {SAGE};border-radius:8px;height:0.95in;background:#fff;padding:4pt;font-size:8pt;color:{DSAGE};font-weight:600">{i}</div>' for i in range(1, 32))
    return page(head("NO SPEND CHALLENGE", "No Spend Month", "Colour a day with no unplanned spending. Plan bills and groceries in advance.") + fields("MONTH", "MY RULES", "MONEY SAVED")
                + f'<div class="box" style="top:2.2in;display:grid;grid-template-columns:repeat(7,1fr);gap:0.08in">{cells}</div>'
                + f'<div class="box" style="top:7.95in;display:flex;gap:0.2in;font-size:8.5pt"><div style="flex:1;border:1.3px solid {SAGE};border-radius:8px;padding:6pt;height:1.6in;background:#fff"><b style="color:{DSAGE}">ALLOWED</b> (bills, groceries...)</div>'
                f'<div style="flex:1;border:1.3px solid {BLUSH};border-radius:8px;padding:6pt;height:1.6in;background:#fff"><b style="color:#b86f5a">NOT ALLOWED</b> (takeaway, impulse buys...)</div></div>' + foot())

def nospend_year():
    mn = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    rows = "".join(f'<div style="display:flex;align-items:center;gap:0.025in;margin-bottom:0.17in"><span style="width:0.36in;font-size:7.5pt;font-weight:700;color:{DSAGE}">{m}</span>'
                   + "".join(f'<span style="width:0.2in;height:0.2in;border:1px solid #b9cbbe;border-radius:50%;background:#fff;font-size:4.6pt;display:flex;align-items:center;justify-content:center;color:{MUTE}">{d}</span>' for d in range(1, 32)) + '</div>' for m in mn)
    return page(head("NO SPEND CHALLENGE", "No Spend Year", "One dot for every no-spend day. Count them up each month.") + f'<div class="box" style="top:1.75in">{rows}</div>'
                + f'<div class="box" style="top:6.75in"><table><tr>' + "".join(f"<th>{m}</th>" for m in mn) + "</tr><tr>" + "<td style='height:0.45in'></td>" * 12 + "</tr></table>"
                + f'<div style="font-size:8.5pt;color:{MUTE};margin-top:6pt">No-spend days each month</div><div style="display:flex;gap:0.2in;margin-top:0.25in">'
                + "".join(f'<div class="fld">{x}</div>' for x in ["TOTAL NO-SPEND DAYS", "MONEY SAVED", "MY REWARD"]) + '</div></div>' + foot())

def envelopes():
    def env():
        return (f'<div style="border:1.4px solid {SAGE};border-radius:8px;background:#fff;overflow:hidden"><div style="background:#e6eee8;padding:4pt 6pt;font-size:7.5pt;font-weight:700;color:{DSAGE};display:flex;justify-content:space-between"><span>ENVELOPE ________</span><span>BUDGET $____</span></div>'
                + "".join(f'<div style="height:0.22in;border-top:1px solid #e3e9e4;font-size:6pt;color:{MUTE};padding:0 6pt;display:flex;align-items:center;justify-content:space-between"><span>date / item</span><span>$</span></div>' for _ in range(8))
                + f'<div style="padding:3pt 6pt;font-size:7pt;font-weight:700;border-top:1.2px solid {SAGE}">LEFT $______</div></div>')
    return page(head("CASH STUFFING", "Cash Envelope Budget", "One box per envelope: budget at the top, log what you spend, see what's left") + fields("MONTH", "INCOME", "TOTAL STUFFED")
                + f'<div class="box" style="top:2.15in;display:grid;grid-template-columns:1fr 1fr 1fr;gap:0.14in">{"".join(env() for _ in range(9))}</div>' + foot())

def deposit_log():
    tr = "".join("<tr>" + "<td></td>" * 5 + "</tr>" for _ in range(28))
    return '<style>.dl td{height:0.3in}</style>' + page(head("SAVINGS LOG", "Deposit Log", "Every deposit, every challenge, all in one place")
                + f'<div class="box dl" style="top:1.5in"><table><tr><th>DATE</th><th>CHALLENGE / FUND</th><th>DEPOSIT</th><th>RUNNING TOTAL</th><th>NOTES</th></tr>{tr}</table></div>' + foot())

def diy(n, cols, size):
    return page(head("DIY CHALLENGE", f"Make Your Own: {n} Spaces", "Choose a goal, write an amount in every space, colour in as you save") + fields("GOAL", "SAVING FOR", "START DATE")
                + grid([""] * n, cols, 2.25, size, 7, blank=True, rgap=0.55 if n == 50 else None) + foot())

def debt():
    vals = [""] * 100
    return page(head("DEBT FREE", "Debt Payoff Colour-In", "Each block is 1% of your debt. Write the amount, colour as you pay.") + fields("DEBT", "BALANCE", "1 BLOCK =")
                + f'<div class="box" style="top:2.2in;display:grid;grid-template-columns:repeat(10,0.6in);gap:0.06in;justify-content:center">'
                + "".join(f'<div style="width:0.6in;height:0.6in;border:1.4px solid {BLUSH};border-radius:6px;background:#fff;font-size:6pt;color:{MUTE};display:flex;align-items:flex-end;justify-content:center;padding-bottom:2pt">{i}%</div>' for i in range(1, 101))
                + f'</div><div class="box" style="bottom:0.55in;text-align:center;font-family:Lora;font-style:italic;font-size:14pt;color:{DSAGE}">debt free on ____ / ____ / ________</div>' + foot())

def a6card(title, total, vals, cols, size, fs, blank=False):
    cells = "".join(f'<div class="cell" style="width:{size}in;height:{size}in;font-size:{fs}pt;border-width:1.1px">{"" if blank else v}</div>' for v in vals)
    return (f'<div class="cut" style="background:#fff;position:relative;padding:0.18in 0.16in;display:flex;flex-direction:column;align-items:center">'
            f'<div style="font-size:5.5pt;letter-spacing:.25em;color:{DSAGE};font-weight:600">A6 BINDER CARD</div><div class="serif" style="font-style:italic;font-weight:700;font-size:13pt;text-align:center;line-height:1.1">{title}</div>'
            f'<div style="font-size:6.5pt;color:{MUTE};margin:2pt 0 6pt">{total}</div><div style="display:grid;grid-template-columns:repeat({cols},{size}in);gap:0.045in">{cells}</div>'
            f'<div style="position:absolute;left:0.08in;top:45%;display:flex;flex-direction:column;gap:0.9in">' + "".join(f'<span style="width:0.12in;height:0.12in;border-radius:50%;border:1px solid #ccc"></span>' for _ in range(2)) + '</div></div>')

SIZE = "letter"
def a6_page(cards):
    if SIZE == "a4":
        return page(f'<div style="position:absolute;inset:0;display:grid;grid-template-columns:105mm 105mm;grid-template-rows:148mm 148mm">{"".join(cards)}</div>', bg="#ffffff")
    return page(f'<div style="position:absolute;left:0.2in;right:0.2in;top:0.1in;text-align:center;font-size:6.5pt;letter-spacing:.2em;color:{MUTE}">BINDER CARDS 4.1 x 5.3 IN (FIT A6 CASH BINDERS) · TRUE A6 SIZE IS IN THE A4 FILE · CUT ON THE DASHED LINES</div>'
                f'<div style="position:absolute;left:0.15in;top:0.3in;display:grid;grid-template-columns:4.1in 4.1in;grid-template-rows:5.3in 5.3in">{"".join(cards)}</div>', bg="#ffffff")

SPEC = {"10k": [(20, 50), (20, 75), (20, 100), (20, 125), (20, 150)], "5k": [(20, 10), (20, 25), (20, 50), (20, 75), (20, 90)],
        "1k": [(10, 5), (10, 10), (10, 20), (10, 25), (10, 40)], "500": [(10, 5), (10, 8), (10, 10), (10, 12), (10, 15)]}

def build(size):
    global SIZE
    SIZE = size
    v10, v5, v1, v05 = (amounts(SPEC[k], i) for i, k in enumerate(SPEC))
    assert sum(v10) == 10000 and sum(v5) == 5000 and sum(v1) == 1000 and sum(v05) == 500 and sum(range(1, 101)) == 5050
    assert sum(range(1, 53)) == 1378 and sum(range(1, 366)) == 66795
    pages = [cover(), guide(),
             challenge("$5,050", "100 Envelope Challenge", list(range(1, 101)), 10, 0.6, 9, "Save the amount in any circle, then colour it in", money=False),
             challenge("$10,000", "$10,000 Savings Challenge", v10, 10, 0.6, 7.5, "100 deposits from $50 to $150"),
             challenge("$5,000", "$5,000 Savings Challenge", v5, 10, 0.6, 7.5, "100 deposits from $10 to $90"),
             challenge("$1,000", "$1,000 Savings Challenge", v1, 10, 0.62, 8.5, "50 deposits from $5 to $40", rgap=0.55),
             challenge("$500", "$500 Savings Challenge", v05, 10, 0.62, 8.5, "50 deposits from $5 to $15", rgap=0.55),
             weeks_table("52 Week Challenge", "Save $1 in week 1, $2 in week 2 ... $52 in week 52 = $1,378"),
             weeks_table("52 Week Reverse Challenge", "Start with $52 while motivation is high, finish with $1 = $1,378", rev=True),
             penny(), paycheck(), thermometer(), jar(), vacation(), holiday(), sinking(), sinking_log(), nospend_month(), nospend_year(),
             envelopes(), deposit_log(), diy(100, 10, 0.6), diy(50, 10, 0.62)]
    ones = [f"${i}" for i in range(1, 101)]
    pages.append(a6_page([a6card("100 Envelope Challenge", "envelopes 1-50", ones[:50], 7, 0.44, 6), a6card("100 Envelope Challenge", "envelopes 51-100 · total $5,050", ones[50:], 7, 0.44, 6),
                          a6card("52 Week Challenge", "weeks 1-26 · $1 to $26", [f"${i}" for i in range(1, 27)], 6, 0.5, 6.5), a6card("52 Week Challenge", "weeks 27-52 · total $1,378", [f"${i}" for i in range(27, 53)], 6, 0.5, 6.5)]))
    pages.append(a6_page([a6card("$1,000 Challenge", "50 deposits", [fmt(v) for v in v1], 7, 0.44, 5.6), a6card("$500 Challenge", "50 deposits", [fmt(v) for v in v05], 7, 0.44, 5.6),
                          a6card("No Spend Month", "one circle per day", [str(i) for i in range(1, 32)], 6, 0.5, 6.5), a6card("My Own Challenge", "goal $________", [""] * 49, 7, 0.44, 6, blank=True)]))
    pages.append(debt())
    return CSS, pages

if __name__ == "__main__":
    out = sys.argv[1]
    for size in ("letter", "a4"):
        css, pages = build(size)
        render(css, pages, size, f"{out}/savings-challenge-printable-bundle-{'US-Letter' if size == 'letter' else 'A4'}.pdf")
    print("pages", len(pages))
