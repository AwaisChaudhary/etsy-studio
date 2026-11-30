# Batch 13 — 30 Nov 2026 (BUILT, NOT LISTED) — DEMAND GATE run

Status: built and checked in the scheduled cloud run (18:55-19:40 PKT). No Claude in Chrome in this run (cloud task without "Require this computer"),
so nothing was listed, pinned or deployed, and Etsy Stats / Etsy autocomplete / Google Trends / Pinterest Trends could not be read.
New this run: Etsy /market/ search pages CAN be read with a plain web fetch (no login), so gate (b) evidence below is real page-1 data.
3 products, not 5: these three passed gate (b) clearly; others were weaker (see bottom). The 19:45 follow-up must finish (a) autocomplete
and (c) Trends in Chrome BEFORE listing; fail = don't list, record in listings.json `demand`.

| Product | Lane | Price | Files | Gate (b) evidence (Etsy page 1, read 30 Nov) | Gate (c) timing |
|---|---|---|---|---|---|
| Kids Valentine's Day Activity Pack (60 pages: 12 colouring, 4 word searches, 3 mazes, 2 scrambles, class bingo 12 unique cards + 24 calling cards, I spy, colour by number + by adding, 2 dot-to-dots, 2 tracing, things I love, love note, all about my Valentine, LOVE poem, 14 days of kindness, heart adding, count & graph, patterns, 8 cards to colour, 4 bookmarks, crown, card-box decorations, tic-tac-toe, roll a love monster, draw the other half, would you rather, certificate, 8 answer pages) | h/d | 3.99 | 2 PDFs (1.6 MB each) | /market/valentines_day_printable_activity_bundle: 65-activity bundle 17k reviews ($2), 40-page bundle 2.6k, coloring/word search bundle 2.4k; /market/valentines_kids_activity_sheets: escape room 2.8k, 'Things I Love' 1.3k | Valentine's 14 Feb; classroom buying from January; SALES-PLAN "Valentine's now" |
| 2027 Meal Planner Binder (43 pages: 12 dated 2027 months, 3 weekly styles, prep, daily, 2 grocery lists, staples checklist, pantry/fridge/freezer/spice inventories, grocery budget, takeout, favourites, 100 dinner ideas, 4-week rotation, theme nights, leftovers + freezer logs, 3 recipe layouts + 4x6 cards, recipes to try, lunchbox, holiday planner, cooking timeline, conversions, USDA safe temps) | b | 4.99 | 2 PDFs (0.4 MB each) | /market/weekly_meal_planner_printable: 16.5k-review ($1.68) and 9.8k-review ($2.40) printables, 19.3k notepad, 3.4k Google Sheets; /market/best_selling_meal_planner: 16.5k, 9.8k, 5.7k, 5.4k. Leaders are 9-page sheets; one 60-page binder at $11.99 has 0 reviews | New Year meal-planning peak in January = 4-6 weeks ahead |
| 2026 Tax Organizer & Deduction Tracker (xlsx, 12 tabs: Summary + chart, Setup with 2026 IRS figures as editable inputs, 40-form document checklist with Chase it flags, income by form, 1,000-row Schedule C style deductions (meals 50%, business-use %), mileage at 72.5c, home office simplified vs regular, charity with receipt / Form 8283 flags, medical vs 7.5% AGI, itemize vs standard, estimated payments) | a | 7.99 | 1 xlsx, 6,034 formulas, 0 errors (LibreOffice recalc) | /market/self_employed_tax_organizer_printable: 'Tax Deduction Tracker Google Sheets' 11.2k reviews ($8.85) and 3.3k reviews ($8.99); /market/tax_preparation_checklist: tax prep checklist 315 reviews ($2.24); 'Ultimate Tax Organizer' (Oct 2026) 19 reviews / 159 favourites | Tax season Jan-Apr 2027; listing 5-8 weeks before the January rise |

2026 tax figures used (editable yellow cells, from IRS releases): mileage 72.5c (IR-2025-128), standard deduction $16,100 / $32,200 / $24,150 HoH, SALT cap $40,400,
non-itemizer cash charity $1,000 / $2,000 MFJ. Formula checks: phone 576 x 50% = 288; meal 64.80 x 50% = 32.40; 163.8 miles x 0.725 = $118.76; home office regular 11.2% x $21,300 = $2,385.60 > simplified $700;
medical $4,196 < floor $5,100 -> $0; charity $300 gift without receipt flagged; SE profit 28,900 - 3,781 - 119 - 2,386 = $22,615.
Not built: wedding planner printable (gate b passes: 24.8k, 8.3k, 1.1k-review listings on /market/wedding_planner_best_sellers, engagement season now) but leaders are 160-450 pages;
build it next as a 150+ page binder (spin-off of the wedding budget sheet). 75 Hard tracker: skipped (trademark). Baby shower games: still no rising trend.
Double down on winners: not checked (no Etsy Stats this run; last read 29 Nov: 0 orders, 21 visits/30 days, no listing with 3+ favourites).
Google Sheets "make a copy" link for the tax sheet (SALES-PLAN rule 3): needs Chrome (Drive), do it in the follow-up.

Checks: every page of both PDFs viewed (contact sheets) and fixed: heart strokes scaled with the shape (mandala, bingo FREE squares, bookmarks, kindness hearts filled black)
-> non-scaling stroke; dot-to-dot heart re-spaced by arc length; long tracing words no longer cut off; adding-page pictures enlarged; 100 dinner ideas counted (assert = 100);
every word search answer asserted; 12 bingo cards asserted unique. Every listing image, both pins and the hero centre crop viewed; meal "What's inside" panel overflowed -> bullets shortened.

Listing (follow-up with Chrome): copy the kids Valentine cards 4627577916 (activity pack -> category Party Games or Kids' crafts/Activities, section Party Printables),
the savings bundle 4628240502 (meal planner -> Planner Templates, section Planners & Trackers) and the bookkeeping sheet 4627573028 (tax -> Bookkeeping Templates, section Business Spreadsheets).
Photos 1-5 + 11 s video (/home/claude/etsy/batch13/video/<slug>.mp4), AI disclosure, qty 999. Pins: 3 pin-a queued at queue positions 32-34 (meal, tax, Valentine kids),
pin-b's at the end; replace `link` "TBD..." with etsy_url.

Rebuild (built files are not committed):
```
B=/home/claude/etsy/batch13; mkdir -p $B/{files,demo,images,scenes,upload,pages,video}; cd tools
python3 b13_valkids.py $B/files; python3 b13_meal.py $B/files
python3 p24_tax.py $B/files/2026-tax-organizer-deduction-tracker.xlsx && python3 /mnt/skills/public/xlsx/scripts/recalc.py $B/files/2026-tax-organizer-deduction-tracker.xlsx 90
cp $B/files/2026-tax-organizer-deduction-tracker.xlsx $B/demo/
for s in kids-valentines-day-activity-pack 2027-meal-planner-printable; do mkdir -p $B/pages/$s; pdftoppm -r 110 -png $B/files/$s-US-Letter.pdf $B/pages/$s/p; done
S="kids-valentines-day-activity-pack 2027-meal-planner-printable 2026-tax-organizer-deduction-tracker"
PRODUCTS=products_b13 python3 scenes.py $B/pages $B/demo $B/scenes $S; PRODUCTS=products_b13 python3 mockups.py $B/files $B/images $S
python3 listing_b13.py $B ../batch13 ../pins/batch13
for s in $S; do ./mkvid.sh $B/video/$s.mp4 $B/upload/$s-{1,2,3,4,5}.jpg; done
```
