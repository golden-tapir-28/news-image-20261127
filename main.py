#!/usr/bin/env python3
"""THE WORLD - Friday 27 November 2026.

Draws a one-page newspaper front page summing up the world news of
Friday 27 November 2026: 35 verified stories from 7 regions plus 11
briefs. Deterministic: no network, no randomness, no timestamps.
Writes entry.png (1024x1024) to ./entry.png or $MAKEFUN_OUTPUT_DIR.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (163, 22, 33)
GREY = (90, 86, 78)
LIGHT = (232, 226, 210)
DARK = (28, 28, 30)
BLUE = (31, 58, 95)

SERIF_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
]
SERIF = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
]
SANS_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
SANS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]


def font(chain, size):
    for path in chain:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- stories
LEAD_KICKER = "DRONES OVER THE GULF  |  MIDDLE EAST"
LEAD_HEAD = "Iranian drones kill two Italians in Kuwait"
LEAD_DECK = (
    "Two Rheinmetall technicians die at a Kuwaiti air-defence station; "
    "Rome and Kuwait blame Tehran. Iran denies any role."
)

REGIONS = [
    ("NORTH AMERICA", [
        "Black Friday: cautious US shoppers spend on, despite inflation",
        "Trump calls pre-election GDP figures 'fake' and demands a probe",
        "US grounds flights to Washington's Reagan airport in storm",
        "Steelers cut Aaron Rodgers after benching row",
        "Abrego Garcia reaches Spain, ending deportation battle",
    ]),
    ("LATIN AMERICA", [
        "Brazil's mid-November inflation eases to 4.64%",
        "Mexico's president blasts DEA over tip lines",
        "Colombia police free 76 hostages after 17-hour siege",
        "Venezuela reveals public debt of $237.5 billion",
        "South America advances joint bid for 2035 Rugby World Cup",
    ]),
    ("EUROPE", [
        "UK net migration falls to lowest since 1997",
        "Depardieu to stand trial on rape charge, court rules",
        "Diesel tanker capsizes off Ibiza; one dead, oil spill feared",
        "EU leaders split over budget and $49bn Ukraine loan",
        "Serbia sets presidential election for 27 December",
    ]),
    ("MIDDLE EAST", [
        "Israeli strikes kill 10 in Gaza; Hamas weighs response",
        "Houthi attack hits Saudi refinery; Nepali worker killed",
        "Kushner urges Israel to drop 'permanent war' mindset",
        "Saudi jets strike Houthi-held parts of Yemen",
    ]),
    ("AFRICA", [
        "Congo Ebola cases pass 12,000; deaths reach 5,904",
        "Guinea-Bissau delays elections two years after coup",
        "Khartoum rejects Addis Ababa plan to end Sudan war",
        "Egypt detains driver in Cairo tanker crash that killed 31",
        "Kenyan court: US-backed Ebola centre broke the law",
    ]),
    ("ASIA-PACIFIC", [
        "Tokyo core inflation rises to 2.9%, above BOJ target",
        "Gukesh and Sindarov draw marathon Game 3 of chess final",
        "New Zealand 77-1 at lunch on day one of India Test",
        "India court: judge needed to confirm PMLA attachment",
        "Nepal declares 4,000 missing landslide victims dead",
    ]),
    ("GLOBAL & TECHNOLOGY", [
        "Musk: every US child to get two SpaceX shares",
        "Belgium opens Europe's largest satellite factory",
        "Russia's neighbours quit global landmine ban treaty",
        "65 terror suspects held in Mediterranean border sweep",
        "Russia hits two grain ships near Odesa ports",
    ]),
]

BRIEFS = [
    "ECB names Pablo Hernandez de Cos as next president",
    "Macron slams Le Pen 'arrogance' over acting in charge",
    "London train attacker guilty of attempted murder of 14",
    "Germany arrests two Iraqis over synagogue attack plot",
    "India approves Rs 11,000-crore factory-equipment scheme",
    "New Zealand's final election results due today",
    "Bangladesh arrests two police officers amid unrest",
    "Hong Kong marks anniversary of deadly tower fire",
    "Bangkok oil facility blast prompts evacuation alert",
    "French navy seizes suspected drug-smuggling vessel",
    "Andy Taylor, Duran Duran guitarist, dies at 65",
]


def draw_section(draw, x, y, width, title, stories, note=None):
    """Draw one region section; returns y after the section."""
    f_title = font(SANS_BOLD, 14)
    f_head = font(SANS_BOLD, 13)
    draw.rectangle([x, y, x + width, y + 20], fill=INK)
    draw.text((x + 6, y + 3), title, font=f_title, fill=PAPER)
    if note:
        f_note = font(SANS, 10)
        draw.text((x + width - draw.textlength(note, font=f_note) - 6, y + 4),
                  note, font=f_note, fill=(200, 196, 184))
    y += 26
    for s in stories:
        lines = wrap(draw, s, f_head, width - 10)[:2]
        for ln in lines:
            draw.text((x + 2, y), ln, font=f_head, fill=INK)
            y += 16
        y += 6
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 34  # margin
    cw = (W - 2 * mx - 20) // 2  # column width
    lx, rx = mx, mx + cw + 20

    # ---------------------------------------------------------- masthead
    f_mast = font(SERIF_BOLD, 88)
    d.text((W // 2, 6), "THE WORLD", font=f_mast, fill=INK, anchor="ma")
    d.line([(mx, 102), (W - mx, 102)], fill=INK, width=3)
    d.line([(mx, 106), (W - mx, 106)], fill=INK, width=1)
    f_date = font(SANS_BOLD, 17)
    d.text((W // 2, 112), "FRIDAY 27 NOVEMBER 2026",
           font=f_date, fill=RED, anchor="ma")
    f_tag = font(SANS, 11)
    d.text((W // 2, 134), "ONE DAY'S NEWS  ·  IN ONE IMAGE  ·  35 STORIES FROM 7 REGIONS",
           font=f_tag, fill=GREY, anchor="ma")
    d.line([(mx, 152), (W - mx, 152)], fill=INK, width=1)

    # ---------------------------------------------------------- lead box
    ly = 160
    d.rectangle([mx, ly, W - mx, ly + 132], fill=DARK)
    f_kick = font(SANS_BOLD, 12)
    d.text((mx + 14, ly + 10), LEAD_KICKER, font=f_kick, fill=(232, 120, 120))
    f_lhead = font(SERIF_BOLD, 40)
    d.text((mx + 14, ly + 30), LEAD_HEAD, font=f_lhead, fill=(250, 248, 240))
    f_deck = font(SERIF, 16)
    deck_lines = wrap(d, LEAD_DECK, f_deck, W - 2 * mx - 28)
    dy = ly + 82
    for ln in deck_lines:
        d.text((mx + 14, dy), ln, font=f_deck, fill=(214, 210, 198))
        dy += 21

    # ---------------------------------------------------------- columns
    y_left = 308
    y_right = 308
    left_regions = [REGIONS[0], REGIONS[1], REGIONS[2], REGIONS[6]]
    right_regions = [REGIONS[3], REGIONS[4], REGIONS[5]]

    for title, stories in left_regions:
        y_left = draw_section(d, lx, y_left, cw, title, stories)
        y_left += 10

    for title, stories in right_regions:
        note = "lead story above" if title == "MIDDLE EAST" else None
        y_right = draw_section(d, rx, y_right, cw, title, stories, note=note)
        y_right += 10

    # ---------------------------------------------------------- in brief
    by = y_right + 2
    f_title = font(SANS_BOLD, 14)
    d.rectangle([rx, by, rx + cw, by + 20], fill=RED)
    d.text((rx + 6, by + 3), "IN BRIEF", font=f_title, fill=PAPER)
    by += 26
    f_brief = font(SANS, 11)
    for b in BRIEFS:
        d.text((rx + 2, by), "•  " + b, font=f_brief, fill=INK)
        by += 17

    # ---------------------------------------------------------- footer
    fy = H - 26
    d.line([(mx, fy - 6), (W - mx, fy - 6)], fill=GREY, width=1)
    f_foot = font(SANS, 10)
    d.text((W // 2, fy), "THE WORLD — Friday 27 November 2026  ·  "
           "All stories verified from reports published 26–27 November 2026",
           font=f_foot, fill=GREY, anchor="ma")

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(outdir, exist_ok=True)
    img.save(os.path.join(outdir, "entry.png"), "PNG", optimize=True)


if __name__ == "__main__":
    main()
