"""Wedding Planner Binder printable (batch 14, lane g/b): ~180 pages, US Letter + A4.
Sections (each with a divider page): Start (cover, contents, our story, at a glance, vision, priorities, key contacts), Budget (overview with 20 categories,
expense log, payment schedule), Checklist (12 timeline pages with real pre-written tasks, 12+ months to after the wedding), Calendar (Jan 2027-Jun 2028 dated
+ 2 undated, appointments), Vendors (questions to ask x5, 14 vendor comparison + booked-details pages, vendor contacts), Guests (250-guest list,
summary, RSVP + meal tracker, accommodation), Wedding party (contacts, attire, duties), Attire (dress shopping, fittings, suits, accessories),
Ceremony (details, order of service, readings, vows x2), Reception (details, timeline, toasts, music x2, menu, cake, flowers + decor x2, seating
plan x3), Photos (pre-written shot list x3), Day of (timeline x2, vendor arrivals, who does what, emergency kit, day bag), Events (engagement party,
shower x2, bachelorette/bachelor x2, rehearsal dinner x2, after-party), Extras (stationery, favours, transport, gifts x2, thank-you x4),
Honeymoon (planner, itinerary x2, packing, budget), After (name change checklist), Notes x10, inspiration x4. All artwork drawn here (CSS/SVG).
Usage: python3 b14_wedding.py <out_dir>"""
import calendar, sys, pathlib
sys.path.insert(0, ".")
from render import render

INK, SAGE, ROSE, GOLD, PAPER, LINE, MUTE, BLUSH = "#2f3330", "#7f9479", "#c08f80", "#b39457", "#fcfaf6", "#e3dbcf", "#9c958b", "#f1e4dd"
CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: var(--pw); overflow: hidden; }}
body {{ font-family: Poppins, sans-serif; color: {INK}; }}
.page {{ width: var(--pw); height: var(--ph); position: relative; overflow: hidden; page-break-after: always; background: {PAPER}; contain: strict; }}
.serif {{ font-family: Lora, serif; }}
.h {{ position: absolute; left: 0.6in; right: 0.6in; top: 0.45in; text-align: center; }}
.h .k {{ font-size: 7.5pt; letter-spacing: .32em; color: {ROSE}; font-weight: 600; }}
.h .t {{ font-family: Lora, serif; font-style: italic; font-weight: 600; font-size: 26pt; line-height: 1.1; margin-top: 3pt; }}
.h .orn {{ display: flex; align-items: center; justify-content: center; gap: 8pt; margin-top: 4pt; }}
.h .orn i {{ display: block; width: 1.1in; height: 1px; background: {GOLD}; }}
.b {{ position: absolute; left: 0.6in; right: 0.6in; top: 1.38in; bottom: 0.55in; }}
.foot {{ position: absolute; bottom: 0.22in; left: 0; right: 0; text-align: center; font-size: 6.5pt; color: #b9b1a5; letter-spacing: .2em; }}
.lab {{ font-size: 7pt; letter-spacing: .2em; color: {SAGE}; font-weight: 600; text-transform: uppercase; }}
.box {{ border: 1px solid {LINE}; background: #fff; padding: 7pt 9pt; overflow: hidden; }}
.soft {{ background: {BLUSH}; border: 0; }}
.ln {{ border-bottom: 1px solid {LINE}; }}
.chk {{ width: 9pt; height: 9pt; border: 1.2px solid {SAGE}; flex: none; display: inline-block; }}
.row {{ display: flex; align-items: center; gap: 7pt; border-bottom: 1px solid {LINE}; font-size: 8.6pt; }}
table {{ border-collapse: collapse; width: 100%; table-layout: fixed; }}
td, th {{ border: 1px solid {LINE}; font-size: 8pt; padding: 1pt 4pt; text-align: left; vertical-align: middle; }}
td {{ background: #fff; }}
th {{ background: {BLUSH}; font-size: 6.6pt; letter-spacing: .12em; font-weight: 600; color: {INK}; height: 20px; }}
.f {{ display: flex; flex-direction: column; gap: 0.13in; height: 100%; }}
.g2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0.15in; }}
.g3 {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0.15in; }}
.fld {{ display: flex; align-items: flex-end; gap: 6pt; border-bottom: 1px solid {LINE}; height: 25px; font-size: 7.4pt; color: {MUTE}; letter-spacing: .08em; padding-bottom: 3px; }}
.cal td {{ vertical-align: top; font-weight: 600; font-size: 9pt; padding: 3pt 5pt; }}
.cal td.off {{ background: #f6f2ec; color: #cfc6b8; }}
.cal th {{ text-align: center; }}
"""
BH = 0  # body height in px, set per size
SECTION = ""


def sprig(w=150, col=SAGE):
    lv = "".join(f'<ellipse cx="{14 + i * 18}" cy="{-6 if i % 2 else 6}" rx="9" ry="3.8" fill="{col}" opacity=".8" transform="rotate({-32 if i % 2 else 32} {14 + i * 18} {-6 if i % 2 else 6})"/>' for i in range(7))
    return f'<svg width="{w}" height="{w * .2:.0f}" viewBox="0 -15 150 30" style="display:inline-block"><path d="M4 0 Q75 -3 146 0" stroke="{col}" stroke-width="1.2" fill="none"/>{lv}</svg>'


def rings(s=40):
    return (f'<svg width="{s * 1.6:.0f}" height="{s}" viewBox="0 0 64 40"><circle cx="24" cy="22" r="14" fill="none" stroke="{GOLD}" stroke-width="2.4"/>'
            f'<circle cx="40" cy="22" r="14" fill="none" stroke="{GOLD}" stroke-width="2.4"/><path d="M36 6 l4 -4 4 4 -4 4z" fill="{ROSE}"/></svg>')


def head(t, k=None):
    return f'<div class="h"><div class="k">{(k or SECTION).upper()}</div><div class="t">{t}</div><div class="orn"><i></i>{rings(16)}<i></i></div></div>'


def page(body, foot="WEDDING PLANNER"):
    return f'<div class="page">{body}<div class="foot">PURL &amp; PAPER · {foot}</div></div>'


def std(t, inner, k=None):
    return page(head(t, k) + f'<div class="b">{inner}</div>')


def lines(n, h=24):
    return "".join(f'<div class="ln" style="height:{h}px"></div>' for _ in range(n))


def checks(items, h=24, fill=0):
    out = "".join(f'<div class="row" style="height:{h}px"><span class="chk"></span><span>{t}</span></div>' for t in items)
    return out + "".join(f'<div class="row" style="height:{h}px"><span class="chk"></span></div>' for _ in range(fill))


def flds(names, h=25):
    return "".join(f'<div class="fld" style="height:{h}px">{n.upper()}</div>' for n in names)


def table(cols, widths, rowh=24, n=None, extra=0, first=None):
    if n is None: n = int((BH - 22 - extra) // (rowh + 1))
    w = "".join(f'<col style="width:{x}">' for x in widths)
    body = ""
    for i in range(n):
        f = (first[i] if first and i < len(first) else "")
        body += f'<tr style="height:{rowh}px"><td style="font-size:7.4pt;color:{MUTE}">{f}</td>' + "<td></td>" * (len(cols) - 1) + "</tr>"
    return f'<table>{w}<tr>{"".join(f"<th>{c}</th>" for c in cols)}</tr>{body}</table>'


def boxl(title, n, h=24, style=""):
    return f'<div class="box" style="{style}"><div class="lab">{title}</div>{lines(n, h)}</div>'


def nfill(px, h=24):
    return max(1, int(px // (h + 1)))


# ---------------- sections ----------------
def divider(name, sub, num):
    global SECTION
    SECTION = name
    return page(f'<div style="position:absolute;inset:0.6in;border:1px solid {GOLD};"></div><div style="position:absolute;inset:0.7in;border:1px solid {LINE};"></div>'
                f'<div style="position:absolute;left:0;right:0;top:38%;text-align:center"><div class="lab" style="color:{ROSE};letter-spacing:.4em">SECTION {num:02d}</div>'
                f'<div class="serif" style="font-size:44pt;font-style:italic;font-weight:600;margin:10pt 0">{name}</div>{sprig(170)}'
                f'<div style="font-size:9pt;color:{MUTE};margin-top:10pt;letter-spacing:.06em">{sub}</div></div>')


def cover():
    arch = (f'<svg width="4.2in" height="5in" viewBox="0 0 420 500" style="position:absolute;left:50%;top:1.2in;transform:translateX(-50%)">'
            f'<path d="M30 500 V200 A180 180 0 0 1 390 200 V500 Z" fill="{BLUSH}"/><path d="M58 500 V206 A152 152 0 0 1 362 206 V500 Z" fill="none" stroke="{GOLD}" stroke-width="1.5"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".9"/>' for x, y, r, c in [(120, 400, 40, ROSE), (175, 430, 30, "#e2b9ab"), (95, 455, 26, "#ead2c8"), (300, 410, 38, ROSE), (250, 445, 27, "#e2b9ab"), (330, 460, 24, "#ead2c8")])
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="9" fill="{SAGE}" transform="rotate({a} {x} {y})"/>' for x, y, a in [(70, 380, -40), (150, 360, -20), (210, 400, 10), (270, 370, 25), (350, 380, 40), (200, 470, -5)])
            + f'</svg>')
    return page(f'<div style="position:absolute;inset:0.45in;border:1px solid {GOLD}"></div>{arch}'
                f'<div style="position:absolute;left:0;right:0;top:6.55in;text-align:center"><div class="lab" style="color:{ROSE};letter-spacing:.45em">THE</div>'
                f'<div class="serif" style="font-size:50pt;font-style:italic;font-weight:600;line-height:1.05">Wedding Planner</div>{sprig(190)}'
                f'<div style="margin-top:16pt;display:flex;justify-content:center;gap:0.3in">' + "".join(f'<div style="width:2in"><div class="ln" style="height:28px"></div><div class="lab" style="margin-top:4pt;text-align:center">{t}</div></div>' for t in ("NAMES", "DATE")) + "</div></div>")


def contents(secs):
    rows = "".join(f'<div class="row" style="height:31px;justify-content:space-between"><span><b class="serif" style="color:{ROSE};font-size:11pt;margin-right:10pt">{i + 1:02d}</b>{n}</span><span style="color:{MUTE};font-size:7.5pt">{s}</span></div>' for i, (n, s) in enumerate(secs))
    tips = ["Print the whole binder, or only the pages you need. Single pages can be printed again any time.",
            "Hole-punch and file it in a 1.5\" or 2\" binder with tab dividers: each section starts with its own divider page.",
            "Start with Our Wedding at a Glance and the Budget, then work through the Checklist month by month.",
            "Keep vendor quotes and contracts in sheet protectors behind each Vendor page."]
    return std("Contents + how to use", f'<div class="f"><div class="box" style="padding:10pt 16pt">{rows}</div><div class="box soft"><div class="lab">HOW TO USE</div>'
               + "".join(f'<div style="font-size:8.6pt;line-height:1.5;margin-top:6pt">♡ {t}</div>' for t in tips) + "</div></div>", "WELCOME")


def start_pages():
    P = [contents(SECS)]
    P.append(std("Our love story", '<div class="f">' + boxl("HOW WE MET", 6) + boxl("OUR FIRST DATE", 5) + boxl("THE PROPOSAL", 7)
                 + f'<div class="g2">{boxl("THE RING", 4)}{boxl("WHO WE TOLD FIRST", 4)}</div></div>'))
    P.append(std("Our wedding at a glance", f'<div class="f"><div class="g2"><div class="box">{flds(["Wedding date", "Ceremony time", "Ceremony venue", "Reception venue", "Officiant", "Guest count (estimate)", "Total budget", "Wedding colours", "Style / theme", "Flowers", "Maid / matron of honour", "Best man / person"])}</div>'
                 f'<div class="box"><div class="lab">COLOUR PALETTE · SWATCHES</div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8pt;margin:8pt 0">' + "".join(f'<div style="height:0.7in;border:1px dashed {LINE}"></div>' for _ in range(6)) + f'</div><div class="lab" style="margin-top:6pt">WORDS FOR OUR DAY</div>{lines(6)}</div></div>'
                 + boxl("NOTES", nfill(BH - 380 - 60), 24, "flex:1") + "</div>"))
    P.append(std("Our vision", f'<div class="f"><div class="g3">{boxl("WE WANT IT TO FEEL", 4)}{boxl("MUST HAVES", 4)}{boxl("WE DON\'T WANT", 4)}</div>'
                 f'<div class="box" style="flex:1;position:relative"><div class="lab">MOOD BOARD · PASTE PHOTOS, FABRIC, PETALS</div></div></div>'))
    P.append(std("Our priorities", f'<div class="f"><div style="font-size:8.6pt;color:{MUTE};text-align:center">Each of you numbers these 1-15 (1 = most important), then compare. Spend the most where you both rank highest.</div>'
                 + table(["WHAT MATTERS", "PARTNER 1", "PARTNER 2", "TOGETHER"], ["46%", "18%", "18%", "18%"], 26, 15, first=["Venue", "Food + drink", "Photography", "Videography", "Music + dancing", "Attire", "Flowers + decor", "Guest experience", "Cake + desserts", "Stationery", "Hair + makeup", "Honeymoon", "Rings", "Transport", "Favours"])
                 + boxl("WHAT WE AGREED", 6) + "</div>"))
    P.append(std("Key contacts", table(["ROLE", "NAME", "PHONE", "EMAIL"], ["24%", "24%", "22%", "30%"], 30, first=["Partner 1", "Partner 2", "Parent", "Parent", "Parent", "Parent", "Maid of honour", "Best man", "Planner / coordinator", "Venue contact", "Officiant", "Photographer", "Caterer", "Florist", "DJ / band"])))
    return P


CATS = [("Venue + rentals", 30), ("Catering + bar", 20), ("Photography", 10), ("Videography", 4), ("Attire + alterations", 7), ("Hair + makeup", 2), ("Flowers + decor", 8),
        ("Music + entertainment", 5), ("Cake + desserts", 2), ("Stationery + postage", 2), ("Rings", 3), ("Officiant + licence", 1), ("Transport", 1), ("Favours + gifts", 1),
        ("Wedding party gifts", 1), ("Planner / coordinator", 3), ("Hotel + accommodation", 0), ("Honeymoon", 0), ("Tips + fees", 0), ("Extras / buffer", 0)]


def budget_pages():
    P = [divider("Budget", "Overview · expense log · payment schedule", 2)]
    P.append(std("Budget overview", f'<div class="f"><div class="g3">' + "".join(f'<div class="box soft"><div class="lab">{t}</div><div style="height:26px;border-bottom:1.5px solid {INK}"></div></div>' for t in ("TOTAL BUDGET", "SPENT SO FAR", "LEFT TO SPEND")) + '</div>'
                 + table(["CATEGORY", "TYPICAL %", "BUDGET", "ACTUAL", "PAID", "DUE"], ["30%", "12%", "15%", "15%", "14%", "14%"], 26, 20, first=[f"{c}" for c, _ in CATS]).replace("<td></td>", "<td></td>", 1)
                 + f'<div style="font-size:7.4pt;color:{MUTE}">Typical % is a common starting split for the top categories, not a rule: move money to what you ranked highest on your priorities page. Keep 5-10% as a buffer.</div></div>'))
    # put typical % into the table: replace the 2nd cell of each row
    pg = P[-1]
    for c, pct in CATS:
        pg = pg.replace(f'{c}</td><td></td>', f'{c}</td><td style="text-align:center;color:{MUTE}">{pct or ""}{"%" if pct else "·"}</td>', 1)
    P[-1] = pg
    for i in range(4):
        P.append(std(f"Expense log {i + 1}", table(["DATE", "VENDOR / ITEM", "CATEGORY", "COST", "PAID", "BALANCE"], ["12%", "32%", "18%", "13%", "12%", "13%"], 26)))
    for i in range(2):
        P.append(std(f"Payment schedule {i + 1}", table(["VENDOR", "DEPOSIT", "PAID ON", "NEXT PAYMENT", "DUE DATE", "FINAL DUE", "✓"], ["26%", "12%", "12%", "14%", "13%", "15%", "8%"], 26)))
    return P


TIMELINE = [
 ("12+ months before", ["Announce the engagement + celebrate", "Talk about vision, style and size", "Set the total budget + who contributes", "Draft the guest list (rough count)",
   "Pick 2-3 possible dates / seasons", "Research + tour venues", "Book ceremony + reception venue", "Choose the wedding party", "Start a wedding email + shared folder",
   "Get engagement ring insured", "Research photographers", "Consider a planner or coordinator", "Start a wedding website"]),
 ("9-11 months before", ["Book photographer", "Book videographer", "Book caterer (if venue has none)", "Book band or DJ", "Book officiant", "Start dress / suit shopping",
   "Send save-the-dates (destination: 12 months)", "Reserve hotel room blocks", "Create the registry", "Plan engagement photos", "Book florist", "Research honeymoon"]),
 ("6-8 months before", ["Order wedding dress / attire", "Choose wedding party attire", "Book hair + makeup artist", "Book transport", "Order invitations",
   "Book rentals (tables, chairs, linens, tent)", "Plan ceremony details with officiant", "Book honeymoon + check passports", "Book cake tasting", "Plan rehearsal dinner venue",
   "Finalise guest list + addresses", "Choose favours"]),
 ("4-5 months before", ["Order the cake", "Buy wedding rings", "Plan the menu + tasting", "Book rehearsal dinner", "Order suits / tuxes", "Buy shoes + accessories",
   "Plan readings + music for ceremony", "Book hair + makeup trial", "Order wedding party gifts", "Arrange welcome bags for hotel guests", "Shower / bachelorette dates set"]),
 ("3 months before", ["Finalise + print invitations", "Choose first dance song", "Write must-play + do-not-play lists", "First dress fitting", "Order signage + stationery extras",
   "Confirm hotel blocks", "Plan the order of service", "Book any extra vendors", "Buy guest book + card box", "Start writing vows", "Plan day-of timeline draft"]),
 ("2 months before", ["Mail invitations (6-8 weeks out)", "Get marriage licence details (check your state rules)", "Second dress fitting", "Hair + makeup trial",
   "Confirm vendor timings", "Finalise menu + bar", "Buy honeymoon essentials", "Plan seating chart framework", "Book beauty appointments", "Write thank-you list as gifts arrive"]),
 ("1 month before", ["Chase RSVPs", "Final guest count to caterer", "Finish seating chart + place cards", "Final dress fitting", "Get marriage licence", "Confirm all vendors + final payments",
   "Give photographer the shot list", "Give DJ the music lists", "Break in wedding shoes", "Prepare tip envelopes", "Pack emergency kit", "Write toasts + finish vows"]),
 ("2 weeks before", ["Send day-of timeline to vendors + wedding party", "Confirm transport pick-up times", "Pick up wedding rings", "Haircut / colour", "Prepare welcome bags",
   "Confirm honeymoon bookings", "Assign day-of jobs (gifts, cards, decor take-down)", "Pack for the honeymoon", "Final run-through with planner / coordinator"]),
 ("1 week before", ["Pick up dress / suits", "Give final numbers to every vendor", "Pay final balances", "Deliver decor + items to venue", "Manicure + self-care", "Pack the day bag",
   "Charge phones + camera", "Prepare vendor meal count", "Delegate the emergency kit", "Sleep, hydrate, breathe"]),
 ("The day before", ["Rehearsal at the ceremony site", "Rehearsal dinner", "Give rings + licence to a trusted person", "Give tip envelopes to a trusted person", "Lay out outfit + accessories",
   "Gifts for wedding party", "Set alarms", "Eat a good meal", "Early night"]),
 ("The wedding day", ["Eat breakfast", "Hair + makeup", "Getting-ready photos", "Bring rings, licence, vows", "First look (if planned)", "Ceremony", "Sign the licence",
   "Family photos", "Cocktail hour", "Grand entrance", "Toasts + first dance", "Enjoy every moment!"]),
 ("After the wedding", ["Return rentals + suits", "Preserve / clean the dress", "Write thank-you notes (within 3 months)", "Review your vendors", "Order prints + album",
   "Change name (see checklist)", "Update insurance + accounts", "Close the wedding budget", "Store keepsakes", "Celebrate your first month!"]),
]


def checklist_pages():
    P = [divider("Checklist", "12 timeline pages from engagement to after the wedding", 3)]
    for t, items in TIMELINE:
        n = nfill(BH - 30, 27)
        P.append(std(t[0].upper() + t[1:], f'<div class="box" style="height:100%">{checks(items, 27, n - len(items) - 1)}</div>', "CHECKLIST"))
    return P


def month_cal(y, m, dated=True):
    cal = calendar.Calendar(6).monthdatescalendar(y, m) if dated else [[None] * 7 for _ in range(6)]
    rh = (BH - 26 - 170) // len(cal)
    th = "".join(f"<th>{d}</th>" for d in ("SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"))
    trs = "".join("<tr>" + "".join(
        (f'<td style="height:{rh}px">{d.day}</td>' if d.month == m else f'<td class="off" style="height:{rh}px">{d.day}</td>') if d else f'<td style="height:{rh}px"></td>' for d in wk) + "</tr>" for wk in cal)
    t = f"{calendar.month_name[m]} {y}" if dated else "Month ________"
    return std(t, f'<div class="f"><table class="cal"><tr>{th}</tr>{trs}</table><div class="g2">{boxl("APPOINTMENTS", 5)}{boxl("TO DO THIS MONTH", 5)}</div></div>', "CALENDAR")


def calendar_pages():
    P = [divider("Calendar", "January 2027 to June 2028 · appointments", 4)]
    for y, m in [(2027, k) for k in range(1, 13)] + [(2028, k) for k in range(1, 7)]:
        P.append(month_cal(y, m))
    P += [month_cal(2027, 1, False), month_cal(2027, 1, False)]
    for i in range(2):
        P.append(std(f"Appointments {i + 1}", table(["DATE", "TIME", "WHO / WHAT", "WHERE", "BRING / NOTES"], ["12%", "10%", "28%", "22%", "28%"], 27), "CALENDAR"))
    return P


QUESTIONS = {
 "Venue": ["Is our date available? Other events that day?", "Capacity seated + standing?", "What's included (tables, chairs, linens, staff)?", "Is there an in-house caterer or approved list?",
           "Ceremony + reception in one place? Rain plan?", "Hours we have it, set-up + clean-up time?", "Noise / music curfew?", "Deposit, payment schedule, cancellation policy?",
           "Service charge, tax, overtime fees?", "Parking + accessibility?", "Getting-ready rooms?", "Liability insurance needed?", "Décor rules (candles, confetti, nails)?"],
 "Photographer": ["Is our date available?", "Can we see 2-3 full wedding galleries?", "Hours included + overtime rate?", "Second shooter included?", "How many edited images + when delivered?",
                  "Online gallery + print rights?", "Engagement session included?", "Albums: options + cost?", "Backup equipment + backup photographer?", "Deposit + cancellation policy?",
                  "Travel fees?", "Will you take our shot list?"],
 "Caterer": ["Menu options + price per person?", "Tasting included? When?", "Dietary needs + kids' meals?", "Buffet, family style or plated?", "Staff per guest + uniform?",
             "Bar packages + licence?", "Cake cutting fee?", "Rentals included (plates, glasses, linens)?", "Vendor meals?", "Final count deadline?", "Leftovers + clean-up?", "Gratuity included?"],
 "Florist": ["Seen our colours + mood board?", "Seasonal flowers for our date?", "Bouquets, boutonnieres, corsages: prices?", "Ceremony arch / aisle pieces?", "Centrepieces: options + cost?",
             "Can ceremony flowers move to reception?", "Delivery, set-up + take-down fees?", "Rentals (vases, stands)?", "Deposit + final changes deadline?", "Preserving the bouquet?"],
 "DJ / band": ["Is our date available?", "Can we hear / see you live or on video?", "Hours + overtime rate?", "MC / announcements included?", "Ceremony sound + microphones?",
               "Must-play + do-not-play lists?", "Breaks + playlist during breaks?", "Equipment, lighting + power needs?", "Backup plan if ill?", "Vendor meal?", "Deposit + cancellation?"],
}
VENDORS = ["Venue", "Caterer", "Photographer", "Videographer", "Florist", "DJ / band", "Officiant", "Cake + desserts", "Hair + makeup", "Attire / bridal shop", "Stationery", "Transport", "Rentals", "Planner / coordinator"]


def vendor_pages():
    P = [divider("Vendors", "Questions to ask · compare quotes · booked details", 5)]
    for v, qs in QUESTIONS.items():
        P.append(std(f"Questions for the {v.lower()}" if v != "DJ / band" else "Questions for the DJ / band",
                     f'<div class="box" style="height:100%">' + "".join(f'<div style="border-bottom:1px solid {LINE};padding:4pt 0 0"><div style="font-size:8.4pt;font-weight:600">{q}</div><div style="height:{max(14, (BH - 40) // len(qs) - 22)}px"></div></div>' for q in qs) + "</div>", "VENDORS"))
    for v in VENDORS:
        cmp_ = ('<table><col style="width:22%"><col><col><col><tr><th></th><th>OPTION 1</th><th>OPTION 2</th><th>OPTION 3</th></tr>'
                + "".join(f'<tr style="height:{(BH - 22 - 130) // 12}px"><td style="font-size:7pt;color:{MUTE};letter-spacing:.06em">{r}</td><td></td><td></td><td></td></tr>' for r in
                          ("NAME", "CONTACT", "PHONE / EMAIL", "AVAILABLE?", "PRICE / QUOTE", "WHAT'S INCLUDED", "EXTRAS / FEES", "DEPOSIT", "REVIEWS", "FIRST IMPRESSION", "PROS", "CONS")) + "</table>")
        P.append(std(f"{v}: compare", f'<div class="f">{cmp_}<div class="box soft" style="flex:1"><div class="lab">OUR DECISION + WHY</div>{lines(3)}</div></div>', "VENDORS"))
        P.append(std(f"{v}: booked", f'<div class="f"><div class="g2"><div class="box">{flds(["Company", "Contact name", "Phone", "Email", "Website / social", "Date booked", "Arrival time on the day"])}</div>'
                     f'<div class="box">{flds(["Total cost", "Deposit paid", "Deposit date", "Balance", "Balance due", "Contract signed", "Tip / gratuity"])}</div></div>'
                     + boxl("WHAT'S INCLUDED", 5) + boxl("NOTES + MEETINGS", nfill(BH - 230 - 150 - 40)) + "</div>", "VENDORS"))
    P.append(std("Vendor contacts", table(["VENDOR", "COMPANY", "CONTACT", "PHONE", "ARRIVES"], ["20%", "24%", "20%", "20%", "16%"], 30, first=VENDORS), "VENDORS"))
    return P


def guest_pages():
    P = [divider("Guests", "250-guest list · RSVPs · meals · accommodation", 6)]
    P.append(std("Guest count", f'<div class="f"><div class="g3">' + "".join(f'<div class="box soft"><div class="lab">{t}</div><div style="height:28px;border-bottom:1.5px solid {INK}"></div></div>' for t in ("INVITED", "ATTENDING", "DECLINED")) + "</div>"
                 + table(["GROUP", "INVITED", "YES", "NO", "WAITING"], ["40%", "15%", "15%", "15%", "15%"], 28, 14, first=["Partner 1 family", "Partner 2 family", "Partner 1 friends", "Partner 2 friends", "Mutual friends", "Work", "Plus ones", "Children", "Wedding party", "Vendors (meals)"])
                 + boxl("NOTES", 5) + "</div>", "GUESTS"))
    k = 1
    for i in range(10):
        n = int((BH - 22) // 26)
        P.append(std(f"Guest list {i + 1}", table(["#", "NAME(S)", "ADDRESS", "SAVE THE DATE", "INVITE", "RSVP", "#"], ["6%", "26%", "36%", "9%", "8%", "8%", "7%"], 25, n, first=[str(k + j) for j in range(n)]), "GUESTS"))
        k += n
    for i in range(6):
        P.append(std(f"RSVP + meals {i + 1}", table(["NAME", "YES", "NO", "MEAL 1", "MEAL 2", "MEAL 3", "KIDS", "DIETARY NEEDS", "TABLE"], ["25%", "6%", "6%", "8%", "8%", "8%", "7%", "22%", "10%"], 25), "GUESTS"))
    P.append(std("Accommodation", f'<div class="f"><div class="g2"><div class="box">{flds(["Hotel 1", "Block code + rate", "Book by"])}</div><div class="box">{flds(["Hotel 2", "Block code + rate", "Book by"])}</div></div>'
                 + table(["GUEST", "HOTEL", "ARRIVES", "LEAVES", "NEEDS RIDE?", "WELCOME BAG"], ["28%", "20%", "12%", "12%", "14%", "14%"], 25, extra=110) + "</div>", "GUESTS"))
    return P


def party_pages():
    P = [divider("Wedding party", "Contacts · attire · who does what", 7)]
    P.append(std("Our wedding party", table(["NAME", "ROLE", "PHONE", "EMAIL", "SIZE / FITTING"], ["24%", "18%", "18%", "24%", "16%"], 30)))
    P.append(std("Wedding party attire", f'<div class="f"><div class="g2">{boxl("BRIDESMAIDS / ATTENDANTS: STYLE + COLOUR", 4)}{boxl("GROOMSMEN / ATTENDANTS: STYLE + COLOUR", 4)}</div>'
                 + table(["NAME", "ITEM", "SIZE", "ORDERED", "ARRIVED", "PAID"], ["26%", "26%", "12%", "12%", "12%", "12%"], 25, extra=150) + "</div>"))
    P.append(std("Who does what", table(["JOB", "WHO", "NOTES"], ["38%", "24%", "38%"], 28, first=["Holds the rings", "Holds licence + witnesses", "Gives tip envelopes", "Brings emergency kit", "Gathers people for photos", "Collects cards + gifts",
                                                                                         "Packs up decor", "Returns rentals", "Looks after elderly guests", "Leads the kids", "Gives a toast", "Does a reading", "Keeps us on time", "Brings us food + water"])))
    return P


def attire_pages():
    P = [divider("Attire", "Dress · suits · fittings · accessories", 8)]
    P.append(std("Dress shopping", '<div class="g3" style="height:100%">' + "".join(f'<div class="box"><div class="lab">DRESS {i}</div><div style="height:1.9in;border:1px dashed {LINE};margin:6pt 0"></div>{flds(["Shop", "Designer / style", "Price", "Neckline", "Silhouette", "Fabric", "Loved", "Not sure"])}</div>' for i in (1, 2, 3)) + "</div>"))
    P.append(std("Suits + tuxes", '<div class="g3" style="height:100%">' + "".join(f'<div class="box"><div class="lab">OPTION {i}</div><div style="height:1.9in;border:1px dashed {LINE};margin:6pt 0"></div>{flds(["Shop", "Style", "Colour", "Price", "Buy / rent", "Tie / bow tie", "Shoes", "Notes"])}</div>' for i in (1, 2, 3)) + "</div>"))
    P.append(std("Fittings", f'<div class="f">' + table(["FITTING", "DATE", "TIME", "WHERE", "BRING", "CHANGES"], ["14%", "12%", "10%", "18%", "20%", "26%"], 30, 6, first=["1st", "2nd", "3rd", "Final", "Pick-up", ""]) + boxl("ALTERATIONS NOTES", nfill(BH - 230 - 40)) + "</div>"))
    P.append(std("Accessories", f'<div class="g2" style="height:100%"><div class="box"><div class="lab">FOR ME</div>{checks(["Veil / headpiece", "Shoes", "Jewellery", "Undergarments", "Garter", "Something old", "Something new", "Something borrowed", "Something blue", "Perfume", "Clutch", "Wrap / jacket"], 27, 8)}</div>'
                 f'<div class="box"><div class="lab">FOR MY PARTNER</div>{checks(["Suit / tux", "Shirt", "Tie / bow tie", "Cufflinks", "Belt / braces", "Shoes", "Socks", "Pocket square", "Watch", "Cologne", "Boutonniere", "Rings"], 27, 8)}</div></div>'))
    return P


def ceremony_pages():
    P = [divider("Ceremony", "Details · order of service · readings · vows", 9)]
    P.append(std("Ceremony details", f'<div class="f"><div class="g2"><div class="box">{flds(["Location", "Start time", "Officiant", "Style / tradition", "Guests seated by", "Rain plan"])}</div><div class="box">{flds(["Processional song", "Bride / partner walks to", "Recessional song", "Ring bearer", "Flower girl / boy", "Unity ritual"])}</div></div>'
                 + boxl("NOTES FOR THE OFFICIANT", nfill(BH - 220 - 40)) + "</div>"))
    P.append(std("Order of service", table(["", "WHAT HAPPENS", "WHO", "MUSIC / NOTES"], ["10%", "36%", "22%", "32%"], 30, first=["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25"])))
    P.append(std("Readings", '<div class="f">' + "".join(f'<div class="box" style="flex:1"><div class="lab">READING {i}</div>{flds(["Title / source", "Read by"])}{lines(nfill((BH - 60) / 3 - 80))}</div>' for i in (1, 2, 3)) + "</div>"))
    for i in (1, 2):
        P.append(std(f"Our vows: {['partner 1', 'partner 2'][i - 1]}", f'<div class="f"><div class="box soft" style="font-size:8.4pt;line-height:1.6">Prompts: the moment I knew · what I love about you · what I promise · a little humour · how our life together will feel · end with \"I do\".</div>{boxl("MY VOWS", nfill(BH - 90))}</div>'))
    return P


def reception_pages():
    P = [divider("Reception", "Timeline · toasts · music · menu · cake · flowers · seating", 10)]
    P.append(std("Reception details", f'<div class="f"><div class="g2"><div class="box">{flds(["Venue", "Start + end time", "Cocktail hour", "Grand entrance", "Dinner style", "Last dance"])}</div><div class="box">{flds(["Guest book", "Card box", "Send-off", "Late-night snack", "Shuttles", "Clean-up by"])}</div></div>' + boxl("NOTES", nfill(BH - 220 - 40)) + "</div>"))
    P.append(std("Reception timeline", table(["TIME", "WHAT HAPPENS", "WHO", "NOTES"], ["13%", "40%", "20%", "27%"], 30, first=["", "Guests arrive", "Cocktail hour", "Grand entrance", "Welcome", "Dinner served", "Toasts", "First dance", "Parent dances", "Cake cutting", "Open dancing", "Bouquet / garter", "Last dance", "Send-off"])))
    P.append(std("Toasts + speeches", table(["ORDER", "WHO", "RELATION", "LENGTH", "MIC CUE / NOTES"], ["10%", "26%", "20%", "12%", "32%"], 34, 10) + f'<div style="height:0.15in"></div>' + boxl("THANK-YOU SPEECH NOTES", nfill(BH - 400))))
    P.append(std("Music: key moments", table(["MOMENT", "SONG", "ARTIST", "START AT"], ["30%", "32%", "24%", "14%"], 30, first=["Guests arriving", "Wedding party walks", "Processional", "Signing", "Recessional", "Cocktail hour", "Grand entrance", "First dance", "Parent dance", "Parent dance", "Cake cutting", "Bouquet toss", "Last dance", "Send-off"])))
    half = nfill((BH - 60) / 2 - 30)
    P.append(std("Must play + do not play", f'<div class="g2" style="height:100%"><div class="box"><div class="lab">MUST PLAY</div>{checks([], 24, nfill(BH - 40))}</div><div class="box"><div class="lab">DO NOT PLAY</div>{lines(nfill(BH - 40))}</div></div>'))
    P.append(std("Menu + drinks", f'<div class="f"><div class="g3">{boxl("STARTERS / CANAPES", 6)}{boxl("MAINS", 6)}{boxl("DESSERTS", 6)}</div><div class="g3">{boxl("KIDS MENU", 5)}{boxl("DIETARY OPTIONS", 5)}{boxl("LATE-NIGHT SNACK", 5)}</div>'
                 f'<div class="g2" style="flex:1">{boxl("BAR + DRINKS", nfill(BH / 3))}{boxl("SIGNATURE COCKTAILS", nfill(BH / 3))}</div></div>'))
    P.append(std("The cake", f'<div class="f"><div class="g2"><div class="box">{flds(["Bakery", "Tiers / size", "Flavours", "Filling", "Frosting", "Servings", "Delivery time", "Cost"])}</div><div class="box"><div class="lab">SKETCH IT</div><div style="height:2.4in"></div></div></div>'
                 + boxl("DESSERT TABLE + NOTES", nfill(BH - 260 - 40)) + "</div>"))
    P.append(std("Flowers", table(["ITEM", "HOW MANY", "FLOWERS + COLOURS", "COST"], ["30%", "12%", "42%", "16%"], 28, first=["Bridal bouquet", "Bridesmaid bouquets", "Boutonnieres", "Corsages", "Flower crown / petals", "Ceremony arch", "Aisle", "Altar", "Centrepieces", "Head table", "Cake flowers", "Welcome sign", "Cocktail tables"])))
    P.append(std("Décor + rentals", f'<div class="g2" style="height:100%"><div class="box"><div class="lab">DÉCOR CHECKLIST</div>{checks(["Welcome sign", "Seating chart display", "Table numbers", "Place cards", "Guest book table", "Card box", "Candles", "Table runners", "Chargers", "Napkins", "Lights / fairy lights", "Ceremony backdrop", "Signage", "Photo display"], 26, 6)}</div>'
                 f'<div class="box"><div class="lab">RENTALS</div>{table(["ITEM", "QTY", "FROM", "RETURN"], ["40%", "14%", "26%", "20%"], 24, nfill(BH - 60, 25))}</div></div>'))
    for i in range(3):
        n = 6
        tabs = "".join(f'<div style="display:flex;flex-direction:column;align-items:center"><svg width="1.25in" height="1.25in" viewBox="0 0 100 100"><circle cx="50" cy="50" r="30" fill="#fff" stroke="{SAGE}" stroke-width="1.5"/>'
                       + "".join(f'<circle cx="{50 + 42 * __import__("math").cos(a * 6.2832 / 10):.1f}" cy="{50 + 42 * __import__("math").sin(a * 6.2832 / 10):.1f}" r="6.5" fill="#fff" stroke="{LINE}" stroke-width="1.2"/>' for a in range(10))
                       + f'<text x="50" y="55" text-anchor="middle" font-family="Lora" font-style="italic" font-size="14" fill="{ROSE}">{i * n + j + 1}</text></svg>'
                       f'<div style="width:100%">{lines(10, 15)}</div></div>' for j in range(n))
        P.append(std(f"Seating plan {i + 1}", f'<div class="g3" style="height:100%;grid-template-rows:1fr 1fr">{tabs}</div>'))
    return P


SHOTS = [
 ("Getting ready", ["Dress, shoes, rings, flowers (details)", "Invitation suite flat lay", "Hair + makeup in progress", "Putting on the dress", "With mum / parent", "With bridesmaids",
   "Partner getting ready", "Partner with groomsmen", "Letters / gifts exchanged", "Final look in the mirror"]),
 ("Ceremony", ["Venue before guests", "Guests arriving", "Partner waiting at the altar", "Processional", "First sight of each other", "Walking down the aisle",
   "Exchange of vows", "Ring exchange", "First kiss", "Signing", "Recessional", "Confetti / petal toss"]),
 ("Family + friends", ["Couple + both families", "Couple + Partner 1 parents", "Couple + Partner 1 immediate family", "Couple + Partner 1 grandparents",
   "Couple + Partner 2 parents", "Couple + Partner 2 immediate family", "Couple + Partner 2 grandparents", "Whole wedding party", "Bridesmaids", "Groomsmen", "Kids in the wedding", "Big group shot"]),
 ("Couple portraits", ["Golden-hour portraits", "Veil / wind shot", "Close-up of rings", "Walking together", "Quiet moment alone", "With the venue", "Night / sparkler shot", "Car / send-off"]),
 ("Reception", ["Room before guests", "Table details", "Cake", "Grand entrance", "Toasts + reactions", "First dance", "Parent dances", "Cake cutting", "Dance floor", "Bouquet toss", "Send-off"]),
]


def photo_pages():
    P = [divider("Photos", "Pre-written shot list · family groupings", 11)]
    chunks = [SHOTS[0:2], SHOTS[2:3], SHOTS[3:5]]
    for i, ch in enumerate(chunks):
        inner = '<div class="f">' + "".join(f'<div class="box" style="flex:1"><div class="lab">{t}</div>{checks(items, 23, 2)}</div>' for t, items in ch)
        if i == 1: inner += boxl("FAMILY NAMES TO CALL OUT", 8)
        P.append(std(f"Shot list {i + 1}", inner + "</div>"))
    return P


def dayof_pages():
    P = [divider("Day of", "Timeline · vendor arrivals · emergency kit · day bag", 12)]
    hours = [f"{(h - 1) % 12 + 1}:{mm} {'am' if h < 12 else 'pm'}" for h in range(7, 24) for mm in ("00", "15", "30", "45")]
    P.append(std("Day-of timeline 1", table(["TIME", "WHAT", "WHO", "WHERE"], ["13%", "45%", "20%", "22%"], 27, first=hours)))
    P.append(std("Day-of timeline 2", table(["TIME", "WHAT", "WHO", "WHERE"], ["13%", "45%", "20%", "22%"], 27, first=hours[int((BH - 22) // 28):])))
    P.append(std("Vendor arrivals", table(["VENDOR", "CONTACT", "PHONE", "ARRIVES", "SET UP WHERE", "TIP"], ["20%", "18%", "17%", "12%", "21%", "12%"], 30, first=VENDORS)))
    kit = ["Safety pins", "Sewing kit", "Fashion tape", "Stain remover pen", "Lint roller", "Tissues", "Blotting papers", "Lipstick + powder", "Bobby pins", "Hairspray", "Deodorant",
           "Pain relievers", "Plasters / band-aids", "Antacids", "Mints", "Snacks + water", "Phone charger", "Scissors", "Super glue", "Umbrella", "Flat shoes", "Clear nail polish", "Hand cream", "Cash"]
    P.append(std("Emergency kit", f'<div class="g2" style="height:100%"><div class="box">{checks(kit[:12], 30, 4)}</div><div class="box">{checks(kit[12:], 30, 4)}</div></div>'))
    P.append(std("Day bag + delivery list", f'<div class="g2" style="height:100%"><div class="box"><div class="lab">PACK FOR THE DAY</div>{checks(["Rings", "Marriage licence", "Vows", "Outfit + accessories", "Shoes", "Tip envelopes", "Emergency kit", "Phone + charger", "Toasting glasses", "Cake knife + server", "Going-away outfit", "Overnight bag"], 28, 6)}</div>'
                 f'<div class="box"><div class="lab">TAKE TO THE VENUE</div>{checks(["Guest book + pens", "Card box", "Place cards", "Seating chart", "Table numbers", "Signs", "Favours", "Decor", "Candles + lighter", "Photos display", "Welcome bags", "Wedding party gifts"], 28, 6)}</div></div>'))
    return P


def event_pages():
    P = [divider("Celebrations", "Engagement party · shower · bachelorette / bachelor · rehearsal dinner", 13)]
    def ev(t, extra):
        return std(t, f'<div class="f"><div class="g2"><div class="box">{flds(["Date + time", "Location", "Hosted by", "Theme", "Budget", "RSVP by"])}</div>{boxl(extra, 6)}</div>'
                   + table(["GUEST", "RSVP", "GIFT", "THANK YOU SENT"], ["40%", "14%", "30%", "16%"], 25, extra=230) + "</div>")
    P.append(ev("Engagement party", "MENU + DRINKS"))
    P.append(ev("Bridal shower", "GAMES + ACTIVITIES"))
    P.append(std("Shower gift list", table(["GIFT", "FROM", "ADDRESS", "THANK YOU SENT"], ["34%", "24%", "30%", "12%"], 27), "CELEBRATIONS"))
    P.append(ev("Bachelorette / bachelor", "ITINERARY"))
    P.append(std("Party weekend plan", f'<div class="g3" style="height:100%">' + "".join(f'<div class="box"><div class="lab">{d}</div>{lines(nfill(BH - 40))}</div>' for d in ("DAY 1", "DAY 2", "DAY 3")) + "</div>", "CELEBRATIONS"))
    P.append(ev("Rehearsal dinner", "MENU + TOASTS"))
    P.append(std("Rehearsal plan", f'<div class="f"><div class="box">{flds(["Rehearsal time + place", "Officiant / coordinator", "Who must attend"])}</div>' + table(["STEP", "WHO", "NOTES"], ["40%", "25%", "35%"], 27, extra=110, first=["Arrive + welcome", "Walk through processional", "Positions at the altar", "Readings + vows (short)", "Ring hand-off", "Recessional", "Questions", "Head to dinner"]) + "</div>", "CELEBRATIONS"))
    P.append(ev("After-party / brunch", "PLAN"))
    return P


def extra_pages():
    P = [divider("Details", "Stationery · favours · transport · gifts · thank-you notes", 14)]
    P.append(std("Stationery", table(["ITEM", "QTY", "SUPPLIER", "ORDERED", "PROOF OK", "SENT / READY", "COST"], ["24%", "8%", "20%", "12%", "12%", "12%", "12%"], 30, first=["Save the dates", "Invitations", "RSVP cards", "Details cards", "Envelopes + postage", "Programmes", "Menus", "Place cards", "Table numbers", "Welcome sign", "Seating chart", "Thank-you cards", "Stamps"])))
    P.append(std("Favours + gifts to give", table(["FOR", "GIFT", "QTY", "ORDERED", "COST"], ["24%", "36%", "10%", "14%", "16%"], 30, first=["Guests (favours)", "Bridesmaids", "Groomsmen", "Parents", "Flower girl / ring bearer", "Officiant", "Each other", "Hosts / helpers"])))
    P.append(std("Transport", f'<div class="f">' + table(["WHO", "FROM", "TO", "PICK-UP", "COMPANY / DRIVER", "PHONE"], ["18%", "18%", "18%", "12%", "20%", "14%"], 30, 10) + boxl("PARKING + SHUTTLE NOTES", nfill(BH - 360)) + "</div>"))
    for i in range(2):
        P.append(std(f"Gift + registry tracker {i + 1}", table(["FROM", "GIFT", "REGISTRY?", "RECEIVED", "THANK YOU SENT"], ["26%", "36%", "12%", "12%", "14%"], 26)))
    for i in range(4):
        P.append(std(f"Thank-you notes {i + 1}", table(["NAME", "FOR", "ADDRESS", "WRITTEN", "SENT"], ["22%", "24%", "34%", "10%", "10%"], 26)))
    return P


def honeymoon_pages():
    P = [divider("Honeymoon", "Plan · itinerary · packing · budget", 15)]
    P.append(std("Honeymoon plan", f'<div class="f"><div class="g2"><div class="box">{flds(["Destination", "Dates", "Flights", "Hotel 1", "Hotel 2", "Car / transfers", "Passports valid until", "Travel insurance"])}</div>{boxl("DREAM LIST", 9)}</div>' + boxl("BOOKINGS + CONFIRMATION NUMBERS", nfill(BH - 300 - 40)) + "</div>"))
    for i in (1, 2):
        P.append(std(f"Itinerary {i}", '<div class="g2" style="height:100%;grid-template-rows:repeat(2,1fr)">' + "".join(f'<div class="box"><div class="lab">DAY {(i - 1) * 4 + d} · DATE ______</div>{lines(nfill(BH / 2 - 50))}</div>' for d in range(1, 5)) + "</div>"))
    P.append(std("Honeymoon packing", f'<div class="g2" style="height:100%"><div class="box"><div class="lab">ESSENTIALS</div>{checks(["Passports + ID", "Tickets + bookings", "Cards + cash", "Phone + chargers", "Adapter", "Medications", "Sunscreen", "Toiletries", "Glasses / contacts", "Camera"], 27, 10)}</div><div class="box"><div class="lab">CLOTHES</div>{checks([], 27, nfill(BH - 40, 28))}</div></div>'))
    P.append(std("Honeymoon budget", table(["ITEM", "BUDGET", "ACTUAL", "PAID"], ["46%", "18%", "18%", "18%"], 28, first=["Flights", "Hotel", "Transfers / car", "Food + drink", "Activities", "Travel insurance", "Souvenirs", "Tips", "Extras"])))
    return P


def after_pages():
    P = [divider("Notes + more", "Name change · notes · inspiration", 16)]
    P.append(std("Name change checklist", f'<div class="g2" style="height:100%"><div class="box">{checks(["Certified copies of marriage certificate", "Social Security card", "Driver\'s licence / ID", "Passport", "Bank accounts", "Credit cards", "Employer + payroll", "Health insurance", "Car title + insurance", "Voter registration"], 30, 6)}</div>'
                 f'<div class="box">{checks(["Mortgage / lease", "Utilities", "Phone provider", "Doctors + dentist", "Post office", "Email + social media", "Memberships", "Airline loyalty", "Will + beneficiaries", "Professional licences"], 30, 6)}</div></div>', "AFTER"))
    for i in range(10):
        P.append(std(f"Notes", f'<div class="box" style="height:100%">{lines(nfill(BH - 20, 26), 26)}</div>', "NOTES"))
    for i in range(4):
        P.append(std(f"Inspiration", f'<div class="g2" style="height:100%;grid-template-rows:1fr 1fr">' + "".join(f'<div style="border:1px dashed {GOLD};background:#fff;display:flex;align-items:flex-end;padding:6pt"><div class="lab" style="color:{MUTE}">PASTE / SKETCH</div></div>' for _ in range(4)) + "</div>", "INSPIRATION"))
    return P


SECS = [("Start", "story, glance, vision, priorities"), ("Budget", "overview, expense log, payments"), ("Checklist", "12 pre-written timeline pages"), ("Calendar", "Jan 2027 - Jun 2028"),
        ("Vendors", "questions, compare, booked"), ("Guests", "250 guests, RSVP, meals"), ("Wedding party", "contacts, attire, jobs"), ("Attire", "dress, suits, fittings"),
        ("Ceremony", "order of service, readings, vows"), ("Reception", "timeline, music, menu, seating"), ("Photos", "pre-written shot list"), ("Day of", "timeline, kit, day bag"),
        ("Celebrations", "parties, shower, rehearsal"), ("Details", "stationery, gifts, thank-yous"), ("Honeymoon", "plan, itinerary, packing"), ("Notes + more", "name change, notes")]


def build(out_dir, size):
    global BH
    ph = {"letter": 11, "a4": 11.69}[size]
    BH = int((ph - 1.38 - 0.55) * 96)
    pages = [cover(), divider("Start", "Our story · at a glance · vision · priorities · contacts", 1)]
    pages += start_pages() + budget_pages() + checklist_pages() + calendar_pages() + vendor_pages() + guest_pages() + party_pages() + attire_pages()
    pages += ceremony_pages() + reception_pages() + photo_pages() + dayof_pages() + event_pages() + extra_pages() + honeymoon_pages() + after_pages()
    name = f"wedding-planner-printable-{'US-Letter' if size == 'letter' else 'A4'}.pdf"
    out = pathlib.Path(out_dir) / name
    render(CSS, pages, size, str(out))
    print(out, len(pages), "pages", out.stat().st_size // 1024, "KB")
    return len(pages)


if __name__ == "__main__":
    o = pathlib.Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=True)
    for s in ("letter", "a4"): build(o, s)
