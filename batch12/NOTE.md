# Batch 12 — 29 Nov 2026 (LISTED 29 Nov 20:25 PKT) — first batch under the DEMAND GATE

Status: built and checked in the scheduled cloud run (18:55-19:20 PKT). No Claude in Chrome in this run (scheduled task runs in the cloud without
"Require this computer"), so nothing was listed, pinned or deployed, and Etsy Stats / Etsy autocomplete / Google Trends / Pinterest Trends could not be read.
3 products, not 5: quality + demand over count. Each has partial gate evidence (below); the 19:45 follow-up must finish the gate in Chrome BEFORE listing:
(a) type the main keyword in Etsy search and confirm it autocompletes, (b) page 1 shows 2+ Bestseller badges or 500+ review listings,
(c) Google Trends US 90 days (all three are seasonal and timed 4-10 weeks before their peak). Fail = don't list; record the result in listings.json `demand`.

| Product | Lane | Price | Files | Demand evidence so far |
|---|---|---|---|---|
| 2027 Vision Board Kit (25 pages: 2026 review, word of the year, goals by 8 life areas, top-3 goals step plan, 12-month focus map, 2 board templates, title cut-outs, 24 life-area labels, 207 cut-out words/phrases in 6 type styles (4 pages), 48 affirmation cards, 24 original illustrated stickers, 12 original landscape 'photo' cards, 50-line bucket list, quarterly check-in) | b/d | 4.99 | 2 PDFs (~1.4 MB) | Many 2027 vision board kits selling now (Etsy, Stan, Payhip, DesignBundles); Etsy 1202671935 (12-week vision board) 583 ratings, shop 10k sales; Star Seller kit 4392832792 ($2.50 on sale). Peak late Dec-early Jan = 4-6 weeks ahead. |
| Savings Challenge Bundle (26 pages: 100 Envelope $5,050, $10K, $5K, $1K, $500 colour-in grids (amounts shuffled, each asserted to total exactly), 52 week + reverse with running totals, 365 day penny ($667.95), biweekly paycheck, emergency fund thermometer, fill-the-jar, vacation + Christmas funds, 8 sinking fund trackers + log, no spend month + year, cash envelope budget, deposit log, DIY 100 + 50, 8 cash-binder cards (true A6 in the A4 file, 4.1x5.3 in Letter), debt payoff colour-in) | b (money) | 3.99 | 2 PDFs (~2 MB) | Etsy 1467849904 ($10K / 100 envelope tracker): 87 reviews, "5 views in the last 24 hours", shop 37.4k sales, $1.60 on sale. Many bundles (52 week + 100 envelope + no spend). Peak January (New Year) = 4-6 weeks ahead. |
| Valentine's & Galentine's Party Games (28 pages: 20 unique bingo cards + 40 caller cards, 24-question love trivia + key (facts checked), would you rather (20), most likely to (20), find the guest who (20), word scramble + word search + finish the love phrase (+ keys), couples quiz (20), 8 Galentine's awards, 24 conversation cards, 12 truth + 12 dare, fill-in love story, score sheet + prize tags) | d/g | 4.99 | 2 PDFs (~0.9 MB) | Etsy 1146833763 (Galentine's games bundle): Star Seller, 106 reviews, 1,353 favourites, shop 48.9k sales, 8 games at $7.44 on sale (ours: 12 games + 20 bingo cards). Valentine's = SALES-PLAN seasonal priority. |

Not built (failed or unproven): baby shower games (huge evergreen demand but no rising trend: gate c), 100th day of school (peak too far / unverified).
Double down on winners: not checked (no Etsy Stats this run; last read 28 Nov: 0 orders, 16 visits/30 days, no listing with 3+ favourites).

Checks: every page of all 3 PDFs viewed (contact sheets) and fixed: savings 50-space grids (no orphan row), jar coins inside the glass, plane over title,
penny grid too small, no-spend-year spacing, cover redesigned with a half-coloured 100 envelope card; games: finish-the-phrase blanks missing (quoting bug),
cover filled with bingo / would-you-rather / award previews; vision: cover spacing. Every scene, pin, listing image and centre crop viewed; fans now end on the cover.

Listing (next run with Chrome): copy the kids Valentine cards 4627577916 (games) and the 2027 calendar 4626878631 (vision board, savings);
category Planner Templates (vision, savings) / Party Games or Greeting Cards (games); sections: Planners & Trackers; party lane now has 3 products
(Christmas party games, NYE games, Valentine games) -> create Etsy section "Party Games" and Pinterest board "Party Printables".
Videos: /home/claude/etsy/batch12/video/<slug>.mp4. Pins: 3 pin-a queued at queue positions 29-31 (trend order: vision board, savings, Valentine), pin-b's at the end; fill `link` from etsy_url.

Rebuild (built files are not committed):
```
B=/home/claude/etsy/batch12; mkdir -p $B/{files,demo,images,scenes,upload,pages,video}; cd tools
python3 b12_vision.py $B/files; python3 b12_savings.py $B/files; python3 b12_valgames.py $B/files
S="2027-vision-board-kit savings-challenge-printable-bundle valentines-galentines-party-games"
for s in $S; do mkdir -p $B/pages/$s; pdftoppm -r 110 -png $B/files/$s-US-Letter.pdf $B/pages/$s/p; done
PRODUCTS=products_b12 python3 scenes.py $B/pages $B/demo $B/scenes $S; PRODUCTS=products_b12 python3 mockups.py $B/files $B/images $S
python3 listing_b12.py $B ../batch12 ../pins/batch12
for s in $S; do ./mkvid.sh $B/video/$s.mp4 $B/upload/$s-{1,2,3,4,5}.jpg; done
```

## 29 Nov 2026 20:00-20:25 PKT (main chat, Chrome) - LISTED
- Demand gate finished in Chrome: all 3 PASS (Etsy autocomplete hits + page-1 badges/review counts; see listings.json `demand`).
- Etsy: vision board kit 4628227763 (copy of 4626878631, category changed Wall Calendars -> Planner Templates), savings bundle 4628240502 (-> Personal Finance Templates), Valentine's & Galentine's games 4628231771 (copy of 4627577916, Valentines Cards -> Party Games). Photos 1,3,4,5,2 + 11 s video, 2 PDFs each, 13 tags verified, AI disclosure kept, $0.20 fee each. Etsy active 46.
