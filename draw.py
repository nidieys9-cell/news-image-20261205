#!/usr/bin/env python3
"""Build-time generator for news-image-20261205.

Draws a 1024x1024 newspaper front page for Saturday 5 December
2026 with Pillow: a nameplate with the date, three lead headlines,
two columns of numbered regional briefs, a numbers box and a
footer. Writes entry.png next to this file. Not used at runtime.

Layout is computed in two passes: first every column is laid out
into a list of drawable rows (region headers and wrapped item
lines) at a candidate body size, then the largest size whose
taller column still fits the body area is chosen.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = (1024, 1024)
EDGE = 26            # outer margin
GAP = 24             # gap between the two text columns
PAPER = (252, 250, 244)
NAVY = (16, 32, 54)
INK = (20, 20, 20)
RED = (178, 34, 34)
MUTED = (96, 90, 78)
HAIR = (206, 200, 186)
PANEL = (240, 234, 220)

SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FALLBACK_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_cache = {}


def typeface(size, bold=False):
    """Return a TrueType font, trying Noto Sans then DejaVu Sans."""
    key = (size, bold)
    if key not in _cache:
        paths = (SANS_B, FALLBACK_B) if bold else (SANS, FALLBACK)
        face = None
        for path in paths:
            try:
                face = ImageFont.truetype(path, size)
                break
            except OSError:
                continue
        _cache[key] = face or ImageFont.load_default()
    return _cache[key]


def wrap_text(canvas, text, face, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    rows, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if canvas.textlength(trial, font=face) <= width:
            current = trial
        else:
            if current:
                rows.append(current)
            current = word
    if current:
        rows.append(current)
    return rows


# (region, [(number, brief), ...]) — left column first, then right.
COLUMNS = [
    [
        ("NORTH AMERICA", [
            (1, "Fort Hood firing squad set for 1 p.m. today - first US military execution in 65 years"),
            (2, "SpaceX Falcon 9 lifts off from Florida with MDA Earth-watch satellites"),
            (3, "Florida black bear hunt opens: 215 permits, season runs to 27 December"),
            (4, "Bitcoin under $49,000 on Saturday after breaking $50,000 on Friday"),
            (5, "CBS report links Nvidia distributor VSTECS to Chinese state and military"),
        ]),
        ("LATIN AMERICA", [
            (6, "Mercosur summit closes in Montevideo; Argentina takes the rotating chair"),
            (7, "Milei closes his party's youth congress in Rosario after the summit"),
        ]),
        ("EUROPE", [
            (8, "Germany summons Russia's envoy after drone damages its Kyiv embassy"),
            (9, "Satellite images show Russia expanding military sites near Finland"),
            (10, "Italy races to meet EU year-end quantum-safe encryption deadline"),
            (11, "Football: Bayern 1-0 Paderborn; PSG 2-0 Toulouse; Bologna 1-0 Roma"),
            (12, "Galatasaray 3-2 Rizespor; Sporting 3-2 Maritimo; Alaves 2-2 Espanyol"),
            (13, "Belgium's King Philippe wraps up two-day visit to Lebanon"),
        ]),
        ("MIDDLE EAST", [
            (14, "Houthi missile towards Riyadh destroyed early on Saturday, Saudis say"),
            (15, "Winter rain floods Gaza displacement camps, worsening conditions"),
            (16, "UAE president hosts Greek PM Mitsotakis in Abu Dhabi"),
            (17, "Iran-linked hackers stole US jail data and sent bomb threats, Reuters finds"),
        ]),
    ],
    [
        ("AFRICA", [
            (18, "Gambia votes for president: Barrow seeks a third term, 1.15m voters"),
            (19, "UN appeals for $2.8bn to fight hunger and famine risk in Horn of Africa"),
            (20, "World Soil Day observed around the globe"),
        ]),
        ("ASIA", [
            (21, "Hostages seized at Pakistan's Reko Diq copper mine; rescue operation under way"),
            (22, "Kim Jong Un wraps up China state visit after talks with Xi Jinping"),
            (23, "Asian Development Bank approves $350m education package for Bangladesh"),
            (24, "India: Reserve Bank announces monetary policy decision today"),
            (25, "India: CAT 2026 answer key out; four tigers found dead in Maharashtra"),
            (26, "India and US continue trade talks in New Delhi"),
            (27, "Taiwan cabinet refuses to countersign NT$20,000 cash handout bill"),
            (28, "Philippines: Sara Duterte testifies at impeachment trial, denies wealth claims"),
            (29, "Tesla's driver-assistance system launches in China as Level 2"),
            (30, "Vanuatu prime minister ends official visit to Vietnam"),
        ]),
        ("SPORT IN BRIEF", [
            (31, "Spain women 5-2 Venezuela; Germany women 9-0 Peru in friendlies"),
            (32, "Andhra and Baroda reach India's Syed Mushtaq Ali Trophy final"),
            (33, "Suruchi Singh takes bronze in 10m air pistol at ISSF World Cup Final"),
        ]),
    ],
]

LEADS = [
    "Gambia votes as Barrow seeks a third term",
    "Hostages seized at Pakistan's Reko Diq mine",
    "Fort Hood firing squad set for 1 p.m. today",
]

NUMBERS = [
    ("1.15m", "voters in Gambia's election"),
    ("1,773", "polling stations across Gambia"),
    ("9", "candidates on Gambia's ballot"),
    ("$2.8bn", "UN appeal for the Horn of Africa"),
    ("$350m", "ADB education package, Bangladesh"),
    ("$49,000", "Bitcoin's level on Saturday"),
    ("65 yrs", "since the last US military execution"),
    ("215", "Florida black bear permits"),
]


def layout_column(canvas, regions, width, body_face, lead_px):
    """Lay one column out into rows.

    Each row is (kind, text, x_offset, font, advance): the painter
    draws it at the current y and then moves down by advance.
    Kinds are 'region', 'num', 'body' and 'gap'. Returns
    (rows, total_height).
    """
    rows = []
    y = 0
    num_face = typeface(12, bold=True)
    head_face = typeface(14, bold=True)
    for region, items in regions:
        rows.append(("region", region, 0, head_face, 24))
        y += 24
        for number, brief in items:
            tag = f"{number}."
            tag_w = canvas.textlength(tag + " ", font=num_face)
            lines = wrap_text(canvas, brief, body_face, width - tag_w)
            for i, line in enumerate(lines):
                if i == 0:
                    rows.append(("num", tag, 0, num_face, 0))
                rows.append(("body", line, tag_w, body_face, lead_px))
                y += lead_px
            rows.append(("gap", "", 0, None, 6))
            y += 6
        rows.append(("gap", "", 0, None, 10))
        y += 10
    return rows, y


def paint_column(canvas, rows, x, top, col_w):
    """Paint pre-laid-out rows; returns the y just below the column."""
    y = top
    for kind, text, xoff, face, advance in rows:
        if kind == "region":
            canvas.rectangle([x, y + 2, x + 6, y + 16], fill=RED)
            canvas.text((x + 12, y), text, font=face, fill=RED)
            canvas.line([x, y + 21, x + col_w, y + 21], fill=HAIR, width=1)
        elif kind == "num":
            canvas.text((x, y), text, font=face, fill=RED)
        elif kind == "body":
            canvas.text((x + xoff, y), text, font=face, fill=INK)
        y += advance
    return y


def build():
    img = Image.new("RGB", PAGE, PAPER)
    canvas = ImageDraw.Draw(img)
    inner = PAGE[0] - 2 * EDGE

    # ---- top band -------------------------------------------------
    canvas.rectangle([0, 0, PAGE[0], 30], fill=NAVY)
    band = typeface(14, bold=True)
    canvas.text((EDGE, 7), "THE WORLD IN ONE PAGE", font=band, fill=PAPER)
    right = "33 STORIES  \u00b7  7 REGIONS  \u00b7  ONE PAGE"
    canvas.text((PAGE[0] - EDGE - canvas.textlength(right, font=band), 7),
                right, font=band, fill=PAPER)

    y = 42
    # ---- nameplate ------------------------------------------------
    name = typeface(20, bold=True)
    name_text = "T H E   S A T U R D A Y   G L O B E"
    tw = canvas.textlength(name_text, font=name)
    canvas.text(((PAGE[0] - tw) / 2, y), name_text, font=name, fill=NAVY)
    y += 28
    date_face = typeface(46, bold=True)
    date_text = "SATURDAY 5 DECEMBER 2026"
    tw = canvas.textlength(date_text, font=date_face)
    canvas.text(((PAGE[0] - tw) / 2, y), date_text, font=date_face, fill=INK)
    y += 58
    sub = typeface(15)
    sub_text = "33 stories, 7 regions \u2014 the day's world news on a single front page"
    tw = canvas.textlength(sub_text, font=sub)
    canvas.text(((PAGE[0] - tw) / 2, y), sub_text, font=sub, fill=MUTED)
    y += 26
    canvas.line([EDGE, y, PAGE[0] - EDGE, y], fill=INK, width=3)
    canvas.line([EDGE, y + 4, PAGE[0] - EDGE, y + 4], fill=INK, width=1)
    y += 14

    # ---- lead headlines -------------------------------------------
    lead_face = typeface(25, bold=True)
    for i, lead in enumerate(LEADS):
        canvas.rectangle([EDGE, y + 6, EDGE + 12, y + 18], fill=RED)
        canvas.text((EDGE + 20, y), lead, font=lead_face,
                    fill=RED if i == 0 else INK)
        y += 32
    canvas.line([EDGE, y + 2, PAGE[0] - EDGE, y + 2], fill=INK, width=1)
    y += 12

    body_top = y
    box_h = 140
    body_bottom = PAGE[1] - 40 - box_h - 10  # columns stop above the numbers strip
    col_w = (inner - GAP) // 2
    left_x = EDGE
    right_x = EDGE + col_w + GAP

    # ---- pick the largest body size that fits ----------------------
    chosen = None
    for size, lead_px in ((15, 19), (14, 18), (13, 16), (12, 15), (11, 14)):
        face = typeface(size)
        left_rows, left_h = layout_column(canvas, COLUMNS[0], col_w, face, lead_px)
        right_rows, right_h = layout_column(canvas, COLUMNS[1], col_w, face, lead_px)
        if body_top + max(left_h, right_h) <= body_bottom:
            chosen = (size, lead_px, left_rows, left_h, right_rows, right_h)
            break
    if chosen is None:
        size, lead_px = 11, 14
        face = typeface(size)
        left_rows, left_h = layout_column(canvas, COLUMNS[0], col_w, face, lead_px)
        right_rows, right_h = layout_column(canvas, COLUMNS[1], col_w, face, lead_px)
        chosen = (size, lead_px, left_rows, left_h, right_rows, right_h)
    size, lead_px, left_rows, left_h, right_rows, right_h = chosen
    print(f"body size={size} leading={lead_px} left_h={left_h} right_h={right_h}")

    # ---- column divider -------------------------------------------
    mid = EDGE + col_w + GAP // 2
    canvas.line([mid, body_top, mid, body_bottom - 4], fill=HAIR, width=1)

    left_end = paint_column(canvas, left_rows, left_x, body_top, col_w)
    right_end = paint_column(canvas, right_rows, right_x, body_top, col_w)
    assert left_end <= body_bottom, f"left column overflows: {left_end}"
    assert right_end <= body_bottom, f"right column overflows: {right_end}"

    # ---- numbers strip across the full width -----------------------
    strip_top = body_bottom + 10
    strip_bottom = PAGE[1] - 40
    canvas.rectangle([EDGE, strip_top, PAGE[0] - EDGE, strip_bottom],
                     fill=PANEL, outline=INK, width=1)
    canvas.text((EDGE + 12, strip_top + 8),
                "AT A GLANCE \u2014 THE DAY IN NUMBERS",
                font=typeface(13, bold=True), fill=RED)
    cell_w = inner // 4
    val_face = typeface(15, bold=True)
    lab_face = typeface(11)
    for i, (value, label) in enumerate(NUMBERS):
        col = i % 4
        row = i // 4
        cx = EDGE + 12 + col * cell_w
        cy = strip_top + 36 + row * 46
        canvas.text((cx, cy), value, font=val_face, fill=NAVY)
        canvas.text((cx, cy + 21), label, font=lab_face, fill=INK)

    # ---- footer ----------------------------------------------------
    canvas.line([EDGE, PAGE[1] - 32, PAGE[0] - EDGE, PAGE[1] - 32], fill=INK, width=2)
    foot = typeface(12)
    foot_text = ("Saturday 5 December 2026  \u00b7  33 stories  \u00b7  7 regions  "
                 "\u00b7  Full fact list: NEWS.md")
    fw = canvas.textlength(foot_text, font=foot)
    canvas.text(((PAGE[0] - fw) / 2, PAGE[1] - 25), foot_text, font=foot, fill=MUTED)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} left_end={left_end} right_end={right_end}")


if __name__ == "__main__":
    build()
