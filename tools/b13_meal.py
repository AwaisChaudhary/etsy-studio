"""2027 Meal Planner Printable Binder (batch 13, lane b): 43 pages, US Letter + A4.
12 dated 2027 monthly dinner calendars, 3 weekly planner styles, meal prep plan, daily planner, 2 grocery lists, pantry staples checklist,
pantry / fridge & freezer / spice inventories, grocery budget, takeout tracker, family favourites, 100 dinner ideas, 4-week dinner rotation,
theme nights, leftovers + freezer meal logs, 3 recipe layouts + 4x6 recipe cards, recipes to try, kids lunchbox planner, holiday meal planner
+ cooking timeline, kitchen conversions and safe cooking temperatures (USDA minimums). All artwork drawn here (SVG/CSS)."""
import calendar, sys
sys.path.insert(0, ".")
from render import render

INK, TOM, OLV, CRM, MUS, SAGE, MUTE, LINE = "#2d2a26", "#d0573a", "#6f7d3c", "#fbf6ec", "#e3a23b", "#a9b88a", "#8a847b", "#d9cfbf"
CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: Poppins, sans-serif; color: #2d2a26; }
.page { width: var(--pw); height: var(--ph); position: relative; overflow: hidden; page-break-after: always; background: #fbf6ec; contain: strict; }
.serif { font-family: Lora, serif; }
.h { position: absolute; left: 0.55in; right: 0.55in; top: 0.42in; display: flex; align-items: flex-end; justify-content: space-between; border-bottom: 2px solid #2d2a26; padding-bottom: 6pt; }
.h .t { font-family: Lora, serif; font-style: italic; font-weight: 700; font-size: 27pt; line-height: 1; }
.h .k { font-size: 7.5pt; letter-spacing: .3em; color: #d0573a; font-weight: 600; margin-bottom: 3pt; }
.h .r { font-size: 8pt; color: #8a847b; text-align: right; line-height: 1.5; }
.b { position: absolute; left: 0.55in; right: 0.55in; top: 1.32in; bottom: 0.55in; }
.foot { position: absolute; bottom: 0.2in; left: 0; right: 0; text-align: center; font-size: 6.5pt; color: #b2a998; letter-spacing: .16em; }
table { border-collapse: collapse; width: 100%; table-layout: fixed; }
td, th { border: 1px solid #d9cfbf; font-size: 8.5pt; padding: 2pt 5pt; text-align: left; vertical-align: top; }
th { background: #efe6d6; color: #6f7d3c; font-size: 7.2pt; letter-spacing: .12em; font-weight: 600; vertical-align: middle; }
.lab { font-size: 7.2pt; letter-spacing: .16em; color: #6f7d3c; font-weight: 600; }
.ln { border-bottom: 1px solid #d9cfbf; }
.card { background: #fff; border: 1px solid #e3d9c8; border-radius: 8px; padding: 8pt 10pt; }
.chk { width: 9pt; height: 9pt; border: 1.2px solid #6f7d3c; border-radius: 2px; display: inline-block; vertical-align: -1pt; margin-right: 5pt; flex: none; }
.cols { display: flex; gap: 0.18in; }
.grid { display: grid; gap: 0.12in; }
svg { display: block; }
"""


def tomato(x, y, s=1, rot=0):
    return (f'<svg style="position:absolute;left:{x}in;top:{y}in;width:{.8 * s}in;height:{.8 * s}in;transform:rotate({rot}deg)" viewBox="0 0 100 100">'
            f'<ellipse cx="50" cy="56" rx="40" ry="35" fill="{TOM}"/><ellipse cx="36" cy="45" rx="9" ry="6" fill="#fff" opacity=".35"/>'
            f'<path d="M50 24 l-14 -6 l10 10 l-16 2 l17 5 l-6 12 l9 -10 l9 10 l-6 -12 l17 -5 l-16 -2 l10 -10 z" fill="{OLV}"/>'
            f'<path d="M50 24 q2 -10 8 -14" stroke="{OLV}" stroke-width="4" fill="none" stroke-linecap="round"/></svg>')


def lemon(x, y, s=1, rot=0):
    return (f'<svg style="position:absolute;left:{x}in;top:{y}in;width:{.9 * s}in;height:{.7 * s}in;transform:rotate({rot}deg)" viewBox="0 0 120 90">'
            f'<path d="M14 45 C14 20 40 8 62 8 C88 8 106 24 108 45 C106 66 88 82 62 82 C40 82 14 70 14 45 Z" fill="{MUS}"/>'
            f'<path d="M14 45 l-8 -3 l0 6 z M108 45 l8 -3 l0 6 z" fill="{MUS}"/><ellipse cx="46" cy="30" rx="14" ry="6" fill="#fff" opacity=".35"/>'
            f'<path d="M70 10 q14 -12 34 -6 q-12 16 -34 6z" fill="{OLV}"/></svg>')


def leaf(x, y, s=1, rot=0, col=SAGE):
    lv = "".join(f'<ellipse cx="{10 + i * 15}" cy="{-7 if i % 2 else 7}" rx="10" ry="4.5" fill="{col}" transform="rotate({-28 if i % 2 else 28} {10 + i * 15} {-7 if i % 2 else 7})"/>' for i in range(5))
    return (f'<svg style="position:absolute;left:{x}in;top:{y}in;width:{1.15 * s}in;height:{.42 * s}in;transform:rotate({rot}deg)" viewBox="-4 -16 92 32">'
            f'<path d="M0 0 Q42 -4 84 0" stroke="{OLV}" stroke-width="1.6" fill="none"/>{lv}</svg>')


def whisk(x, y, s=1, rot=0):
    loops = "".join(f'<path d="M50 70 C{50 - w} 40 {50 - w} 8 50 6 C{50 + w} 8 {50 + w} 40 50 70" fill="none" stroke="{INK}" stroke-width="2.2"/>' for w in (6, 14, 22))
    return (f'<svg style="position:absolute;left:{x}in;top:{y}in;width:{.5 * s}in;height:{1.3 * s}in;transform:rotate({rot}deg)" viewBox="0 0 100 260">'
            f'{loops}<rect x="44" y="68" width="12" height="150" rx="6" fill="{TOM}"/></svg>')


def head(t, k="MEAL PLANNER 2027", r=""):
    return f'<div class="h"><div><div class="k">{k}</div><div class="t">{t}</div></div><div class="r">{r}</div></div>'


def page(body, foot="2027 MEAL PLANNER"):
    return f'<div class="page">{body}<div class="foot">PURL &amp; PAPER · {foot}</div></div>'


def rows(n, h=0.3):
    return "".join(f'<div class="ln" style="height:{h}in"></div>' for _ in range(n))


def table(cols, n, h=0.3, widths=None, first=None):
    w = "".join(f'<col style="width:{x}">' for x in widths) if widths else ""
    th = "".join(f"<th>{c}</th>" for c in cols)
    body = ""
    for i in range(n):
        f = first[i] if first and i < len(first) else ""
        body += f'<tr style="height:{h}in"><td style="font-weight:600;color:{OLV};font-size:8pt">{f}</td>' + "<td></td>" * (len(cols) - 1) + "</tr>"
    return f"<table>{w}<tr>{th}</tr>{body}</table>"


DAYS = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"]


def cover():
    chips = ["12 dated 2027 months", "3 weekly styles", "Grocery lists", "Pantry inventory", "100 dinner ideas", "Recipe cards"]
    ch = "".join(f'<div style="border:1.5px solid {OLV};border-radius:20px;padding:4pt 11pt;font-size:9pt;color:{OLV};font-weight:600;background:#fff">{c}</div>' for c in chips)
    wk = "".join(f'<div style="display:flex;border-bottom:1px solid {LINE};height:0.34in;align-items:center"><div style="width:0.55in;font-size:7pt;font-weight:600;color:{TOM};letter-spacing:.1em">{d[:3]}</div>'
                 f'<div style="font-family:Lora;font-style:italic;font-size:11pt">{m}</div></div>' for d, m in zip(DAYS, ["Lemon herb chicken", "Taco night", "Tomato basil soup", "Sheet pan gnocchi",
                                                                                                                             "Homemade pizza", "Slow cooker chili", "Roast + veg"]))
    card = (f'<div style="position:absolute;left:1.55in;right:1.55in;top:5.2in;background:#fff;border-radius:12px;padding:0.22in 0.3in;box-shadow:0 8px 22px rgba(45,42,38,.14);transform:rotate(-1.5deg)">'
            f'<div class="lab" style="margin-bottom:4pt">THIS WEEK\'S DINNERS</div>{wk}</div>')
    return page(f'{tomato(0.55, 0.55, 1.3, -12)}{lemon(6.5, 0.7, 1.3, 18)}{leaf(0.4, 9.2, 1.6, -8)}{leaf(6.3, 9.3, 1.6, 188)}{whisk(7.3, 4.6, 1.2, 20)}'
                f'<div style="position:absolute;left:0;right:0;top:1.55in;text-align:center"><div style="font-size:9pt;letter-spacing:.4em;color:{TOM};font-weight:600">PRINTABLE · 43 PAGES</div>'
                f'<div class="serif" style="font-size:58pt;font-style:italic;font-weight:700;line-height:.95;margin-top:10pt">Meal Planner</div>'
                f'<div style="font-size:30pt;font-weight:700;color:{OLV};letter-spacing:.2em;margin-top:4pt">2027</div>'
                f'<div style="display:flex;flex-wrap:wrap;gap:6pt;justify-content:center;margin:14pt 0.9in 0">{ch}</div></div>{card}', "PRINT WHAT YOU NEED, AS OFTEN AS YOU LIKE")


def howto():
    steps = [("Pick your style", "Monthly calendar for the big picture, a weekly planner for the details. Most families use the dinner-only week + grocery list."),
             ("Shop your kitchen first", "Check the pantry, fridge and freezer pages before you write the grocery list. Use it up, waste less, spend less."),
             ("Plan around your week", "Busy nights get slow cooker or leftovers. Theme nights and the 4-week rotation make planning a 5-minute job."),
             ("Keep the winners", "Every hit goes on Family Favourites and a recipe card, so next month's plan writes itself.")]
    st = "".join(f'<div class="card" style="display:flex;gap:10pt;margin-bottom:0.12in"><div class="serif" style="font-size:26pt;font-weight:700;color:{TOM};line-height:1;width:0.4in">{i + 1}</div>'
                 f'<div><div style="font-weight:600;font-size:11pt">{a}</div><div style="font-size:9pt;color:#5c564d;margin-top:2pt">{b}</div></div></div>' for i, (a, b) in enumerate(steps))
    inside = ["Meal planning goals", "Monthly planners Jan-Dec 2027", "Weekly: breakfast-lunch-dinner", "Weekly: dinners + grocery list", "Weekly: family planner", "Meal prep plan",
              "Daily planner", "Grocery list by section", "Grocery list with prices", "Pantry staples checklist", "Pantry inventory", "Fridge & freezer inventory",
              "Spice inventory", "Grocery budget tracker", "Takeout tracker", "Family favourites", "100 dinner ideas", "4-week dinner rotation", "Theme nights",
              "Leftovers log", "Freezer meals log", "Recipe pages (3 layouts)", "Recipe cards 4x6", "Recipes to try", "Kids lunchbox planner", "Holiday meal planner",
              "Cooking timeline", "Kitchen conversions", "Safe cooking temperatures"]
    ins = "".join(f'<div style="font-size:8.6pt;padding:2.4pt 0;border-bottom:1px dotted {LINE}">{x}</div>' for x in inside)
    return page(head("How to use it", r="Print at 100% · US Letter or A4<br>Print any page as many times as you like") +
                f'<div class="b cols"><div style="flex:1.15">{st}<div style="font-size:8.5pt;color:{MUTE};margin-top:6pt">Tip: slip the pages into sheet protectors and use a dry-erase pen on the weekly planner, then re-use it every week.</div></div>'
                f'<div style="flex:1" class="card"><div class="lab" style="margin-bottom:5pt">WHAT\'S INSIDE</div>{ins}</div></div>')


def goals():
    box = lambda t, h: f'<div class="card" style="height:{h}in"><div class="lab">{t}</div></div>'
    habits = "".join(f'<div style="display:flex;align-items:center;font-size:9pt;height:0.3in;border-bottom:1px solid {LINE}"><span class="chk"></span>{x}</div>' for x in
                     ["Plan meals every week", "Cook at home ___ nights a week", "Try a new recipe each month", "Pack lunches", "Eat more vegetables", "Drink more water", "Cut food waste", "", ""])
    return page(head("My 2027 meal goals") + f'<div class="b"><div class="grid" style="grid-template-columns:1fr 1fr">{box("WHY I WANT TO PLAN MEALS", 1.45)}{box("WHAT USUALLY GETS IN THE WAY", 1.45)}'
                f'{box("MONTHLY GROCERY BUDGET", 0.9)}{box("TAKEOUT BUDGET", 0.9)}</div>'
                f'<div class="cols" style="margin-top:0.12in"><div class="card" style="flex:1"><div class="lab">HABITS TO BUILD</div>{habits}</div>'
                f'<div style="flex:1;display:flex;flex-direction:column;gap:0.12in">{box("NEW FOODS / CUISINES TO TRY", 1.4)}{box("RECIPES TO MASTER THIS YEAR", 1.4)}</div></div>'
                f'<div class="card" style="margin-top:0.12in;height:1.25in"><div class="lab">MY KITCHEN WORD FOR 2027</div></div></div>')


def month(m):
    cal = calendar.Calendar(firstweekday=6).monthdatescalendar(2027, m)
    name = calendar.month_name[m]
    hd = "".join(f'<th style="text-align:center">{d}</th>' for d in ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"])
    h = 6.1 / len(cal)
    trs = ""
    for wk in cal:
        trs += f'<tr style="height:{h:.2f}in">' + "".join(
            f'<td style="{"background:#f4eee3;color:#c9bfae" if d.month != m else ""}"><div style="font-weight:700;font-size:10pt;color:{TOM if d.month == m else "#c9bfae"}">{d.day}</div></td>' for d in wk) + "</tr>"
    side = (f'<div class="cols" style="margin-top:0.14in"><div class="card" style="flex:1;height:1.45in"><div class="lab">NEW RECIPES TO TRY</div></div>'
            f'<div class="card" style="flex:1;height:1.45in"><div class="lab">STOCK UP / BULK BUYS</div></div>'
            f'<div class="card" style="flex:.8;height:1.45in"><div class="lab">GROCERY BUDGET</div><div style="font-size:8.5pt;margin-top:8pt;line-height:2.1">Budget $______<br>Spent $______<br>Left $______</div></div></div>')
    return page(head(name, r=f"Write one dinner in each day<br>{name} 2027") + f'<div class="b"><table><tr>{hd}</tr>{trs}</table>{side}</div>')


def weekly_bld():
    cols = ["", "BREAKFAST", "LUNCH", "DINNER", "SNACKS"]
    t = table(cols, 7, 0.86, ["13%", "21.75%", "21.75%", "21.75%", "21.75%"], [d[:3] for d in DAYS])
    return page(head("Weekly meal planner", r="Week of ____________") + f'<div class="b">{t}<div class="cols" style="margin-top:0.12in">'
                f'<div class="card" style="flex:1;height:1.45in"><div class="lab">PREP AHEAD</div></div><div class="card" style="flex:1;height:1.45in"><div class="lab">NOTES</div></div></div></div>')


def weekly_dinner():
    days = "".join(f'<div style="display:flex;border-bottom:1px solid {LINE};height:0.98in"><div style="width:0.7in;padding-top:6pt"><div style="font-size:8pt;font-weight:700;color:{TOM};letter-spacing:.12em">{d[:3]}</div>'
                   f'<div style="font-size:7pt;color:{MUTE}">___/___</div></div><div style="flex:1;padding-top:6pt"><div class="lab" style="font-size:6pt;color:#b2a998">DINNER</div></div></div>' for d in DAYS)
    secs = ["PRODUCE", "MEAT & FISH", "DAIRY & EGGS", "PANTRY", "FROZEN", "OTHER"]
    gl = "".join(f'<div class="lab" style="margin-top:7pt;color:{TOM}">{s}</div>' + "".join(f'<div style="display:flex;align-items:center;height:0.205in;border-bottom:1px solid {LINE}"><span class="chk" style="width:7pt;height:7pt"></span></div>' for _ in range(5)) for s in secs)
    return page(head("Dinners this week", r="Week of ____________") + f'<div class="b cols"><div style="flex:1.35">{days}</div><div class="card" style="flex:1"><div class="lab">GROCERY LIST</div>{gl}</div></div>')


def weekly_family():
    cols = ["", "WHAT'S ON", "DINNER", "WHO COOKS", "PREP / THAW"]
    t = table(cols, 7, 0.82, ["11%", "24%", "30%", "13%", "22%"], [d[:3] for d in DAYS])
    return page(head("Family week planner", r="Week of ____________") + f'<div class="b">{t}<div class="cols" style="margin-top:0.12in">'
                f'<div class="card" style="flex:1;height:1.7in"><div class="lab">LUNCHBOX IDEAS</div></div><div class="card" style="flex:1;height:1.7in"><div class="lab">LEFTOVERS PLAN</div></div>'
                f'<div class="card" style="flex:1;height:1.7in"><div class="lab">TO BUY</div></div></div></div>')


def prep():
    t1 = table(["RECIPE / COMPONENT", "BATCH SIZE", "CONTAINERS", "FRIDGE / FREEZER", "USE BY"], 10, 0.34, ["36%", "14%", "16%", "18%", "16%"])
    chk = "".join(f'<div style="display:flex;align-items:center;font-size:9pt;height:0.29in;border-bottom:1px solid {LINE}"><span class="chk"></span>{x}</div>' for x in
                  ["Wash + chop vegetables", "Cook grains (rice, quinoa, pasta)", "Roast a tray of veg", "Cook protein", "Make a sauce or dressing", "Portion snacks", "Boil eggs", "", ""])
    return page(head("Meal prep plan", r="Prep day ____________") + f'<div class="b">{t1}<div class="cols" style="margin-top:0.14in"><div class="card" style="flex:1"><div class="lab">PREP CHECKLIST</div>{chk}</div>'
                f'<div style="flex:1;display:flex;flex-direction:column;gap:0.12in"><div class="card" style="height:1.4in"><div class="lab">ORDER OF WORK</div></div>'
                f'<div class="card" style="height:1.3in"><div class="lab">SHOPPING FOR PREP</div></div></div></div></div>')


def daily():
    meals = "".join(f'<div class="card" style="height:1.05in;margin-bottom:0.1in"><div class="lab">{m}</div></div>' for m in ["BREAKFAST", "LUNCH", "DINNER", "SNACKS"])
    water = "".join(f'<svg width="22" height="30" viewBox="0 0 22 30" style="display:inline-block;margin-right:4pt"><path d="M3 3 h16 l-2 24 h-12 z" fill="#fff" stroke="{OLV}" stroke-width="1.6"/></svg>' for _ in range(8))
    return page(head("Daily meal planner", r="Date ____________") + f'<div class="b cols"><div style="flex:1.4">{meals}</div><div style="flex:1;display:flex;flex-direction:column;gap:0.1in">'
                f'<div class="card"><div class="lab">WATER</div><div style="margin-top:6pt">{water}</div></div><div class="card" style="height:1.5in"><div class="lab">TO PREP FOR TOMORROW</div></div>'
                f'<div class="card" style="height:1.4in"><div class="lab">HOW I FELT / ENERGY</div></div><div class="card" style="flex:1"><div class="lab">NOTES</div></div></div></div>')


def grocery():
    secs = [("PRODUCE", 10), ("MEAT & FISH", 6), ("DAIRY & EGGS", 6), ("BAKERY", 4), ("PANTRY & CANS", 10), ("FROZEN", 6), ("DRINKS & SNACKS", 6), ("HOUSEHOLD", 6)]
    col = lambda ss: "".join(f'<div class="card" style="margin-bottom:0.1in;padding:6pt 10pt"><div class="lab" style="color:{TOM}">{s}</div>' + "".join(
        f'<div style="display:flex;align-items:center;height:0.215in;border-bottom:1px solid {LINE}"><span class="chk" style="width:7pt;height:7pt"></span></div>' for _ in range(n)) + "</div>" for s, n in ss)
    return page(head("Grocery list", r="Store ____________<br>Date ____________") + f'<div class="b cols"><div style="flex:1">{col(secs[:4])}</div><div style="flex:1">{col(secs[4:])}</div></div>')


def grocery_price():
    t = table(["", "ITEM", "QTY", "EST. $", "ACTUAL $"], 26, 0.27, ["6%", "52%", "12%", "15%", "15%"])
    return page(head("Grocery list + budget", r="Budget $________<br>Store ____________") + f'<div class="b">{t}<div style="display:flex;justify-content:flex-end;gap:0.3in;margin-top:8pt;font-size:9.5pt;font-weight:600">'
                f'<div>ESTIMATED $________</div><div>SPENT $________</div><div style="color:{TOM}">SAVED $________</div></div></div>')


STAPLES = {"BAKING": ["All-purpose flour", "Sugar", "Brown sugar", "Baking powder", "Baking soda", "Vanilla extract", "Cocoa powder", "Chocolate chips", "Yeast", "Cornstarch"],
           "GRAINS & PASTA": ["Rice", "Spaghetti", "Short pasta", "Oats", "Quinoa", "Breadcrumbs", "Tortillas", "Noodles", "Couscous", "Crackers"],
           "CANS & JARS": ["Chopped tomatoes", "Tomato paste", "Passata / sauce", "Black beans", "Chickpeas", "Kidney beans", "Tuna", "Coconut milk", "Stock / broth", "Peanut butter"],
           "OILS & SAUCES": ["Olive oil", "Neutral oil", "Vinegar", "Soy sauce", "Mustard", "Ketchup", "Mayonnaise", "Hot sauce", "Honey", "Salsa"],
           "FRIDGE BASICS": ["Eggs", "Milk", "Butter", "Cheese", "Yogurt", "Garlic", "Onions", "Lemons", "Carrots", "Potatoes"],
           "FREEZER": ["Frozen peas", "Frozen berries", "Mixed veg", "Chicken", "Ground meat", "Fish fillets", "Bread", "Puff pastry", "Ice cream", "Stock cubes"]}


def staples():
    blocks = "".join(f'<div class="card" style="padding:6pt 10pt"><div class="lab" style="color:{TOM}">{k}</div>' + "".join(
        f'<div style="display:flex;align-items:center;font-size:8.6pt;height:0.235in;border-bottom:1px solid {LINE}"><span class="chk"></span><span style="flex:1">{x}</span><span class="chk"></span></div>' for x in v) + "</div>" for k, v in STAPLES.items())
    return page(head("Pantry staples checklist", r="First box: have it · second box: buy it") + f'<div class="b"><div class="grid" style="grid-template-columns:1fr 1fr 1fr">{blocks}</div>'
                f'<div class="card" style="margin-top:0.12in;height:1.1in"><div class="lab">MY OTHER STAPLES</div></div></div>')


def pantry():
    return page(head("Pantry inventory", r="Updated ____________") + '<div class="b">' + table(["ITEM", "WHERE", "QTY", "BEST BY", "RESTOCK?"], 27, 0.3, ["40%", "16%", "12%", "17%", "15%"]) + "</div>")


def fridge():
    t = lambda tt: f'<div style="flex:1"><div class="lab" style="color:{TOM};margin-bottom:4pt">{tt}</div>' + table(["ITEM", "ADDED", "USE BY"], 26, 0.29, ["52%", "24%", "24%"]) + "</div>"
    return page(head("Fridge & freezer inventory", r="Updated ____________") + f'<div class="b cols">{t("FRIDGE")}{t("FREEZER")}</div>')


SPICES = ["Allspice", "Basil", "Bay leaves", "Black pepper", "Cajun seasoning", "Cardamom", "Cayenne", "Chili flakes", "Chili powder", "Chives", "Cinnamon", "Cloves",
          "Coriander", "Cumin", "Curry powder", "Dill", "Fennel seed", "Garam masala", "Garlic powder", "Ginger", "Italian seasoning", "Mustard powder", "Nutmeg", "Onion powder",
          "Oregano", "Paprika", "Smoked paprika", "Parsley", "Peppercorns", "Poultry seasoning", "Pumpkin spice", "Rosemary", "Sage", "Salt", "Sea salt flakes", "Sesame seeds",
          "Star anise", "Taco seasoning", "Tarragon", "Thyme", "Turmeric", "Vanilla bean", "Za'atar", "Everything bagel", "", "", "", ""]


def spices():
    cells = "".join(f'<div style="display:flex;align-items:center;font-size:8.6pt;height:0.3in;border-bottom:1px solid {LINE}"><span class="chk"></span><span style="flex:1">{x}</span>'
                    f'<span style="width:0.55in;border-left:1px solid {LINE};height:100%"></span></div>' for x in SPICES)
    return page(head("Spice inventory", r="Tick what you have · note refill date") + f'<div class="b"><div class="grid" style="grid-template-columns:1fr 1fr 1fr;column-gap:0.22in;row-gap:0">{cells}</div></div>')


def budget():
    t = table(["WEEK", "STORE", "PLANNED $", "SPENT $", "+ / -"], 20, 0.31, ["14%", "38%", "16%", "16%", "16%"], ["WK 1", "", "", "", "WK 2", "", "", "", "WK 3", "", "", "", "WK 4", "", "", "", "WK 5"])
    mon = "".join(f'<div style="display:flex;justify-content:space-between;font-size:8.5pt;height:0.27in;align-items:center;border-bottom:1px solid {LINE}"><span>{m}</span><span style="color:{MUTE}">$______</span></div>' for m in calendar.month_abbr[1:])
    return page(head("Grocery budget tracker", r="Month ____________<br>Budget $________") + f'<div class="b cols"><div style="flex:2.1">{t}</div><div class="card" style="flex:1"><div class="lab">YEAR AT A GLANCE</div>{mon}'
                f'<div class="lab" style="margin-top:10pt">2027 TOTAL</div><div style="font-size:9pt;margin-top:4pt">$__________</div></div></div>')


def takeout():
    t = table(["DATE", "PLACE", "WHAT WE ORDERED", "COST", "★"], 26, 0.29, ["13%", "27%", "38%", "12%", "10%"])
    return page(head("Takeout & eating out", r="Month ____________<br>Budget $________") + f'<div class="b">{t}<div style="text-align:right;font-size:9.5pt;font-weight:600;margin-top:8pt">MONTH TOTAL $________</div></div>')


def favourites():
    cats = ["BREAKFAST", "LUNCH", "WEEKNIGHT DINNERS", "WEEKEND DINNERS", "SIDES & SALADS", "SOUPS", "DESSERTS & BAKES", "SNACKS"]
    blocks = "".join(f'<div class="card" style="padding:6pt 10pt"><div class="lab" style="color:{TOM}">{c}</div>{rows(7, 0.25)}</div>' for c in cats)
    return page(head("Family favourites", r="The meals everyone actually eats") + f'<div class="b"><div class="grid" style="grid-template-columns:1fr 1fr">{blocks}</div></div>')


IDEAS = {"CHICKEN": ["Lemon herb roast chicken", "Chicken fajitas", "Honey garlic drumsticks", "Chicken tikka-style curry", "Creamy chicken pasta", "Chicken stir-fry",
                     "Chicken pot pie", "BBQ chicken wraps", "Chicken & rice bake", "Teriyaki chicken bowls", "Chicken Caesar wraps", "Crispy oven chicken strips"],
         "BEEF & PORK": ["Spaghetti bolognese", "Beef tacos", "Shepherd's pie", "Beef & broccoli", "Meatball subs", "Chili con carne", "Pork chops & apples",
                         "Sloppy joes", "Burrito bowls", "Pulled pork sliders", "Beef stew", "Sausage & peppers"],
         "FISH": ["Salmon & greens", "Fish tacos", "Tuna pasta bake", "Garlic butter shrimp", "Fish & chips (oven)", "Shrimp fried rice", "Baked cod & potatoes", "Salmon rice bowls", "Tuna melts", "Shrimp tacos", "Teriyaki salmon", "Crab cakes"],
         "VEGETARIAN": ["Veggie lasagne", "Black bean burgers", "Chickpea curry", "Shakshuka", "Margherita pizza", "Lentil bolognese", "Stuffed peppers", "Veggie stir-fry",
                        "Mac & cheese", "Bean & cheese quesadillas", "Mushroom risotto", "Halloumi traybake"],
         "SOUP & SLOW COOKER": ["Tomato soup & grilled cheese", "Chicken noodle soup", "Minestrone", "Potato leek soup", "Slow cooker pot roast", "Slow cooker carnitas",
                                "Butternut squash soup", "Beef & barley soup", "Slow cooker chicken chili", "French onion soup", "Split pea soup", "Taco soup"],
         "PASTA & NOODLES": ["Pesto pasta", "Baked ziti", "Carbonara", "Pad thai-style noodles", "Sesame noodles", "One-pot cheesy pasta", "Lemon ricotta pasta",
                             "Tortellini soup", "Spinach & ricotta shells", "Garlic butter noodles", "Penne arrabbiata", "Shrimp scampi pasta"],
         "SHEET PAN & QUICK": ["Sheet pan sausage & veg", "Sheet pan gnocchi", "Breakfast for dinner", "Loaded baked potatoes", "Nachos night", "Fried rice",
                               "Grilled cheese & soup", "Pita pizzas", "Egg fried noodles", "Chicken quesadillas", "Build-your-own bowls", "Omelette & salad"],
         "WEEKEND": ["Roast dinner", "Homemade burgers", "Lasagne", "Paella", "Homemade pizza night", "BBQ ribs", "Fish pie", "Curry night feast", "Pancake brunch", "Tapas night", "Steak night", "Fondue night", "Sushi bowls at home", "Breakfast burritos", "Roast chicken & stuffing", "Enchilada bake"]}
assert sum(len(v) for v in IDEAS.values()) == 100, sum(len(v) for v in IDEAS.values())


def ideas():
    blocks = "".join(f'<div style="break-inside:avoid;margin-bottom:8pt"><div class="lab" style="color:{TOM};margin-bottom:2pt">{k}</div>' + "".join(
        f'<div style="display:flex;align-items:center;font-size:8.3pt;height:0.2in"><span class="chk" style="width:7pt;height:7pt"></span>{x}</div>' for x in v) + "</div>" for k, v in IDEAS.items())
    return page(head("100 dinner ideas", r="Tick the ones to try · stuck? start here") + f'<div class="b" style="column-count:3;column-gap:0.25in">{blocks}</div>')


def rotation():
    t = "".join(f'<div style="margin-bottom:0.1in"><div class="lab" style="color:{TOM};margin-bottom:3pt">WEEK {w}</div>' + table([d[:3] for d in DAYS], 1, 0.62) .replace('<td style="font-weight:600;color:#6f7d3c;font-size:8pt"></td>', "<td></td>") + "</div>" for w in range(1, 5))
    return page(head("4-week dinner rotation", r="Plan once, repeat all month") + f'<div class="b">{t}<div class="card" style="margin-top:0.06in;height:1.6in"><div class="lab">SWAPS FOR NEXT TIME</div></div></div>')


def themes():
    th = [("MEATLESS MONDAY", "Veggie curry, pasta, bean tacos"), ("TACO TUESDAY", "Tacos, burrito bowls, nachos"), ("WOK WEDNESDAY", "Stir-fry, fried rice, noodles"),
          ("THRIFTY THURSDAY", "Use up leftovers + pantry"), ("PIZZA FRIDAY", "Homemade, pita or flatbread pizza"), ("SLOW SATURDAY", "Slow cooker, roast, stew"), ("SOUP SUNDAY", "Big pot + bread, lunches sorted")]
    rws = "".join(f'<div class="card" style="display:flex;gap:12pt;align-items:center;margin-bottom:0.1in;height:0.9in"><div style="width:1.9in"><div style="font-weight:700;font-size:10.5pt;color:{TOM}">{a}</div>'
                  f'<div style="font-size:8pt;color:{MUTE}">{b}</div></div><div style="flex:1;align-self:stretch;border-left:1px solid {LINE};padding-left:10pt"><div class="lab" style="font-size:6pt">OUR IDEAS</div></div></div>' for a, b in th)
    return page(head("Theme nights", r="Rename them to suit your family") + f'<div class="b">{rws}</div>')


def leftovers():
    return page(head("Leftovers log", r="Eat it, freeze it, or plan it in") + '<div class="b">' + table(["DATE COOKED", "WHAT'S LEFT", "PORTIONS", "EAT BY", "USED FOR"], 26, 0.29, ["16%", "32%", "12%", "14%", "26%"]) + "</div>")


def freezer_meals():
    return page(head("Freezer meals", r="Label it, date it, eat it") + '<div class="b">' + table(["MEAL", "DATE MADE", "PORTIONS", "USE BY", "REHEAT HOW", "LEFT"], 26, 0.29, ["28%", "14%", "11%", "13%", "24%", "10%"]) + "</div>")


def recipe_full():
    ing = rows(16, 0.27); stp = "".join(f'<div style="display:flex;height:0.36in;border-bottom:1px solid {LINE}"><span style="width:0.25in;color:{TOM};font-weight:700;font-size:9pt;padding-top:4pt">{i + 1}</span></div>' for i in range(12))
    meta = "".join(f'<div style="flex:1;font-size:7.5pt;color:{OLV};font-weight:600;letter-spacing:.1em;border-bottom:1px solid {INK};padding-bottom:12pt">{x}</div>' for x in ["SERVES", "PREP", "COOK", "OVEN"])
    stars = "".join(f'<svg width="14" height="14" viewBox="0 0 24 24" style="display:inline-block;margin-right:3pt"><path d="M12 2l3 7 7 .6-5.3 4.7 1.7 7.2L12 17.8 5.6 21.5l1.7-7.2L2 9.6 9 9z" fill="none" stroke="{MUS}" stroke-width="1.6"/></svg>' for _ in range(5))
    return page(head("Recipe", k="FROM OUR KITCHEN", r=f"Rating {stars}") + f'<div class="b"><div style="font-size:7.5pt;color:{OLV};font-weight:600;letter-spacing:.1em;border-bottom:1px solid {INK};padding-bottom:16pt">RECIPE NAME</div>'
                f'<div style="display:flex;gap:0.16in;margin-top:0.12in">{meta}</div><div class="cols" style="margin-top:0.16in"><div class="card" style="flex:1"><div class="lab">INGREDIENTS</div>{ing}</div>'
                f'<div class="card" style="flex:1.5"><div class="lab">METHOD</div>{stp}</div></div><div class="card" style="margin-top:0.12in;height:1.0in"><div class="lab">NOTES · SWAPS · WHO LOVED IT</div></div></div>')


def recipe_two():
    one = (f'<div class="card" style="height:4.45in;margin-bottom:0.12in"><div style="display:flex;gap:0.15in"><div style="flex:2;font-size:7.5pt;color:{OLV};font-weight:600;letter-spacing:.1em;border-bottom:1px solid {INK};padding-bottom:12pt">RECIPE</div>'
           f'<div style="flex:1;font-size:7.5pt;color:{OLV};font-weight:600;letter-spacing:.1em;border-bottom:1px solid {INK};padding-bottom:12pt">SERVES / TIME</div></div>'
           f'<div class="cols" style="margin-top:8pt"><div style="flex:1"><div class="lab">INGREDIENTS</div>{rows(11, 0.29)}</div><div style="flex:1.6"><div class="lab">METHOD</div>{rows(11, 0.29)}</div></div></div>')
    return page(head("Recipes", k="FROM OUR KITCHEN") + f'<div class="b">{one}{one}</div>')


def recipe_cards():
    card = (f'<div style="width:6in;height:4in;background:#fff;outline:1px dashed rgba(0,0,0,.35);position:relative;padding:0.22in 0.28in;margin:0 auto 0.3in">'
            f'<div style="position:absolute;left:0;right:0;top:0;height:0.12in;background:{TOM}"></div>'
            f'<div style="display:flex;justify-content:space-between;margin-top:4pt"><div class="serif" style="font-style:italic;font-size:14pt;font-weight:700">Recipe</div><div style="font-size:7pt;color:{MUTE};letter-spacing:.12em">SERVES ___ · TIME ___</div></div>'
            f'<div class="cols" style="margin-top:6pt"><div style="flex:1"><div class="lab">INGREDIENTS</div>{rows(9, 0.27)}</div><div style="flex:1.5"><div class="lab">METHOD</div>{rows(9, 0.27)}</div></div>'
            f'{lemon(5.2, 3.35, 0.7, 10)}</div>')
    return page(head("Recipe cards 4 x 6", k="CUT ON THE DASHED LINE") + f'<div class="b" style="top:1.45in">{card}{card}</div>')


def to_try():
    return page(head("Recipes to try", r="From books, blogs, friends") + '<div class="b">' + table(["RECIPE", "WHERE IT'S FROM", "TRIED", "VERDICT"], 26, 0.29, ["38%", "34%", "11%", "17%"]) + "</div>")


def lunchbox():
    cols = ["", "MAIN", "FRUIT / VEG", "SNACK", "DRINK / TREAT"]
    t = table(cols, 5, 1.05, ["12%", "28%", "20%", "20%", "20%"], ["MON", "TUE", "WED", "THU", "FRI"])
    ideas_ = "".join(f'<div class="card" style="flex:1;padding:6pt 10pt"><div class="lab" style="color:{TOM}">{k}</div><div style="font-size:8pt;color:#5c564d;line-height:1.55;margin-top:3pt">{v}</div></div>' for k, v in [
        ("MAINS", "Wraps, pasta salad, mini bagels, cheese & crackers, leftover pizza, rice balls"), ("FRUIT & VEG", "Apple slices, grapes, cucumber, carrot sticks, berries, cherry tomatoes"),
        ("SNACKS", "Yogurt, popcorn, muffin, cheese cubes, hummus & pretzels, trail mix (nut-free if needed)")])
    return page(head("Lunchbox planner", r="Week of ____________<br>For ____________") + f'<div class="b">{t}<div class="cols" style="margin-top:0.14in">{ideas_}</div>'
                f'<div class="card" style="margin-top:0.12in;height:0.9in"><div class="lab">ALLERGIES / SCHOOL RULES</div></div></div>')


def holiday():
    menu = "".join(f'<div class="lab" style="margin-top:7pt;color:{TOM}">{s}</div>{rows(3, 0.24)}' for s in ["STARTERS", "MAIN", "SIDES", "DESSERT", "DRINKS"])
    return page(head("Holiday meal planner", r="Occasion ____________<br>Date ____________") + f'<div class="b cols"><div class="card" style="flex:1"><div class="lab">MENU</div>{menu}</div>'
                f'<div style="flex:1;display:flex;flex-direction:column;gap:0.12in"><div class="card" style="height:2.3in"><div class="lab">GUESTS · DIETS · ALLERGIES</div></div>'
                f'<div class="card" style="height:2.2in"><div class="lab">SHOPPING</div></div><div class="card" style="flex:1"><div class="lab">MAKE AHEAD</div></div></div></div>')


def timeline():
    slots = ["2 DAYS BEFORE", "DAY BEFORE", "MORNING", "-4 HOURS", "-3 HOURS", "-2 HOURS", "-1 HOUR", "-30 MIN", "SERVE", "AFTER"]
    t = table(["WHEN", "TASK", "OVEN / HOB", "DONE"], 10, 0.66, ["18%", "52%", "18%", "12%"], slots)
    return page(head("Cooking timeline", r="Work back from serving time<br>Serve at ________") + f'<div class="b">{t}</div>')


def conversions():
    vol = [("1 tablespoon", "3 teaspoons", "15 ml"), ("1/4 cup", "4 tablespoons", "60 ml"), ("1/3 cup", "5 tbsp + 1 tsp", "80 ml"), ("1/2 cup", "8 tablespoons", "120 ml"),
           ("3/4 cup", "12 tablespoons", "180 ml"), ("1 cup", "16 tablespoons", "240 ml"), ("1 pint", "2 cups", "475 ml"), ("1 quart", "4 cups", "950 ml"), ("1 gallon", "4 quarts", "3.8 litres")]
    wt = [("1 ounce", "28 g"), ("4 ounces", "113 g"), ("8 ounces", "227 g"), ("1 pound", "454 g"), ("2.2 pounds", "1 kg")]
    ov = [("250°F", "120°C", "Very low"), ("300°F", "150°C", "Low"), ("325°F", "160°C", "Moderately low"), ("350°F", "180°C", "Moderate"), ("375°F", "190°C", "Moderately hot"),
          ("400°F", "200°C", "Hot"), ("425°F", "220°C", "Hot"), ("450°F", "230°C", "Very hot")]
    def tb(head_, data):
        h = "".join(f"<th>{x}</th>" for x in head_)
        return f'<table><tr>{h}</tr>' + "".join("<tr style='height:0.27in'>" + "".join(f"<td style='vertical-align:middle'>{c}</td>" for c in r) + "</tr>" for r in data) + "</table>"
    return page(head("Kitchen conversions", r="US measures · metric (rounded)") + f'<div class="b"><div class="lab" style="color:{TOM};margin-bottom:4pt">VOLUME</div>{tb(["US", "EQUALS", "METRIC"], vol)}'
                f'<div class="cols" style="margin-top:0.18in"><div style="flex:1"><div class="lab" style="color:{TOM};margin-bottom:4pt">WEIGHT</div>{tb(["US", "METRIC"], wt)}</div>'
                f'<div style="flex:1.4"><div class="lab" style="color:{TOM};margin-bottom:4pt">OVEN</div>{tb(["°F", "°C", ""], ov)}</div></div>'
                f'<div style="font-size:8pt;color:{MUTE};margin-top:8pt">Fan / convection ovens: about 20°C (25°F) lower. Metric amounts are rounded for everyday cooking.</div></div>')


def temps():
    data = [("Poultry (whole, pieces, ground)", "165°F", "74°C", ""), ("Ground beef, pork, lamb", "160°F", "71°C", ""), ("Beef, pork, veal, lamb steaks, chops, roasts", "145°F", "63°C", "rest 3 min"),
            ("Fresh ham (raw)", "145°F", "63°C", "rest 3 min"), ("Fish & shellfish", "145°F", "63°C", "or until opaque"), ("Egg dishes", "160°F", "71°C", ""),
            ("Leftovers & casseroles", "165°F", "74°C", "reheat")]
    h = "".join(f"<th>{x}</th>" for x in ["FOOD", "°F", "°C", "NOTE"])
    t = f'<table><col style="width:50%"><col style="width:14%"><col style="width:14%"><col style="width:22%"><tr>{h}</tr>' + "".join(
        f"<tr style='height:0.42in'><td style='vertical-align:middle;font-weight:600'>{a}</td><td style='vertical-align:middle;color:{TOM};font-weight:700;font-size:11pt'>{b}</td>"
        f"<td style='vertical-align:middle'>{c}</td><td style='vertical-align:middle;color:{MUTE}'>{d}</td></tr>" for a, b, c, d in data) + "</table>"
    therm = (f'<svg style="position:absolute;right:0.2in;bottom:0.3in;width:0.6in;height:2in" viewBox="0 0 60 200"><rect x="22" y="10" width="16" height="150" rx="8" fill="#fff" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="27" y="70" width="6" height="95" fill="{TOM}"/><circle cx="30" cy="172" r="18" fill="{TOM}" stroke="{INK}" stroke-width="3"/></svg>')
    return page(head("Safe cooking temperatures", r="Minimum internal temperatures<br>Source: USDA / FoodSafety.gov") + f'<div class="b">{t}'
                f'<div class="card" style="margin-top:0.2in;width:5.4in"><div class="lab">GOOD HABITS</div><div style="font-size:9pt;line-height:1.8;margin-top:4pt">'
                f'Use a food thermometer in the thickest part, away from bone.<br>Fridge at 40°F (4°C) or below; freezer at 0°F (-18°C).<br>Refrigerate leftovers within 2 hours.<br>Thaw in the fridge, in cold water or in the microwave, not on the counter.</div></div>{therm}</div>')


def build():
    pages = [cover(), howto(), goals()] + [month(m) for m in range(1, 13)]
    pages += [weekly_bld(), weekly_dinner(), weekly_family(), prep(), daily(), grocery(), grocery_price(), staples(), pantry(), fridge(), spices(), budget(), takeout(),
              favourites(), ideas(), rotation(), themes(), leftovers(), freezer_meals(), recipe_full(), recipe_two(), recipe_cards(), to_try(), lunchbox(), holiday(), timeline(),
              conversions(), temps()]
    return CSS, pages


if __name__ == "__main__":
    out = sys.argv[1]; name = "2027-meal-planner-printable"
    css, pages = build()
    for size in ("letter", "a4"):
        render(css, pages, size, f"{out}/{name}-{'US-Letter' if size == 'letter' else 'A4'}.pdf")
    print(name, len(pages), "pages")
