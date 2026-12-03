"""Write batch14/listings.json, upload-ready JPGs and pin JPGs. Usage: python3 listing_b14.py <build_dir> <repo_batch_dir> <repo_pins_dir>"""
import json, pathlib, sys
from PIL import Image
from products import AI_NOTE, DIGITAL
from products_b14 import P
B, R, PIN = (pathlib.Path(a) for a in sys.argv[1:4])
up = B / "upload"; up.mkdir(exist_ok=True); PIN.mkdir(parents=True, exist_ok=True)
out = []
for p in P:
    s = p["slug"]; f = B / "files"
    if s == "2027-digital-planner":
        files = ["2027-digital-planner-Sunday-Start.pdf", "2027-digital-planner-Monday-Start.pdf", "2027-digital-planner-stickers-PNG.zip"]
        what = ("2 hyperlinked PDF files (502 landscape pages each): a Sunday-start and a Monday-start version, plus a ZIP of 137 transparent PNG stickers. "
                "Works in GoodNotes, Notability, Noteshelf, Xodo, Samsung Notes, Penly and any PDF app that keeps links, on iPad, Android tablets and computers.")
        steps = ["1. Buy and download instantly from your Etsy Purchases page (on a computer, or in a browser on your tablet).",
                 "2. Open the PDF in your note-taking app (GoodNotes: + > Import; Notability: Import > file).",
                 "3. Tap the month tabs, dates and week strips to jump around, write with your stylus and paste stickers from the sticker sheets."]
        lic = "For personal use only. Please don't share or resell the files. This is a digital planner: it is not meant for printing (it will print, but is laid out for a tablet screen)."
    else:
        files = ["wedding-planner-printable-US-Letter.pdf", "wedding-planner-printable-A4.pdf"]
        what = "2 PDF files (185 pages each): US Letter (8.5 x 11 in) and A4."
        steps = ["1. Buy and download instantly from your Etsy Purchases page.", "2. Print the pages you need at 100% / actual size (print guest lists, checklists and notes as often as you like).",
                 "3. Hole-punch into a 1.5-2 inch binder with tab dividers: each section starts with its own divider page."]
        lic = "For personal use: print as many copies as you like for your own wedding, or as a gift for a couple. Please don't share or resell the files. Marriage licence and name-change rules vary by state: check your local office."
    imgs = [B / "scenes" / s / "etsy-hero.png"] + [B / "images" / s / n for n in ("2-features.png", "3-detail.png", "4-detail.png", "5-how-it-works.png")]
    for x in files: assert (f / x).exists() and (f / x).stat().st_size < 3.8e6, x
    body = [p["hook"], "", "WHAT YOU GET", *[f"• {b}" for b in p["bullets"]], "", "INSIDE", ", ".join(p["inside"]) + ".", "", "FILES", what, "",
            "HOW IT WORKS", *steps, "", "PLEASE NOTE", DIGITAL, lic, AI_NOTE, "", "Questions? Send us a message, we're happy to help."]
    jp = []
    for i, im in enumerate(imgs):
        t = up / f"{s}-{i + 1}.jpg"; Image.open(im).convert("RGB").save(t, "JPEG", quality=90); jp.append(t.name)
        assert t.stat().st_size < 3.8e6
    for n in ("pin-a", "pin-b"):
        Image.open(B / "scenes" / s / f"{n}.png").convert("RGB").save(PIN / f"{s}-{n}.jpg", "JPEG", quality=88)
    et = p["etsy_title"]
    assert len(et) <= 140 and all(et.count(c) <= 1 for c in "%&:"), et
    assert len(p["tags"]) == 13 and all(len(t) <= 20 for t in p["tags"]) and len(set(p["tags"])) == 13, p["tags"]
    out.append(dict(slug=s, lane=p["lane"], name=p["name"], price=p["price"], title=p["title"], etsy_title=et, tags=p["tags"], description="\n".join(body),
                    files=files, upload_images=jp, video=f"video/{s}.mp4", listed=False, etsy_url=None, demand=p["demand"], etsy_section=p["section"], etsy_category=p["category"]))
    print(s, len(et), "chars", files)
R.mkdir(exist_ok=True)
(R / "listings.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
