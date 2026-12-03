# Batch 14 — 3 Dec 2026 (BUILT, NOT LISTED) — DEMAND GATE run

Status: built and checked in the scheduled cloud run (~18:55-19:30 PKT). No Claude in Chrome in this run (cloud task without "Require this computer"),
so nothing was listed, pinned or deployed, and Etsy Stats / Etsy autocomplete / Google Trends / Pinterest Trends could not be read.
Web fetch only reads Etsy pages whose URL already appeared in a search result (built /market/ URLs were refused this run), so gate (b) evidence is from
etsy.com/market/goodnotes_planner + individual competitor listings (3 Dec) and the 30 Nov wedding best-seller page.
2 products, not 5: both pass gate (b) strongly and are timed for their season; the other idea checked (Valentine love coupon book) had no
verifiable sales evidence this run (listings read had 0-33 reviews, no badges), so it was NOT built.

| Product | Lane | Price | Files | Gate (b) evidence | Gate (c) timing |
|---|---|---|---|---|---|
| 2027 Digital Planner (502 hyperlinked landscape pages: year at a glance with 365 linked dates, goals, vision, year in pixels, birthdays; per month calendar with linked dates + week links, goals/review, 15-habit tracker, budget; 53 dated weekly spreads; 365 dated daily pages with prev/next/week/month links; reading, meals, fitness, savings, brain dump, project, travel, contacts; notes hub + 16 notes; 4 sticker sheets) | b (new: digital) | 4.99 | Sunday-start PDF 2.6 MB, Monday-start PDF 2.6 MB (10,700+ internal links each, 0 broken), 137 transparent PNG stickers ZIP 1.6 MB | /market/goodnotes_planner page 1: 10.5k, 9.7k, 8k, 6.5k, 1.4k-review planners ($0.95-25); Star Seller LetsPlanPlanners (53.4k sales) sells a 2027 GoodNotes planner at $4.98 | new-year planner peak late Dec-Jan = 4-6 weeks ahead |
| Wedding Planner Binder (185 pages, 16 sections with dividers: 12 pre-written timeline checklists, budget overview with typical %, expense log, payments, Jan 2027-Jun 2028 calendar, 5 "questions to ask" lists, 14 vendor compare + booked pages, 250-guest list, RSVP + meals, accommodation, wedding party, attire, ceremony, vows, reception, music, menu, cake, flowers, decor, 18-table seating plan, pre-written shot list, day-of timeline in 15-min steps, emergency kit, celebrations, stationery, gifts, thank-yous, honeymoon, name change, notes, inspiration) | g wedding + b | 5.99 | US Letter + A4 PDFs, 1.0 MB each | /market/wedding_planner_best_sellers (30 Nov): 24.8k, 8.3k, 1.1k-review listings; 3 Dec: Star Seller BeautifullyLostShop 160+ page planner 159 reviews / 1,503 favourites at $11.31; 200+ page binder $33.94 | engagement season Dec-Feb, planning starts January |

Gate (a) Etsy autocomplete + Google/Pinterest Trends: NOT read (no browser). The 19:45 follow-up must confirm 'digital planner 2027' / 'goodnotes planner' and
'wedding planner printable' autocomplete before listing; fail = don't list, record in listings.json `demand`.
Double down on winners: not checked (no Etsy Stats this run; last read 30 Nov: 0 orders, 25 visits/30 days, no listing with 3+ favourites).
Wedding: with the wedding budget sheet (batch 10) this is the 2nd wedding product; at the 3rd create Etsy section + Pinterest board "Wedding Planning".

Checks: digital planner: every section type viewed (cover, index, year, goals, vision, pixels, birthdays, month, goals, habits, budget, week, day, 8 life pages,
notes hub, notes, 4 sticker sheets); all 499 href targets exist (script check); pypdf: 10,714 / 10,716 link annotations, all internal. File size: CSS border-radius
made Chrome's PDF 9.7 MB, so the design uses square corners (radius only on the cover button + savings circles) and qpdf object streams -> 2.6 MB.
Wedding: all 185 pages viewed in contact sheets; day-of timeline changed to 15-minute steps (page 2 had only 4 rows of evening); A4 checked.
Listing images: every image, both pin pairs and the hero centre square viewed; digital planner features panel, callout positions (computed from page layout) and pin-b title overlap fixed.

Listing (follow-up with Chrome): copy the 2027 meal planner 4628995149 for both (category Planner Templates; digital planner section Planners & Trackers,
wedding section Party Printables or Planners & Trackers). Photos 1-5 (upload/<slug>-N.jpg) + 11 s video (video/<slug>.mp4), AI disclosure, qty 999.
Digital planner: 3 files (2 PDFs + stickers ZIP). Pins: 2 pin-a queued at positions 36-37 (wedding first, then digital planner), pin-b's at the end;
replace `link` "TBD..." with etsy_url. Site: add both to SHOP in site/build.py once listed.

Rebuild (built files are not committed):
```
B=/home/claude/etsy/batch14; mkdir -p $B/{files,images,scenes,upload,pages,video,demo}; cd tools
python3 b14_digital.py $B/files && python3 b14_stickers.py $B/files && python3 b14_wedding.py $B/files
for f in $B/files/*.pdf; do qpdf --object-streams=generate --recompress-flate --compression-level=9 $f /tmp/q.pdf && mv /tmp/q.pdf $f; done
mkdir -p $B/pages/2027-digital-planner; for n in 1 2 3 4 8 9 10 11 57 113 474 482 499 500 502; do pdftoppm -r 150 -png -f $n -l $n -singlefile $B/files/2027-digital-planner-Sunday-Start.pdf $B/pages/2027-digital-planner/p-$(printf %03d $n); done
python3 b14_dp_images.py $B/pages/2027-digital-planner $B/scenes $B/images
mkdir -p $B/pages/wedding-planner-printable; pdftoppm -r 110 -png $B/files/wedding-planner-printable-US-Letter.pdf $B/pages/wedding-planner-printable/p
PRODUCTS=products_b14 python3 scenes.py $B/pages $B/demo $B/scenes wedding-planner-printable; PRODUCTS=products_b14 python3 mockups.py $B/files $B/images wedding-planner-printable
python3 listing_b14.py $B ../batch14 ../pins/batch14
for s in 2027-digital-planner wedding-planner-printable; do ./mkvid.sh $B/video/$s.mp4 $B/upload/$s-{1,2,3,4,5}.jpg; done
```
