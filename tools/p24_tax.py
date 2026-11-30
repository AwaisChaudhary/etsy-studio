"""2026 Tax Organizer & Deduction Tracker spreadsheet (batch 13, lane a; tax season = Jan-Apr 2027).
Tabs: Start Here, Summary (dashboard + chart), Setup (tax year, filing status, 2026 figures as editable inputs, category table),
Documents (40-item tax document checklist with Need / Received / N/A status), Income (by form type with withholding),
Deductions (Schedule C style business deductions, business-use %, meals at 50%, receipt check), Mileage, Home Office
(simplified vs regular, picks the larger), Charity (receipt + Form 8283 flags), Medical (7.5% of AGI floor),
Itemize vs Standard, Estimated Payments. Every total is a formula. A record-keeping organizer, not tax advice."""
import sys, datetime as dt
sys.path.insert(0, ".")
from xl import *
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.formatting.rule import CellIsRule, FormulaRule, DataBarRule
from openpyxl.utils import get_column_letter as gl
from openpyxl.chart import BarChart, Reference

t = Theme("23395B", "B8873B", "F3EEE4")
wb = Workbook()
USD = '"$"#,##0.00'; USD0 = '"$"#,##0'; GREY = "6A6F7D"
red = PatternFill("solid", fgColor="F8D7D3"); amb = PatternFill("solid", fgColor="FCEBC8"); grn = PatternFill("solid", fgColor="E3F0E1")
REDF = Font(name=F, bold=True, color="A12A1E"); AMBF = Font(name=F, bold=True, color="8A5A12"); GRNF = Font(name=F, bold=True, color="2E6B3A")
NI, ND, NM, NC, NMD = 200, 1000, 600, 200, 300
D = dt.date.fromisoformat

# ---------- Start Here ----------
s = wb.active; s.title = "Start Here"
banner(s, t, "2026 Tax Organizer & Deduction Tracker", "Get every form, deduction and receipt ready before you (or your preparer) file in 2027.", 6)
widths(s, {"A": 6, "B": 108})
steps = ["Setup: your name, tax year and filing status. The 2026 figures (standard deduction, mileage rate, SALT cap) are filled in: check them and edit if they change.",
         "Documents: tick off every form as it arrives (W-2, 1099s, 1098s...). Mark N/A for anything that doesn't apply. The Summary counts what's still missing.",
         "Income: one row per form or source, with tax already withheld. Totals by type are worked out for you.",
         "Deductions: business costs for self-employed / side-hustle income, in Schedule C style categories. Meals count at 50%. Business use % handles shared costs.",
         "Mileage and Home Office: business miles x the IRS rate, and the home office deduction both ways (simplified and regular) so you can see which is bigger.",
         "Charity and Medical: donations with receipt flags, and medical costs checked against the 7.5%-of-AGI floor.",
         "Itemize vs Standard: compares your itemized total with your standard deduction and shows the larger one.",
         "Estimated Payments: what you paid each quarter (federal and state). Summary: one page to hand to your tax preparer."]
label(s, "B4", "How to use it", bold=True, size=14)
for i, txt in enumerate(steps):
    r = 5 + i; c = s.cell(r, 1, str(i + 1)); c.font = Font(name=F, size=14, bold=True, color=t.accent); c.alignment = Alignment(horizontal="center", vertical="top")
    label(s, f"B{r}", txt); s.row_dimensions[r].height = 32
legend(s, 14, 2)
label(s, "B16", "Only rows dated in your tax year (Setup) count in the totals, so a January 2027 receipt typed by mistake won't spoil your 2026 numbers.", size=10, color="2B5F55")
label(s, "B17", "This is an organizer, not tax advice. Tax rules change and depend on your situation: confirm every figure and choice with a tax professional or the IRS (irs.gov).", size=10, color=GREY)
label(s, "B18", "Example rows show how it works: type over them or delete them. Works in Excel and Google Sheets (File > Import, or upload to Drive and open with Google Sheets).", italic=True, size=10)

# ---------- Setup ----------
su = wb.create_sheet("Setup")
banner(su, t, "Setup", "Fill these in first. Everything else uses them.", 7)
widths(su, {"A": 40, "B": 22, "C": 4, "D": 34, "E": 14, "F": 12, "G": 4})
rows = [("Your name(s)", "Jordan Lee"), ("Tax year", 2026), ("Filing status", "Single"), ("Estimated AGI (for the medical floor)", 68000),
        ("Business mileage rate (per mile)", 0.725), ("Medical floor (% of AGI)", 0.075), ("SALT cap (state & local taxes)", 40400),
        ("Home office simplified rate (per sq ft)", 5), ("Home office simplified max sq ft", 300), ("Charity for non-itemizers: cap (single)", 1000),
        ("Charity for non-itemizers: cap (married jointly)", 2000)]
for i, (a, v) in enumerate(rows):
    r = 5 + i; label(su, f"A{r}", a, bold=True); c = inp(su, f"B{r}", v); c.alignment = Alignment(horizontal="left", indent=1)
su["B8"].number_format = USD0; su["B9"].number_format = '"$"0.000'; su["B10"].number_format = "0.0%"; su["B11"].number_format = USD0
su["B12"].number_format = USD; su["B14"].number_format = USD0; su["B15"].number_format = USD0
STATUSES = ["Single", "Married filing jointly", "Married filing separately", "Head of household", "Qualifying surviving spouse"]
dv_list(su, "B7", ",".join(STATUSES))
YR, FS, AGI, MR, MF, SALT, HSR, HSM = "Setup!$B$6", "Setup!$B$7", "Setup!$B$8", "Setup!$B$9", "Setup!$B$10", "Setup!$B$11", "Setup!$B$12", "Setup!$B$13"
label(su, "A17", "Your standard deduction", bold=True)
calc(su, "B17", "=IFERROR(INDEX($E$6:$E$10,MATCH($B$7,$D$6:$D$10,0)),0)", USD0, bold=True)
STD = "Setup!$B$17"
label(su, "A18", "Charity cap that applies to you (if you don't itemize)", bold=True)
calc(su, "B18", '=IF(OR($B$7="Married filing jointly"),$B$15,$B$14)', USD0)
label(su, "A20", "The 2026 figures here are the IRS numbers published for tax year 2026 (standard deduction, 72.5c mileage rate, $40,400 SALT cap, the new "
      "charity deduction for people who take the standard deduction). Laws and limits change: check irs.gov or your preparer and edit any yellow cell.", italic=True, size=9, color=GREY)
su.merge_cells("A20:B23")
header(su, 5, ["Filing status", "Standard deduction"], t, start=4)
for i, (st, v) in enumerate(zip(STATUSES, [16100, 32200, 16100, 24150, 32200])):
    r = 6 + i; su[f"D{r}"] = st; su[f"D{r}"].font = Font(name=F, size=10); inp(su, f"E{r}", v, USD0)
header(su, 12, ["Deduction category", "Sch. C line", "Deductible %"], t, start=4)
CATS = [("Advertising & marketing", "8", 1), ("Commissions & fees", "10", 1), ("Contract labor", "11", 1), ("Equipment (expensed)", "13", 1),
        ("Insurance (business)", "15", 1), ("Interest (business loans, cards)", "16b", 1), ("Legal & professional", "17", 1), ("Office expense", "18", 1),
        ("Rent: equipment", "20a", 1), ("Rent: space, booth, market stall", "20b", 1), ("Repairs & maintenance", "21", 1), ("Supplies & materials", "22", 1),
        ("Taxes & licenses", "23", 1), ("Travel (business trips)", "24a", 1), ("Business meals (50%)", "24b", 0.5), ("Utilities", "25", 1),
        ("Wages", "26", 1), ("Software & subscriptions", "27a", 1), ("Platform & payment fees", "10", 1), ("Shipping & postage", "27a", 1),
        ("Packaging", "22", 1), ("Phone & internet", "25", 1), ("Education & training", "27a", 1), ("Bank fees", "27a", 1), ("Other", "27a", 1)]
NCAT = len(CATS)
for i, (c_, ln, pct) in enumerate(CATS):
    r = 13 + i; inp(su, f"D{r}", c_).alignment = Alignment(horizontal="left", indent=1); inp(su, f"E{r}", ln); inp(su, f"F{r}", pct, "0%")
CE = 12 + NCAT; CATL = f"=Setup!$D$13:$D${CE}"

def yrflag(col, r):
    return f'=IF({col}{r}="","",IF(YEAR({col}{r})={YR},1,0))'

# ---------- Documents ----------
dc = wb.create_sheet("Documents")
banner(dc, t, "Tax document checklist", "Mark each form Applies? = Yes / No, then Received? = Yes when it arrives. Most forms arrive by early February.", 8)
header(dc, 5, ["Group", "Document", "Who sends it / where", "Expected by", "Applies to me?", "Received?", "STATUS", "Notes"], t)
for i, w in enumerate([16, 40, 34, 13, 11, 11, 12, 28]): dc.column_dimensions[gl(i + 1)].width = w
dc.freeze_panes = "C6"
FEB1, FEB17, MAR16 = "=DATE(Setup!$B$6+1,2,1)", "=DATE(Setup!$B$6+1,2,16)", "=DATE(Setup!$B$6+1,3,16)"
DOCS = [("You", "Last year's tax return (for reference)", "Your files / preparer", None), ("You", "Photo ID + Social Security numbers for everyone", "Your files", None),
        ("You", "Bank account + routing number for your refund", "Your bank", None), ("You", "IRS Identity Protection PIN (if you have one)", "IRS (online account / CP01A)", None),
        ("Income", "W-2 (wages)", "Each employer", FEB1), ("Income", "1099-NEC (freelance / contract work)", "Each client who paid you $600+", FEB1),
        ("Income", "1099-K (marketplace / card payments)", "Etsy, PayPal, Stripe, Square...", FEB1), ("Income", "1099-MISC (rents, prizes, royalties)", "Payer", FEB1),
        ("Income", "1099-INT (bank interest)", "Each bank", FEB1), ("Income", "1099-DIV (dividends)", "Brokerage", FEB17),
        ("Income", "1099-B (investment sales)", "Brokerage / crypto exchange", FEB17), ("Income", "1099-R (pension, IRA, 401k payouts)", "Plan administrator", FEB1),
        ("Income", "SSA-1099 (Social Security)", "Social Security Administration", FEB1), ("Income", "1099-G (unemployment / state refund)", "State agency", FEB1),
        ("Income", "Schedule K-1 (partnership / S corp / trust)", "The business or trust", MAR16), ("Income", "Rental income + expense records", "Your records", None),
        ("Income", "Alimony received (divorce before 2019)", "Your records", None), ("Deductions", "1098 (mortgage interest)", "Mortgage lender", FEB1),
        ("Deductions", "Property tax bills / statements", "County / lender", None), ("Deductions", "1098-T (tuition)", "College", FEB1),
        ("Deductions", "1098-E (student loan interest)", "Loan servicer", FEB1), ("Deductions", "Charity receipts + acknowledgement letters", "Each charity (Charity tab)", None),
        ("Deductions", "Childcare / dependent care costs + provider tax IDs", "Daycare / sitter", None), ("Deductions", "IRA contributions (Form 5498 comes in May)", "Brokerage", None),
        ("Deductions", "Educator expenses (teachers)", "Your receipts", None), ("Deductions", "State / local income tax paid (if not on W-2)", "Your records", None),
        ("Health", "1095-A (Marketplace insurance)", "HealthCare.gov / state exchange", FEB1), ("Health", "1095-B / 1095-C (other coverage)", "Insurer / employer", None),
        ("Health", "1099-SA + 5498-SA (HSA)", "HSA provider", FEB1), ("Health", "Medical + dental bills paid (Medical tab)", "Providers / insurer EOBs", None),
        ("Business", "Income + expense records (Deductions tab)", "This spreadsheet", None), ("Business", "Mileage log (Mileage tab)", "This spreadsheet", None),
        ("Business", "Home office measurements + home costs", "This spreadsheet", None), ("Business", "Big purchases (equipment, computer) + dates", "Your receipts", None),
        ("Business", "Inventory at start + end of year (if you sell goods)", "Your records", None), ("Business", "1099s you issued to contractors", "Your records", FEB1),
        ("Payments", "Estimated tax payments made (Estimated tab)", "IRS online account / state", None), ("Payments", "Last year's refund applied to this year", "Last year's return", None),
        ("Other", "Energy credits: solar, heat pump, EV receipts", "Installer / dealer", None), ("Other", "Crypto transactions report", "Exchange / tracker", FEB17)]
DE = 5 + len(DOCS)
for i, (g, d_, who, exp) in enumerate(DOCS):
    r = 6 + i
    dc[f"A{r}"] = g; dc[f"A{r}"].font = Font(name=F, size=10, bold=True, color=t.main)
    inp(dc, f"B{r}", d_).alignment = Alignment(horizontal="left", indent=1)
    inp(dc, f"C{r}", who).alignment = Alignment(horizontal="left", indent=1); dc[f"C{r}"].font = Font(name=F, size=10, color="0000FF")
    inp(dc, f"D{r}", exp, "d mmm yyyy")
    for col in "EFH": inp(dc, f"{col}{r}")
    dc[f"H{r}"].alignment = Alignment(horizontal="left", indent=1)
    calc(dc, f"G{r}", f'=IF(E{r}="No","N/A",IF(F{r}="Yes","Received",IF(E{r}="Yes",IF(AND(D{r}<>"",TODAY()>D{r}),"Chase it","Waiting"),"Check")))', None, bold=True)
dv_list(dc, f"E6:F{DE + 10}", "Yes,No")
for r in range(DE + 1, DE + 11):
    for col in "ABCDEFH": inp(dc, f"{col}{r}")
    dc[f"D{r}"].number_format = "d mmm yyyy"
    calc(dc, f"G{r}", f'=IF(B{r}="","",IF(E{r}="No","N/A",IF(F{r}="Yes","Received",IF(E{r}="Yes",IF(AND(D{r}<>"",TODAY()>D{r}),"Chase it","Waiting"),"Check"))))', None, bold=True)
DE2 = DE + 10
for val, fill, f_ in (('"Chase it"', red, REDF), ('"Waiting"', amb, AMBF), ('"Received"', grn, GRNF)):
    dc.conditional_formatting.add(f"G6:G{DE2}", CellIsRule(operator="equal", formula=[val], fill=fill, font=f_))
dc.conditional_formatting.add(f"A6:H{DE2}", FormulaRule(formula=[f'$G6="N/A"'], font=Font(name=F, color="A0A4AD")))
ex_docs = {"Last year's tax return (for reference)": ("Yes", "Yes"), "Photo ID + Social Security numbers for everyone": ("Yes", "Yes"),
           "Bank account + routing number for your refund": ("Yes", "Yes"), "IRS Identity Protection PIN (if you have one)": ("No", None),
           "W-2 (wages)": ("Yes", "Yes"), "1099-NEC (freelance / contract work)": ("Yes", None), "1099-K (marketplace / card payments)": ("Yes", "Yes"),
           "1099-INT (bank interest)": ("Yes", "Yes"), "1099-DIV (dividends)": ("Yes", None), "1098 (mortgage interest)": ("No", None),
           "Charity receipts + acknowledgement letters": ("Yes", None), "1095-A (Marketplace insurance)": ("No", None), "1098-E (student loan interest)": ("Yes", "Yes")}
for i, (g, d_, who, exp) in enumerate(DOCS):
    if d_ in ex_docs:
        a, b = ex_docs[d_]; dc[f"E{6 + i}"] = a
        if b: dc[f"F{6 + i}"] = b
label(dc, f"A{DE2 + 2}", "Blank rows at the bottom are for anything else your situation needs. 'Chase it' = the usual arrival date has passed and you still don't have it.", italic=True, size=9, color=GREY)
dc.merge_cells(f"A{DE2 + 2}:H{DE2 + 2}")
DOCR = lambda c: f"Documents!${c}$6:${c}${DE2}"

# ---------- Income ----------
INCT = ["W-2 wages", "1099-NEC (self-employed)", "1099-K (marketplace)", "Business income (no form)", "1099-INT interest", "1099-DIV dividends",
        "1099-B investment sales", "1099-R retirement", "SSA-1099 Social Security", "1099-G unemployment / refund", "Rental income", "K-1", "Other income"]
su["D40"] = "Income types (drop-down list)"; su["D40"].font = Font(name=F, bold=True, color=t.main)
for i, v in enumerate(INCT):
    inp(su, f"D{41 + i}", v).alignment = Alignment(horizontal="left", indent=1)
INCL = f"=Setup!$D$41:$D${40 + len(INCT)}"
inc = wb.create_sheet("Income")
banner(inc, t, "Income", "One row per form (W-2, each 1099) or income source. Withholding = tax already taken out (box 2 / box 4 / box 17).", 9)
header(inc, 5, ["Type", "Payer / source", "Form received?", "Gross amount", "Federal tax withheld", "State tax withheld", "Notes"], t)
for i, w in enumerate([28, 30, 11, 15, 15, 15, 30]): inc.column_dimensions[gl(i + 1)].width = w
inc.freeze_panes = "A6"; IE = 5 + NI
for r in range(6, IE + 1):
    for col in "ABCDEFG": inp(inc, f"{col}{r}")
    for col in "ABG": inc[f"{col}{r}"].alignment = Alignment(horizontal="left", indent=1)
    for col in "DEF": inc[f"{col}{r}"].number_format = USD
dv_list(inc, f"A6:A{IE}", INCL); dv_list(inc, f"C6:C{IE}", "Yes,No")
for i, row in enumerate([("W-2 wages", "Brightline Health (part-time)", "Yes", 38400, 3120, 1540), ("1099-NEC (self-employed)", "Harbour Cafe", "No", 2650, 0, 0),
                         ("1099-NEC (self-employed)", "Bloom Florist", "Yes", 1150, 0, 0), ("1099-K (marketplace)", "Etsy", "Yes", 21840, 0, 0),
                         ("Business income (no form)", "Craft fairs (cash + card)", "", 3260, 0, 0), ("1099-INT interest", "Summit Savings", "Yes", 412.55, 0, 0),
                         ("1099-DIV dividends", "Index fund brokerage", "No", 286.10, 0, 0)]):
    for col, v in zip("ABCDEF", row):
        if v != "": inc[f"{col}{6 + i}"] = v
INC = lambda c: f"Income!${c}$6:${c}${IE}"
label(inc, "I5", "Totals by type", bold=True, color=t.main); inc.column_dimensions["I"].width = 28; inc.column_dimensions["J"].width = 14; inc.column_dimensions["K"].width = 14
header(inc, 6, ["Type", "Gross", "Withheld (fed)"], t, start=9)
for i in range(len(INCT)):
    r = 7 + i; calc(inc, f"I{r}", f"=Setup!D{41 + i}"); inc[f"I{r}"].alignment = Alignment(horizontal="left", indent=1)
    calc(inc, f"J{r}", f'=SUMIFS({INC("D")},{INC("A")},I{r})', USD0); calc(inc, f"K{r}", f'=SUMIFS({INC("E")},{INC("A")},I{r})', USD0)
TI = 7 + len(INCT); label(inc, f"I{TI}", "TOTAL", bold=True)
calc(inc, f"J{TI}", f"=SUM(J7:J{TI - 1})", USD0, bold=True); calc(inc, f"K{TI}", f"=SUM(K7:K{TI - 1})", USD0, bold=True)
inc.conditional_formatting.add(f"C6:C{IE}", CellIsRule(operator="equal", formula=['"No"'], fill=amb, font=AMBF))

# ---------- Deductions ----------
ded = wb.create_sheet("Deductions")
banner(ded, t, "Business deductions", "Costs of your self-employed work or side hustle. Business use % = the business share (100% for most things).", 12)
header(ded, 5, ["Date", "Paid to", "What for", "Category", "Amount", "Business use %", "DEDUCTIBLE", "Receipt saved?", "Sch. C line", "In tax year", "Notes"], t)
for i, w in enumerate([12, 22, 28, 28, 12, 10, 13, 10, 9, 8, 24]): ded.column_dimensions[gl(i + 1)].width = w
ded.freeze_panes = "B6"; DDE = 5 + ND
for r in range(6, DDE + 1):
    for col in "ABCDEFHK": inp(ded, f"{col}{r}")
    for col in "BCDK": ded[f"{col}{r}"].alignment = Alignment(horizontal="left", indent=1)
    ded[f"A{r}"].number_format = "dd mmm yyyy"; ded[f"E{r}"].number_format = USD; ded[f"F{r}"].number_format = "0%"
    calc(ded, f"G{r}", f'=IF(E{r}="","",E{r}*IF(F{r}="",1,F{r})*IFERROR(INDEX(Setup!$F$13:$F${CE},MATCH(D{r},Setup!$D$13:$D${CE},0)),1))', USD, bold=True)
    calc(ded, f"I{r}", f'=IF(D{r}="","",IFERROR(INDEX(Setup!$E$13:$E${CE},MATCH(D{r},Setup!$D$13:$D${CE},0)),""))')
    calc(ded, f"J{r}", yrflag("A", r), "0")
    ded[f"I{r}"].font = Font(name=F, size=9, color=GREY); ded[f"J{r}"].font = Font(name=F, size=9, color=GREY)
dv_list(ded, f"D6:D{DDE}", CATL); dv_list(ded, f"H6:H{DDE}", "Yes,No")
ded.conditional_formatting.add(f"H6:H{DDE}", CellIsRule(operator="equal", formula=['"No"'], fill=red, font=REDF))
ded.conditional_formatting.add(f"H6:H{DDE}", CellIsRule(operator="equal", formula=['"Yes"'], fill=grn, font=GRNF))
for i, row in enumerate([("2026-01-04", "Adobe", "Creative Cloud (year)", "Software & subscriptions", 659.88, None, "Yes"),
                         ("2026-01-12", "Paper Mill Supply", "Card stock + inks", "Supplies & materials", 412.60, None, "Yes"),
                         ("2026-02-02", "Etsy", "Listing + transaction fees (Jan)", "Platform & payment fees", 168.45, None, "Yes"),
                         ("2026-02-15", "BoxCo", "Mailers + tissue", "Packaging", 146.30, None, "Yes"),
                         ("2026-03-01", "Phone company", "Mobile plan (year)", "Phone & internet", 576, 0.5, "Yes"),
                         ("2026-04-18", "Spring Makers Market", "Booth fee", "Rent: space, booth, market stall", 95, None, "No"),
                         ("2026-05-09", "Post Office", "Postage (Jan-May)", "Shipping & postage", 688.20, None, "Yes"),
                         ("2026-06-21", "Harbour Cafe", "Client lunch", "Business meals (50%)", 64.80, None, "Yes"),
                         ("2026-07-14", "Craft Hardware", "Heat press", "Equipment (expensed)", 349, None, "Yes"),
                         ("2026-08-30", "Insurer", "Product liability (year)", "Insurance (business)", 228, None, "Yes"),
                         ("2026-09-12", "Meta", "Instagram ads", "Advertising & marketing", 220, None, "No"),
                         ("2026-10-03", "Skillshare", "Pattern design course", "Education & training", 168, None, "Yes"),
                         ("2026-11-20", "City Clerk", "Business license renewal", "Taxes & licenses", 75, None, "Yes"),
                         ("2026-12-15", "Bookkeeper", "Year-end catch-up", "Legal & professional", 250, None, "Yes")]):
    for col, v in zip("ABCDEFH", row):
        if v is None: continue
        ded[f"{col}{6 + i}"] = D(v) if col == "A" else v
DED = lambda c: f"Deductions!${c}$6:${c}${DDE}"

# ---------- Mileage ----------
mi = wb.create_sheet("Mileage")
banner(mi, t, "Mileage log", "Business trips only (not your commute). Total miles x the IRS rate in Setup = your deduction.", 9)
header(mi, 5, ["Date", "From", "To", "Business purpose", "Miles (one way)", "Round trip?", "TOTAL MILES", "DEDUCTION", "In tax year"], t)
for i, w in enumerate([12, 20, 20, 30, 12, 10, 11, 13, 8]): mi.column_dimensions[gl(i + 1)].width = w
mi.freeze_panes = "B6"; ME = 5 + NM
for r in range(6, ME + 1):
    for col in "ABCDEF": inp(mi, f"{col}{r}")
    for col in "BCD": mi[f"{col}{r}"].alignment = Alignment(horizontal="left", indent=1)
    mi[f"A{r}"].number_format = "dd mmm yyyy"; mi[f"E{r}"].number_format = "0.0"
    calc(mi, f"G{r}", f'=IF(E{r}="","",E{r}*IF(F{r}="Yes",2,1))', "0.0")
    calc(mi, f"H{r}", f'=IF(G{r}="","",G{r}*{MR})', USD, bold=True)
    calc(mi, f"I{r}", yrflag("A", r), "0"); mi[f"I{r}"].font = Font(name=F, size=9, color=GREY)
dv_list(mi, f"F6:F{ME}", "Yes,No")
for i, row in enumerate([("2026-01-12", "Studio", "Paper Mill Supply", "Buy card stock", 8.4, "Yes"), ("2026-04-18", "Studio", "Spring Makers Market", "Market stall", 14.5, "Yes"),
                         ("2026-06-21", "Studio", "Harbour Cafe", "Client meeting", 5.2, "Yes"), ("2026-09-05", "Studio", "Bloom Florist", "Deliver order", 9.8, "Yes"),
                         ("2026-11-28", "Studio", "Winter Craft Fair", "Craft fair (2 days)", 22, "Yes"), ("2026-11-29", "Studio", "Winter Craft Fair", "Craft fair day 2", 22, "Yes")]):
    for col, v in zip("ABCDEF", row): mi[f"{col}{6 + i}"] = D(v) if col == "A" else v
MIL = lambda c: f"Mileage!${c}$6:${c}${ME}"

# ---------- Home Office ----------
ho = wb.create_sheet("Home Office")
banner(ho, t, "Home office", "For a space used regularly and only for your business. Works out both IRS methods so you can compare.", 5)
widths(ho, {"A": 46, "B": 18, "C": 4, "D": 50})
items = [("Office area (sq ft)", 140, "0"), ("Whole home area (sq ft)", 1250, "#,##0"), ("Months used in the year", 12, "0"),
         ("Rent paid (year) OR mortgage interest", 18600, USD0), ("Utilities: electric, gas, water (year)", 2280, USD0), ("Internet (year, if not on Deductions)", 0, USD0),
         ("Renters / home insurance (year)", 240, USD0), ("Repairs to the whole home (year)", 180, USD0), ("Property tax (year, owners)", 0, USD0),
         ("Repairs only to the office", 0, USD0)]
for i, (a, v, fmt) in enumerate(items):
    r = 5 + i; label(ho, f"A{r}", a, bold=True); inp(ho, f"B{r}", v, fmt)
label(ho, "A16", "Business share of the home", bold=True); calc(ho, "B16", "=IF(B6=0,0,B5/B6)", "0.0%")
label(ho, "A17", "SIMPLIFIED METHOD ($5 x up to 300 sq ft)", bold=True); calc(ho, "B17", f"=MIN(B5,{HSM})*{HSR}*B7/12", USD0, bold=True)
label(ho, "A18", "REGULAR METHOD (share of actual costs)", bold=True); calc(ho, "B18", "=B16*SUM(B8:B13)*B7/12+B14", USD0, bold=True)
label(ho, "A20", "Larger amount", bold=True, size=12); calc(ho, "B20", "=MAX(B17,B18)", USD0, big=True)
label(ho, "A21", "Method that gives more", bold=True); calc(ho, "B21", '=IF(B5=0,"",IF(B18>B17,"Regular method","Simplified method"))', None, bold=True)
notes = ["Simplified: $5 per sq ft, up to 300 sq ft ($1,500 max). No depreciation, very little record keeping.",
         "Regular: business % of rent / mortgage interest, utilities, insurance and repairs (owners may also claim depreciation: ask your preparer).",
         "Both methods: the deduction can't be more than your business profit; regular-method extra can carry forward.",
         "Employees working from home for an employer generally can't deduct a home office on the federal return.",
         "Mortgage interest and property tax used here are not counted again on Itemize vs Standard (enter only the personal part there)."]
for i, n in enumerate(notes):
    label(ho, f"D{5 + i * 2}", n, size=9, color=GREY); ho.merge_cells(f"D{5 + i * 2}:D{6 + i * 2}")
ho.conditional_formatting.add("B17:B18", FormulaRule(formula=["B17=MAX($B$17:$B$18)"], fill=grn, font=GRNF))

# ---------- Charity ----------
chy = wb.create_sheet("Charity")
banner(chy, t, "Charitable donations", "Cash, card, check and donated items. Flags show where the IRS expects a written receipt or Form 8283.", 9)
header(chy, 5, ["Date", "Organization", "Cash / check / card or items?", "Description", "Amount or fair value", "Written receipt?", "FLAG", "In tax year", "Notes"], t)
for i, w in enumerate([12, 28, 16, 28, 15, 11, 26, 8, 20]): chy.column_dimensions[gl(i + 1)].width = w
chy.freeze_panes = "B6"; CHE = 5 + NC
for r in range(6, CHE + 1):
    for col in "ABCDEFI": inp(chy, f"{col}{r}")
    for col in "BDI": chy[f"{col}{r}"].alignment = Alignment(horizontal="left", indent=1)
    chy[f"A{r}"].number_format = "dd mmm yyyy"; chy[f"E{r}"].number_format = USD
    calc(chy, f"G{r}", f'=IF(E{r}="","",IF(AND(E{r}>=250,F{r}<>"Yes"),"Get a written receipt",IF(AND(C{r}="Items",E{r}>500),"Form 8283 needed","OK")))', None, bold=True)
    calc(chy, f"H{r}", yrflag("A", r), "0"); chy[f"H{r}"].font = Font(name=F, size=9, color=GREY)
dv_list(chy, f"C6:C{CHE}", "Cash / card / check,Items"); dv_list(chy, f"F6:F{CHE}", "Yes,No")
chy.conditional_formatting.add(f"G6:G{CHE}", CellIsRule(operator="equal", formula=['"OK"'], fill=grn, font=GRNF))
chy.conditional_formatting.add(f"G6:G{CHE}", FormulaRule(formula=['AND($G6<>"",$G6<>"OK")'], fill=amb, font=AMBF))
for i, row in enumerate([("2026-03-14", "City Food Bank", "Cash / card / check", "Monthly gift (Jan-Mar)", 75, "Yes"),
                         ("2026-05-02", "Animal Rescue League", "Cash / card / check", "Spring appeal", 300, "No"),
                         ("2026-08-19", "Goodwill", "Items", "2 bags clothes, lamp", 140, "Yes"),
                         ("2026-12-10", "Children's Hospital", "Cash / card / check", "Holiday giving", 150, "Yes")]):
    for col, v in zip("ABCDEF", row): chy[f"{col}{6 + i}"] = D(v) if col == "A" else v
CHR = lambda c: f"Charity!${c}$6:${c}${CHE}"
label(chy, "K5", "Totals (tax year)", bold=True, color=t.main); widths(chy, {"K": 30, "L": 14})
label(chy, "K6", "Cash, card, check"); calc(chy, "L6", f'=SUMIFS({CHR("E")},{CHR("C")},"Cash / card / check",{CHR("H")},1)', USD0)
label(chy, "K7", "Donated items"); calc(chy, "L7", f'=SUMIFS({CHR("E")},{CHR("C")},"Items",{CHR("H")},1)', USD0)
label(chy, "K8", "TOTAL", bold=True); calc(chy, "L8", "=L6+L7", USD0, bold=True)
label(chy, "K9", "Gifts still needing a receipt"); calc(chy, "L9", f'=COUNTIF({CHR("G")},"Get a written receipt")', "0")
label(chy, "K10", "If you don't itemize: cash gifts you can deduct (2026 rule)"); calc(chy, "L10", "=MIN(L6,Setup!$B$18)", USD0)
chy.row_dimensions[10].height = 30

# ---------- Medical ----------
md = wb.create_sheet("Medical")
banner(md, t, "Medical & dental", "Only the part above 7.5% of your AGI counts, and only if you itemize. Track it anyway: big years add up fast.", 9)
header(md, 5, ["Date", "Provider / pharmacy", "For whom", "Type", "Amount paid", "Insurance / HSA paid back", "OUT OF POCKET", "In tax year", "Notes"], t)
for i, w in enumerate([12, 26, 14, 22, 13, 15, 14, 8, 22]): md.column_dimensions[gl(i + 1)].width = w
md.freeze_panes = "B6"; MDE = 5 + NMD
for r in range(6, MDE + 1):
    for col in "ABCDEFI": inp(md, f"{col}{r}")
    for col in "BCDI": md[f"{col}{r}"].alignment = Alignment(horizontal="left", indent=1)
    md[f"A{r}"].number_format = "dd mmm yyyy"; md[f"E{r}"].number_format = USD; md[f"F{r}"].number_format = USD
    calc(md, f"G{r}", f'=IF(E{r}="","",MAX(0,E{r}-N(F{r})))', USD, bold=True)
    calc(md, f"H{r}", yrflag("A", r), "0"); md[f"H{r}"].font = Font(name=F, size=9, color=GREY)
dv_list(md, f"D6:D{MDE}", "Doctor / clinic,Hospital,Dental,Vision / glasses,Prescriptions,Therapy,Insurance premiums (not pre-tax),Medical travel,Equipment / supplies,Other")
for i, row in enumerate([("2026-02-11", "Lakeside Dental", "Jordan", "Dental", 1480, 600), ("2026-04-03", "City Pharmacy", "Jordan", "Prescriptions", 186, 0),
                         ("2026-07-22", "Bright Eyes Optical", "Jordan", "Vision / glasses", 340, 150), ("2026-10-09", "Health plan", "Jordan", "Insurance premiums (not pre-tax)", 2940, 0)]):
    for col, v in zip("ABCDEF", row): md[f"{col}{6 + i}"] = D(v) if col == "A" else v
MDR = lambda c: f"Medical!${c}$6:${c}${MDE}"
label(md, "K5", "Medical floor check", bold=True, color=t.main); widths(md, {"K": 30, "L": 14})
label(md, "K6", "Out of pocket (tax year)"); calc(md, "L6", f'=SUMIFS({MDR("G")},{MDR("H")},1)', USD0)
label(md, "K7", "Floor: AGI x 7.5%"); calc(md, "L7", f"={AGI}*{MF}", USD0)
label(md, "K8", "DEDUCTIBLE if you itemize", bold=True); calc(md, "L8", "=MAX(0,L6-L7)", USD0, bold=True)
label(md, "K9", "Still to go before it counts"); calc(md, "L9", "=MAX(0,L7-L6)", USD0)

# ---------- Itemize vs Standard ----------
it = wb.create_sheet("Itemize vs Standard")
banner(it, t, "Itemize or take the standard deduction?", "Your itemized total compared with your standard deduction. The larger one usually wins.", 5)
widths(it, {"A": 48, "B": 18, "C": 4, "D": 52})
label(it, "A5", "Mortgage interest (Form 1098, personal part)", bold=True); inp(it, "B5", 0, USD0)
label(it, "A6", "Property tax on your home (personal part)", bold=True); inp(it, "B6", 0, USD0)
label(it, "A7", "State & local income tax withheld (from Income)", bold=True); calc(it, "B7", "=SUM(Income!$F$6:$F$" + str(IE) + ")", USD0)
label(it, "A8", "Other state / local tax paid (estimates, car tax...)", bold=True); inp(it, "B8", 0, USD0)
label(it, "A9", "SALT total, capped", bold=True); calc(it, "B9", f'=MIN(B6+B7+B8,IF({FS}="Married filing separately",{SALT}/2,{SALT}))', USD0)
label(it, "A10", "Medical above the floor (from Medical)", bold=True); calc(it, "B10", "=Medical!$L$8", USD0)
label(it, "A11", "Charity (from Charity)", bold=True); calc(it, "B11", "=Charity!$L$8", USD0)
label(it, "A12", "Other itemized deductions", bold=True); inp(it, "B12", 0, USD0)
label(it, "A14", "ITEMIZED TOTAL", bold=True, size=12); calc(it, "B14", "=B5+B9+B10+B11+B12", USD0, big=True)
label(it, "A15", "YOUR STANDARD DEDUCTION", bold=True, size=12); calc(it, "B15", f"={STD}", USD0, big=True)
label(it, "A17", "BETTER CHOICE", bold=True, size=12); calc(it, "B17", '=IF(B14>B15,"Itemize","Standard deduction")', None, big=True)
label(it, "A18", "Difference", bold=True); calc(it, "B18", "=ABS(B14-B15)", USD0)
label(it, "A19", "Plus, if you take the standard deduction: cash gifts to charity", bold=True); calc(it, "B19", '=IF(B14>B15,0,Charity!$L$10)', USD0)
it.conditional_formatting.add("B14:B15", FormulaRule(formula=["B14=MAX($B$14:$B$15)"], fill=grn, font=Font(name=F, size=16, bold=True, color="2E6B3A")))
for i, n in enumerate(["The SALT cap is $40,400 for 2026 ($20,200 married filing separately) and is reduced for very high incomes: your preparer will apply that.",
                       "Itemized charity gifts may have a small floor (0.5% of AGI) from 2026; people who don't itemize can deduct some cash gifts (Setup).",
                       "Business costs (Deductions, Mileage, Home Office) are separate: they reduce self-employment income whichever you choose here.",
                       "Rules depend on your situation. Use this to get your numbers ready and confirm the choice with your tax software or preparer."]):
    label(it, f"D{5 + i * 3}", n, size=9, color=GREY); it.merge_cells(f"D{5 + i * 3}:D{6 + i * 3}")

# ---------- Estimated Payments ----------
es = wb.create_sheet("Estimated Payments")
banner(es, t, "Estimated tax payments", "Quarterly payments you made for this tax year, federal and state. Your preparer needs dates and amounts.", 8)
header(es, 5, ["Quarter", "Due date", "Federal paid", "Date paid", "Confirmation #", "State paid", "Date paid", "STATUS"], t)
for i, w in enumerate([10, 14, 13, 13, 20, 13, 13, 14]): es.column_dimensions[gl(i + 1)].width = w
for i, (q, dd) in enumerate([("Q1", "=DATE(Setup!$B$6,4,15)"), ("Q2", "=DATE(Setup!$B$6,6,15)"), ("Q3", "=DATE(Setup!$B$6,9,15)"), ("Q4", "=DATE(Setup!$B$6+1,1,15)")]):
    r = 6 + i; es[f"A{r}"] = q; es[f"A{r}"].font = Font(name=F, bold=True)
    inp(es, f"B{r}", dd, "d mmm yyyy")
    for col, fmt in zip("CDEFG", [USD0, "d mmm yyyy", None, USD0, "d mmm yyyy"]): inp(es, f"{col}{r}", None, fmt)
    calc(es, f"H{r}", f'=IF(N(C{r})+N(F{r})>0,"Paid",IF(TODAY()>B{r},"Not paid","Upcoming"))', None, bold=True)
for r, (a, b_, c_, f_, g_) in zip((6, 7, 8), [(900, "2026-04-14", "EFT-48211", 250, "2026-04-14"), (1100, "2026-06-12", "EFT-55310", 300, "2026-06-12"), (1100, "2026-09-15", "EFT-60977", 300, "2026-09-15")]):
    es[f"C{r}"] = a; es[f"D{r}"] = D(b_); es[f"E{r}"] = c_; es[f"F{r}"] = f_; es[f"G{r}"] = D(g_)
label(es, "A11", "TOTAL", bold=True); calc(es, "C11", "=SUM(C6:C9)", USD0, bold=True); calc(es, "F11", "=SUM(F6:F9)", USD0, bold=True)
for val, fill, f_ in (('"Not paid"', amb, AMBF), ('"Paid"', grn, GRNF)):
    es.conditional_formatting.add("H6:H9", CellIsRule(operator="equal", formula=[val], fill=fill, font=f_))
label(es, "A13", "Due dates are the US federal dates for the tax year in Setup (a date on a weekend moves to the next business day). Change them for your state if they differ.", italic=True, size=9, color=GREY)
es.merge_cells("A13:H14")

# ---------- Summary ----------
sm = wb.create_sheet("Summary")
banner(sm, t, "Summary for your tax preparer", "Everything in one place. Updates from the other tabs. Print it or share it with your preparer.", 10)
widths(sm, {"A": 40, "B": 18, "C": 3, "D": 32, "E": 14, "F": 12})
sm.merge_cells("A4:B4"); c = sm["A4"]; c.value = '=Setup!B5&"  •  tax year "&Setup!B6&"  •  "&Setup!B7'; c.font = Font(name=F, size=13, bold=True, color=t.main)
BIZ = '{"1099-NEC (self-employed)","1099-K (marketplace)","Business income (no form)"}'
kpi = [("Documents received", f'=COUNTIF({DOCR("G")},"Received")&" of "&(COUNTIF({DOCR("G")},"Received")+COUNTIF({DOCR("G")},"Waiting")+COUNTIF({DOCR("G")},"Chase it"))', None),
       ("Documents to chase now", f'=COUNTIF({DOCR("G")},"Chase it")', "0"),
       ("Total income (all forms)", f"=Income!J{TI}", USD0),
       ("Federal tax already withheld", f"=Income!K{TI}", USD0),
       ("Self-employed gross income", f"=SUMPRODUCT(SUMIFS({INC('D')},{INC('A')},{BIZ}))", USD0),
       ("Business deductions", f'=SUMIFS({DED("G")},{DED("J")},1)', USD0),
       ("Mileage deduction", f'=SUMIFS({MIL("H")},{MIL("I")},1)', USD0),
       ("Home office (larger method)", "='Home Office'!B20", USD0),
       ("NET SELF-EMPLOYMENT PROFIT", "=B9-B10-B11-B12", '"$"#,##0;[Red]-"$"#,##0'),
       ("Estimated tax paid (federal)", "='Estimated Payments'!C11", USD0),
       ("Itemized total vs standard", "='Itemize vs Standard'!B17", None),
       ("Receipts missing (deductions)", f'=COUNTIFS({DED("H")},"No",{DED("J")},1)', "0"),
       ("Charity gifts needing a receipt", "=Charity!L9", "0"),
       ("Business miles", f'=SUMIFS({MIL("G")},{MIL("I")},1)', "#,##0")]
for i, (a, f_, fmt) in enumerate(kpi):
    r = 5 + i; label(sm, f"A{r}", a, bold=True, size=12); calc(sm, f"B{r}", f_, fmt, big=True); sm.row_dimensions[r].height = 26
sm["B13"].fill = PatternFill("solid", fgColor="E9DDC4")
for c_ in ("B6", "B16", "B17"):
    sm.conditional_formatting.add(c_, CellIsRule(operator="greaterThan", formula=["0"], fill=red, font=Font(name=F, size=16, bold=True, color="A12A1E")))
label(sm, "A20", "Self-employed gross = 1099-NEC + 1099-K + business income with no form. Note: 1099-K totals can include refunds or personal payments: your preparer adjusts for those.", italic=True, size=9, color=GREY)
sm.merge_cells("A20:B22")
header(sm, 4, ["Deductions by category", "Deductible", "Share"], t, start=4)
for i in range(NCAT):
    r = 5 + i
    calc(sm, f"D{r}", f"=Setup!D{13 + i}"); sm[f"D{r}"].alignment = Alignment(horizontal="left", indent=1); sm[f"D{r}"].font = Font(name=F, size=10)
    calc(sm, f"E{r}", f'=SUMIFS({DED("G")},{DED("D")},D{r},{DED("J")},1)', USD0)
    calc(sm, f"F{r}", f'=IF(SUM($E$5:$E${4 + NCAT})=0,"",E{r}/SUM($E$5:$E${4 + NCAT}))', "0%")
sm.conditional_formatting.add(f"F5:F{4 + NCAT}", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color="B8873B"))
sm.conditional_formatting.add(f"D5:F{4 + NCAT}", FormulaRule(formula=["$E5=0"], font=Font(name=F, size=10, color="B0B4BC")))
ch = BarChart(); ch.type = "bar"; ch.style = 10; ch.title = "Business deductions by category"; ch.height = 11; ch.width = 18
ch.add_data(Reference(sm, min_col=5, min_row=4, max_row=4 + NCAT), titles_from_data=True)
ch.set_categories(Reference(sm, min_col=4, min_row=5, max_row=4 + NCAT)); ch.legend = None
ch.series[0].graphicalProperties.solidFill = "B8873B"; ch.y_axis.majorGridlines = None
sm.add_chart(ch, "H4")

for ws in wb.worksheets: ws.sheet_properties.tabColor = t.main
wb.move_sheet("Summary", offset=-(len(wb.sheetnames) - 2))
wb.save(sys.argv[1]); print("saved", wb.sheetnames)
