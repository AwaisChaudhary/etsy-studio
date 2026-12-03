"""Original digital planner stickers (batch 14): 32 labels, 24 icons, 8 sticky notes, 8 washi strips, 31 date circles, 7 day chips,
12 month banners, 5 moods, 6 highlighters, 4 arrows/banners = 137 stickers. Drawn here as SVG.
sticker_pages() -> 4 HTML bodies for the planner PDF; export_png(dir) -> transparent PNGs (3x) + ZIP."""
import calendar, pathlib, sys, zipfile
INK, SAGE, CLAY, SAND = "#2b2f2a", "#6f8a6b", "#c47a53", "#ebe3d4"
COLS = ["#c9d6e3", "#e9c9cf", "#d8e2c6", "#f1dcc0", "#cfe0d6", "#f0d0b8", "#d6d0e6", "#f2e2b6", "#e3c9b6", "#c9dcd2", "#d9c3c3", "#cbd5dc"]
DEEP = ["#5f7d9a", "#b9606f", "#6f8a6b", "#c47a53", "#4f8a78", "#c96f45", "#7d6fa6", "#b8913a"]

LABELS = ["Pay day", "Bills due", "Appointment", "Birthday", "Meeting", "Deadline", "Workout", "Meal prep", "Self care", "Date night", "Family time", "Laundry",
          "Clean", "Groceries", "Phone call", "Travel", "Vacation", "School", "Work", "Rest day", "Coffee date", "Reading", "Me time", "Garden",
          "Pet care", "Party", "Holiday", "Plan ahead", "Important!", "Don't forget", "To do", "Done!"]
ICONS = {
 "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 "star": '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
 "coffee": '<path d="M5 9h11v5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5z M16 10.5h1.5a2.3 2.3 0 0 1 0 4.6H16 M8 3.5v2.5 M11 3.5v2.5 M14 3.5v2.5"/>',
 "book": '<path d="M12 6c-2-1.6-5-2-8-1.5v14c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5v-14c-3-.5-6-.1-8 1.5z M12 6v14"/>',
 "dumbbell": '<path d="M3 10v4 M6 7.5v9 M18 7.5v9 M21 10v4 M6 12h12"/>',
 "leaf": '<path d="M5 19C5 10 11 5 20 4c0 9-5 15-15 15z M5 19l8-8"/>',
 "cake": '<path d="M4 20h16 M5 20v-7h14v7 M5 15.5c2 1.5 4.5 1.5 7 0s5-1.5 7 0 M12 13V9.5 M12 7.5c-1-1 0-2.5 0-3.5 0 1 1 2.5 0 3.5z"/>',
 "gift": '<path d="M4 10h16v4H4z M5.5 14h13v6h-13z M12 10v10 M12 10c-2-4-6.5-4-5.5-.5 M12 10c2-4 6.5-4 5.5-.5"/>',
 "plane": '<path d="M3 11.5l18-7.5-6.5 17-3.5-7.5z M11 13.5l4.5-5"/>',
 "home": '<path d="M4 11l8-7 8 7 M6 9.5V20h12V9.5 M10 20v-5h4v5"/>',
 "money": '<circle cx="12" cy="12" r="8"/><path d="M14.5 9.2c-.6-.9-1.5-1.2-2.5-1.2-1.6 0-2.6.8-2.6 2s1 1.6 2.6 2 2.6.8 2.6 2-1 2-2.6 2c-1.1 0-2-.4-2.6-1.3 M12 6.5v11"/>',
 "phone": '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 17.5h2"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5 M12 19v2.5 M2.5 12H5 M19 12h2.5 M5.3 5.3l1.8 1.8 M16.9 16.9l1.8 1.8 M5.3 18.7l1.8-1.8 M16.9 7.1l1.8-1.8"/>',
 "moon": '<path d="M18.5 15A7.5 7.5 0 1 1 10 3.8a6.2 6.2 0 0 0 8.5 11.2z"/>',
 "cloud": '<path d="M7 18.5h10a4 4 0 0 0 .4-8 5.5 5.5 0 0 0-10.6 1.2A3.4 3.4 0 0 0 7 18.5z"/>',
 "water": '<path d="M12 3C8 9 6 12 6 15a6 6 0 0 0 12 0c0-3-2-6-6-12z"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7"/>',
 "flag": '<path d="M6 21V4 M6 4.5h11l-2.2 4 2.2 4H6"/>',
 "pin": '<path d="M12 21s-6-6-6-11a6 6 0 0 1 12 0c0 5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
 "music": '<path d="M9 17.5V6l10-2v11.5"/><circle cx="6.8" cy="17.5" r="2.3"/><circle cx="16.8" cy="15.5" r="2.3"/>',
 "paw": '<ellipse cx="12" cy="15.5" rx="4" ry="3.3"/><circle cx="6.5" cy="10.5" r="1.8"/><circle cx="9.8" cy="6.8" r="1.8"/><circle cx="14.2" cy="6.8" r="1.8"/><circle cx="17.5" cy="10.5" r="1.8"/>',
 "camera": '<path d="M4 8h3.5l1.8-2.6h5.4L16.5 8H20v11H4z"/><circle cx="12" cy="13.3" r="3.2"/>',
 "mail": '<rect x="3" y="6" width="18" height="12" rx="1.5"/><path d="M3.5 6.5l8.5 7 8.5-7"/>',
 "cart": '<path d="M3 4h3l2.4 10.5h10L21 7.5H7"/><circle cx="9.5" cy="18.5" r="1.5"/><circle cx="17" cy="18.5" r="1.5"/>',
}


def svg(w, h, inner, vb=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}" style="display:block">{inner}</svg>'


def label(t, i):
    w = max(96, 22 + len(t) * 8.2)
    c = COLS[i % 12]; d = DEEP[i % 8]
    return svg(w, 34, f'<rect x="1" y="1" width="{w - 2}" height="32" rx="16" fill="{c}" stroke="{d}" stroke-width="1.2"/><circle cx="16" cy="17" r="4" fill="{d}"/>'
                      f'<text x="{(w + 14) / 2}" y="21.5" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="12" fill="{INK}">{t}</text>')


def icon(k, i):
    c = COLS[i % 12]; d = DEEP[i % 8]
    return svg(62, 62, f'<circle cx="31" cy="31" r="29" fill="{c}"/><circle cx="31" cy="31" r="25.5" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="3 3"/>'
                       f'<g transform="translate(14.5 14.5) scale(1.375)" fill="none" stroke="{d}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</g>')


def sticky(i):
    c = COLS[(i * 3) % 12]
    ln = "".join(f'<path d="M16 {44 + j * 17}h98" stroke="{DEEP[i % 8]}" stroke-opacity=".25" stroke-width="1"/>' for j in range(5)) if i % 2 == 0 else ""
    return svg(132, 136, f'<path d="M6 6h120v100l-24 24H6z" fill="{c}"/><path d="M126 106h-20a4 4 0 0 0-4 4v20z" fill="{DEEP[i % 8]}" opacity=".35"/>'
                         f'<rect x="44" y="0" width="44" height="14" fill="#fff" opacity=".55" transform="rotate(-3 66 7)"/>{ln}')


def washi(i):
    c = COLS[(i * 5) % 12]; d = DEEP[i % 8]
    pat = ["".join(f'<path d="M{x} 0 l-12 36" stroke="{d}" stroke-opacity=".35" stroke-width="5"/>' for x in range(8, 230, 16)),
           "".join(f'<circle cx="{x}" cy="{12 + (k % 2) * 12}" r="2.6" fill="{d}" fill-opacity=".45"/>' for k, x in enumerate(range(10, 220, 12))),
           "".join(f'<rect x="{x}" y="0" width="10" height="36" fill="{d}" fill-opacity=".22"/>' for x in range(0, 220, 20)) + '<rect x="0" y="12" width="220" height="10" fill="' + d + '" fill-opacity=".22"/>',
           "".join(f'<path d="M{x} 18 q6 -9 12 0 t12 0" stroke="{d}" stroke-opacity=".5" stroke-width="1.6" fill="none"/>' for x in range(0, 220, 24))][i % 4]
    edge = "M0 0 l4 4 -4 4 4 4 -4 4 4 4 -4 4 4 4 -4 4 4 4 V36 H220 l-4 -4 4 -4 -4 -4 4 -4 -4 -4 4 -4 -4 -4 4 -4 -4 -4 V0 Z"
    return svg(220, 36, f'<defs><clipPath id="wc{i}"><path d="{edge}"/></clipPath></defs><g clip-path="url(#wc{i})"><rect width="220" height="36" fill="{c}" opacity=".92"/>{pat}</g>')


def date(n):
    c = COLS[n % 12]
    return svg(40, 40, f'<circle cx="20" cy="20" r="18.5" fill="{c}" stroke="{INK}" stroke-width="1"/><text x="20" y="25" text-anchor="middle" font-family="Lora" font-weight="700" font-size="15" fill="{INK}">{n}</text>')


def chip(t, i):
    return svg(62, 28, f'<rect x="1" y="1" width="60" height="26" rx="6" fill="{INK}"/><text x="31" y="18.5" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="11" letter-spacing="1.5" fill="#fff">{t}</text>')


def banner(t, i):
    c = COLS[i % 12]; d = DEEP[i % 8]
    return svg(170, 42, f'<path d="M0 8h14v30H0l6-15z" fill="{d}" opacity=".6"/><path d="M170 8h-14v30h14l-6-15z" fill="{d}" opacity=".6"/>'
                        f'<rect x="12" y="2" width="146" height="32" rx="3" fill="{c}" stroke="{d}" stroke-width="1.2"/>'
                        f'<text x="85" y="24" text-anchor="middle" font-family="Lora" font-style="italic" font-weight="700" font-size="17" fill="{INK}">{t}</text>')


def mood(k):
    mouths = ["M17 30 Q26 40 35 30", "M17 31 Q26 36 35 31", "M17 33 H35", "M17 35 Q26 30 35 35", "M17 37 Q26 28 35 37"]
    cols = ["#f2e2b6", "#d8e2c6", "#c9d6e3", "#d6d0e6", "#e9c9cf"]
    words = ["great", "good", "okay", "meh", "rough"]
    return svg(52, 64, f'<circle cx="26" cy="26" r="24" fill="{cols[k]}" stroke="{INK}" stroke-width="1.3"/><circle cx="18.5" cy="21" r="2.2" fill="{INK}"/><circle cx="33.5" cy="21" r="2.2" fill="{INK}"/>'
                       f'<path d="{mouths[k]}" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/><text x="26" y="62" text-anchor="middle" font-family="Poppins" font-size="9" fill="{INK}">{words[k]}</text>')


def highlight(i):
    c = ["#f2e2b6", "#e9c9cf", "#d8e2c6", "#c9d6e3", "#f0d0b8", "#d6d0e6"][i]
    return svg(200, 26, f'<path d="M4 5 Q100 1 196 4 L194 22 Q100 26 6 22 Z" fill="{c}" opacity=".9"/>')


def arrow(i):
    shapes = [f'<path d="M6 26 Q60 2 112 20" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/><path d="M100 12 L113 20 L99 28" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/>',
              f'<path d="M6 18 H108" stroke="{CLAY}" stroke-width="2.4" stroke-dasharray="6 5" stroke-linecap="round"/><path d="M98 9 L110 18 L98 27" stroke="{CLAY}" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
              f'<path d="M8 30 C30 0 60 40 80 12 S108 8 112 14" stroke="{SAGE}" stroke-width="2" fill="none" stroke-linecap="round"/><path d="M101 7 L113 14 L102 22" stroke="{SAGE}" stroke-width="2" fill="none" stroke-linecap="round"/>',
              f'<rect x="4" y="4" width="112" height="28" rx="14" fill="none" stroke="{CLAY}" stroke-width="2" stroke-dasharray="1 5" stroke-linecap="round"/>']
    return svg(120, 36, shapes[i])


def all_stickers():
    S = []
    S += [(f"label-{t.lower().replace(' ', '-').replace('!', '').replace(chr(39), '')}", label(t, i)) for i, t in enumerate(LABELS)]
    S += [(f"icon-{k}", icon(k, i)) for i, k in enumerate(ICONS)]
    S += [(f"sticky-note-{i + 1}", sticky(i)) for i in range(8)]
    S += [(f"washi-{i + 1}", washi(i)) for i in range(8)]
    S += [(f"date-{n:02d}", date(n)) for n in range(1, 32)]
    S += [(f"day-{t.lower()}", chip(t, i)) for i, t in enumerate(["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"])]
    S += [(f"month-{m.lower()}", banner(m, i)) for i, m in enumerate(calendar.month_name[1:])]
    S += [(f"mood-{k + 1}", mood(k)) for k in range(5)]
    S += [(f"highlight-{i + 1}", highlight(i)) for i in range(6)]
    S += [(f"arrow-{i + 1}", arrow(i)) for i in range(4)]
    return S


def sticker_pages():
    S = dict(all_stickers())
    def grp(prefix, gap=12):
        return f'<div style="display:flex;flex-wrap:wrap;gap:{gap}px;align-items:center">' + "".join(v for k, v in S.items() if k.startswith(prefix)) + "</div>"
    lab = '<div class="lab" style="margin:10px 0 8px">{}</div>'
    return [lab.format("LABELS") + grp("label-", 10),
            lab.format("ICONS") + grp("icon-", 14) + lab.format("MOODS") + grp("mood-", 18),
            lab.format("STICKY NOTES") + grp("sticky-", 14) + lab.format("WASHI TAPE") + grp("washi-", 12),
            lab.format("DATES") + grp("date-", 8) + lab.format("DAYS") + grp("day-", 8) + lab.format("MONTHS") + grp("month-", 8)
            + lab.format("HIGHLIGHTS + ARROWS") + grp("highlight-", 10) + '<div style="height:8px"></div>' + grp("arrow-", 16)]


def export_png(out_dir):
    from playwright.sync_api import sync_playwright
    d = pathlib.Path(out_dir); d.mkdir(parents=True, exist_ok=True)
    S = all_stickers()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(device_scale_factor=4)
        html = "<html><body style='margin:0;background:transparent'>" + "".join(f'<div id="s{i}" style="display:inline-block;padding:2px">{v}</div>' for i, (k, v) in enumerate(S)) + "</body></html>"
        pg.set_content(html); pg.wait_for_timeout(300)
        for i, (k, v) in enumerate(S):
            pg.locator(f"#s{i}").screenshot(path=str(d / f"{k}.png"), omit_background=True)
        b.close()
    return [d / f"{k}.png" for k, _ in S]


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    files = export_png(out / "stickers")
    z = out / "2027-digital-planner-stickers-PNG.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files: zf.write(f, f"Purl-and-Paper-planner-stickers/{f.name}")
    print(len(files), "stickers", z, z.stat().st_size // 1024, "KB")
