#!/usr/bin/env python3
"""frontpage.py - draws entry.png: one newspaper front page that sums up the
world news of Friday 4 December 2026, for the make.fun bounty
news-image-20261204 ("Sum up 4 December's world news in one image").

The picture is drawn entirely in code with Pillow: no photographs, no
network, no randomness and no timestamps, so every run writes the same
bytes. main.py (the submitted entrypoint) simply copies the entry.png
rendered here into the output directory.

Every story below was reported on Friday 4 December 2026; the SOURCES.md
file in this repository lists each story with its source. The Kyiv embassy
strike of 2-3 December appears only as aftermath coverage (Berlin's
summons), and the page's DATE CHECK box says so.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (248, 244, 232)
PAPER_DARK = (238, 231, 210)
INK = (22, 24, 29)
GREY = (96, 98, 104)
RULE = (22, 24, 29)
RED = (176, 42, 30)
WHITE = (255, 255, 255)

REGION_COLORS = {
    "GLOBAL": (112, 48, 160),
    "EUROPE": (43, 94, 167),
    "ASIA": (178, 84, 20),
    "AMERICAS": (30, 125, 79),
    "MIDDLE EAST": (160, 61, 99),
    "AFRICA": (138, 109, 26),
    "OCEANIA": (14, 125, 134),
    "SPORT": (70, 70, 70),
}

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
MONO_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(path, size):
    return ImageFont.truetype(path, size)


def serif_b(size):
    return font(FONT_DIR + "LiberationSerif-Bold.ttf", size)


def serif(size):
    return font(FONT_DIR + "LiberationSerif-Regular.ttf", size)


def serif_i(size):
    return font(FONT_DIR + "LiberationSerif-Italic.ttf", size)


def sans(size):
    return font(FONT_DIR + "LiberationSans-Regular.ttf", size)


def sans_b(size):
    return font(FONT_DIR + "LiberationSans-Bold.ttf", size)


def mono_b(size):
    return font(MONO_DIR + "DejaVuSansMono-Bold.ttf", size)


# ---------------------------------------------------------------- stories
# region, place, headline, deck, source

LEAD = {
    "region": "GLOBAL",
    "place": "GENEVA",
    "headline": "Strongest El Ni\u00f1o on record will last into 2027, UN warns",
    "deck": (
        "The World Meteorological Organization says the strongest El Ni\u00f1o since "
        "records began in 1950 is nearing its peak, with a near-100% chance of "
        "lasting to March 2027. November was the hottest month ever measured, "
        "topping 2\u00b0C of warming \u2014 and heat, flood and drought follow the pattern."
    ),
    "source": "WMO via Reuters",
}

HERO2 = {
    "region": "EUROPE",
    "place": "KYIV / BRUSSELS",
    "headline": "Ukraine war presses on NATO's edge as drones cross into Estonia",
    "deck": (
        "Poland presses NATO to shoot down Russian missiles over Ukraine; "
        "Secretary of State Rubio warns against widening the war. Berlin "
        "summoned Russia's ambassador after the strike wave that damaged "
        "Germany's Kyiv embassy."
    ),
    "source": "Reuters",
}

HERO3 = {
    "region": "GLOBAL",
    "place": "SINGAPORE / SEOUL",
    "headline": "Bitcoin sinks to a two-year low as Asia's chip rally rolls on",
    "deck": (
        "Bitcoin plunged as much as 14% overnight to about $52,000 as fears "
        "that AI could break encryption hit crypto. Asia rose anyway: Seoul's "
        "Kospi jumped 2.6% into a bull market and gold touched $3,752."
    ),
    "source": "Reuters / Bloomberg",
}

SECONDARY = [
    {
        "region": "MIDDLE EAST", "place": "JERUSALEM", "icon": "flag",
        "headline": "Eisenkot seals coalition deals, closes on Netanyahu's job",
        "deck": "After a brief snag, Gadi Eisenkot's bloc signed the agreements "
                "that put him on track to form Israel's next government.",
        "source": "Reuters",
    },
    {
        "region": "EUROPE", "place": "OSLO", "icon": "medal",
        "headline": "Nobel peace panel chief ousted \u2014 a first in 125 years",
        "deck": "Norway's Labour Party dropped J\u00f8rgen Watne Frydnes as chair of "
                "the Peace Prize committee. Trump cheered; a theologian takes over.",
        "source": "SCMP",
    },
    {
        "region": "MIDDLE EAST", "place": "RIYADH", "icon": "shield",
        "headline": "Houthi missile intercepted over Riyadh; four injured",
        "deck": "Saudi air defences stopped a missile fired by Yemen's Houthis at "
                "the capital. Riyadh vows a firm response and a UN terror listing.",
        "source": "dpa",
    },
    {
        "region": "ASIA", "place": "KATHMANDU", "icon": "peaks",
        "headline": "Nepal declares 3,915 missing flood victims dead",
        "deck": "Four months after August's flash floods, Nepal declared 3,915 "
                "missing people dead, lifting the disaster's toll to 5,366.",
        "source": "Al Jazeera",
    },
    {
        "region": "EUROPE", "place": "BRUSSELS", "icon": "stars",
        "headline": "EU accuses Meta of failing to shield users from scam ads",
        "deck": "Brussels says the Facebook owner never properly assessed the "
                "risks of fraudulent ads on its platforms, or acted to stop them.",
        "source": "SCMP",
    },
    {
        "region": "EUROPE", "place": "VATICAN CITY", "icon": "vatican",
        "headline": "Vatican panel: Church 'gaslighted' abuse survivors",
        "deck": "An internal review, sharply critical of Church leaders, says "
                "survivors met 'deliberate denials of justice' when they spoke up.",
        "source": "SCMP",
    },
]

BRIEFS = [
    ("AFRICA", "KHARTOUM", "UAE quits the US-led Sudan Quad; UN says 19m people face acute hunger.", "AJ"),
    ("MIDDLE EAST", "HORMUZ", "LNG carrier hit by a projectile as US\u2013Iran clashes intensify.", "Reuters"),
    ("AMERICAS", "MEXICO CITY", "13 serving and former officials arrested in the 'Enjambre' crime probe.", "AP"),
    ("EUROPE", "MOSCOW", "Russia demands the US free a detained Channel One television reporter.", "dpa"),
    ("AMERICAS", "CARACAS", "Opposition leader Edmundo Gonz\u00e1lez will return from two years in exile.", "SCMP"),
    ("AMERICAS", "OTTAWA", "PM Carney concedes Canada will miss its climate targets, unveils new plan.", "SCMP"),
    ("ASIA", "SEOUL", "China has not accepted North Korea as a nuclear-weapons state, Seoul says.", "Yonhap"),
    ("ASIA", "DHAKA", "Ousted PM Sheikh Hasina puts off her return, vows to be back by 31 Dec.", "IBC"),
    ("AMERICAS", "WASHINGTON", "Trump denies any plan to sack 'bad ass' defence chief Hegseth: 'very happy'.", "SCMP"),
    ("AMERICAS", "WASHINGTON", "Prosecutors seek five years for ex-security adviser John Bolton; sentencing today.", "AP"),
    ("EUROPE", "LONDON", "80 MPs sign a motion demanding urgent action to get aid into Gaza.", "AJ"),
    ("OCEANIA", "PORT MORESBY", "Parliament votes 81\u201325 against Bougainville's independence bid.", ""),
    ("ASIA", "NEW DELHI", "Foreign minister Jaishankar: the world faces a long 'unstable equilibrium'.", "PTI"),
    ("GLOBAL", "SPACE", "Ex-NASA contractor admits stealing a $40,000 lunar rover wheel to sell it online.", "SCMP"),
    ("MIDDLE EAST", "JERUSALEM", "UNESCO lists the Jerusalem bagel as Palestinian cultural heritage.", "QT"),
]

SPORTS = [
    ("CHESS", "Sindarov leads champion Gukesh 5\u20133 after a 41-move draw in Game 8 of the title match.", "PTI"),
    ("CRICKET", "IPL 2027 auction list set: 282 players chase 66 slots in Goa on 16 Dec.", "BCCI"),
    ("NBA", "Cavaliers end their losing run, beating the Bulls 116\u2013104; Allen 22 pts, 12 reb.", "AP"),
    ("NAIROBI", "Delhi Royals chase 171 with five balls to spare in the Super 90 opener.", "DK"),
]

NUMBERS = [
    ("2\u00b0C", "November's record\nwarming (WMO)"),
    ("19M", "face acute hunger\nin Sudan (UN)"),
    ("$52K", "Bitcoin, a two-year\nlow overnight"),
    ("81\u201325", "PNG vote against\nBougainville"),
    ("5\u20133", "Sindarov leads\nGukesh, 6 to play"),
]

ALL_STORIES = [LEAD, HERO2, HERO3] + SECONDARY


def region_counts():
    counts = {}
    for s in ALL_STORIES:
        counts[s["region"]] = counts.get(s["region"], 0) + 1
    for region, _place, _text, _src in BRIEFS:
        counts[region] = counts.get(region, 0) + 1
    counts["SPORT"] = len(SPORTS)
    return counts


# ---------------------------------------------------------------- helpers

def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, width, leading, fill=INK, max_lines=None):
    """Draw wrapped text; returns the y just past the last line."""
    x, y = xy
    lines = wrap(draw, text, fnt, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, xy, region, place, size=13):
    """Coloured region chip followed by the place name."""
    x, y = xy
    color = REGION_COLORS[region]
    fnt = sans_b(size)
    label = region
    w = draw.textlength(label, font=fnt) + 12
    draw.rectangle([x, y, x + w, y + size + 7], fill=color)
    draw.text((x + 6, y + 3), label, font=fnt, fill=WHITE)
    draw.text((x + w + 8, y + 2), place, font=sans_b(size), fill=color)
    return x + w + 8 + draw.textlength(place, font=sans_b(size))


# ------------------------------------------------------- dotted world map
# A coarse equirectangular land grid, one char per cell ('#' = land).
# 100 columns x 25 rows, roughly -180..180 longitude, 83..-58 latitude.
WORLD_MAP = [
    "        ####  ##        ##########  ##################   #######                       ",
    "      ######## ##      ########## ############################## ######     ##  ###    ",
    "     ##########        #########  ###############################  ############## ## ",
    "      ########          #######    #############################   ################# ",
    "       ######            #####      ##########################      ###############  ",
    "        ####              ###        ########################       #############    ",
    "         ##              ##           ######################         ###########     ",
    "          #                          ####################           #########        ",
    "                                    ##################             #######   ##    ",
    "                                     ################               #####    ###   ",
    "                                      ##############                  ###    ####    ",
    "                                       ############                            ##    ",
    "                                        ##########                                     ",
    "                                         ########                                      ",
    "                                          ######        ##                             ",
    "                                          #####        ####                            ",
    "                                           ###        ######                           ",
    "                                           ##          ########                          ",
    "                                                       #########                         ",
    "                                                        #######    ##                    ",
    "                                                         #####    ####                   ",
    "                                                          ###      ##                    ",
    "                                                          ##                               ",
    "                                                                                           ",
    "                                                                                           ",
]


def draw_world_map(draw, box, pins):
    """Dots for land cells; numbered pins as (col, row, n) in grid coords."""
    x0, y0, x1, y1 = box
    rows = len(WORLD_MAP)
    cols = max(len(r) for r in WORLD_MAP)
    cw = (x1 - x0) / cols
    ch = (y1 - y0) / rows
    r = max(1.1, min(cw, ch) * 0.32)
    for ri, row in enumerate(WORLD_MAP):
        for ci, cell in enumerate(row):
            if cell == "#":
                cx = x0 + (ci + 0.5) * cw
                cy = y0 + (ri + 0.5) * ch
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 124, 132))
    for col, row, n in pins:
        cx = x0 + (col + 0.5) * cw
        cy = y0 + (row + 0.5) * ch
        pr = max(4.5, min(cw, ch) * 2.0)
        draw.ellipse([cx - pr, cy - pr, cx + pr, cy + pr], fill=RED, outline=WHITE, width=1)
        label = str(n)
        fnt = sans_b(9 if pr < 6.5 else 11)
        tw = draw.textlength(label, font=fnt)
        draw.text((cx - tw / 2, cy - (5 if pr < 6.5 else 6)), label, font=fnt, fill=WHITE)


# ----------------------------------------------------------------- scenes

def scene_globe(draw, box):
    """A globe with a hot Pacific: the El Nino lead picture."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(16, 42, 74))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    rad = min(x1 - x0, y1 - y0) // 2 - 8
    draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=(38, 92, 148))
    for i in range(-2, 3):  # latitude bands
        yy = cy + i * rad // 3
        half = int(rad * (1 - (i / 3.4) ** 2) ** 0.5)
        draw.arc([cx - half, yy - rad // 5, cx + half, yy + rad // 5], 0, 180, fill=(120, 170, 215), width=1)
        draw.arc([cx - half, yy - rad // 5, cx + half, yy + rad // 5], 180, 360, fill=(120, 170, 215), width=1)
    for i in range(-2, 3):  # longitude ellipses
        wdt = max(6, int(rad * abs(i) / 2.6))
        if i == 0:
            draw.line([cx, cy - rad, cx, cy + rad], fill=(120, 170, 215), width=1)
        else:
            draw.ellipse([cx - wdt, cy - rad, cx + wdt, cy + rad], outline=(120, 170, 215), width=1)
    # the warm pool: layered ellipses over the Pacific (right of centre)
    for k, col in enumerate([(255, 170, 60), (250, 120, 40), (235, 70, 30), (215, 40, 25)]):
        ex = cx + rad // 5 + k * max(2, rad // 9)
        ew = int(rad * (1.5 - k * 0.3))
        eh = int(rad * (0.9 - k * 0.18))
        draw.ellipse([ex - ew // 2, cy - eh // 2, ex + ew // 2, cy + eh // 2], fill=col)
    draw.text((x0 + 10, y1 - 24), "THE PACIFIC, WARMING", font=sans_b(12), fill=(255, 220, 160))


def scene_kyiv(draw, box):
    """Skyline under a night sky: drones, a searchlight, the NATO star."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(24, 28, 44))
    # searchlight beam
    draw.polygon([(x0 + 30, y1), (x1 - 90, y0 + 8), (x1 - 60, y0 + 8)], fill=(70, 78, 104))
    # skyline
    bx = x0 + 8
    heights = [46, 66, 38, 78, 54, 88, 44, 62, 50, 72, 40, 58]
    i = 0
    while bx < x1 - 26 and i < len(heights):
        bw = 22 + (i * 13) % 17
        bh = heights[i]
        draw.rectangle([bx, y1 - bh, bx + bw, y1], fill=(10, 12, 20))
        for wy in range(y1 - bh + 8, y1 - 8, 13):
            for wx in range(bx + 4, bx + bw - 4, 9):
                if (wx * 7 + wy * 3) % 5 == 0:
                    draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(240, 200, 90))
        bx += bw + 5
        i += 1
    # drones: small dark crosses with red dots
    for dx, dy in [(x0 + 90, y0 + 22), (x0 + 170, y0 + 40), (x0 + 250, y0 + 18)]:
        draw.line([dx - 9, dy, dx + 9, dy], fill=(200, 205, 220), width=2)
        draw.line([dx, dy - 5, dx, dy + 5], fill=(200, 205, 220), width=2)
        draw.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=RED)
    # NATO-style compass star in a circle, top right
    ncx, ncy, nr = x1 - 34, y0 + 30, 20
    draw.ellipse([ncx - nr, ncy - nr, ncx + nr, ncy + nr], outline=(210, 215, 230), width=2)
    for ang in (0, 90, 180, 270):
        import math
        ex = ncx + int(nr * 0.8 * math.cos(math.radians(ang)))
        ey = ncy - int(nr * 0.8 * math.sin(math.radians(ang)))
        draw.line([ncx, ncy, ex, ey], fill=(210, 215, 230), width=2)


def scene_chart(draw, box):
    """A plunging crypto line chart over a grid, with a BTC coin."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(18, 22, 26))
    for gx in range(x0 + 20, x1, 34):
        draw.line([gx, y0 + 6, gx, y1 - 16], fill=(46, 54, 60), width=1)
    for gy in range(y0 + 10, y1 - 10, 20):
        draw.line([x0 + 8, gy, x1 - 8, gy], fill=(46, 54, 60), width=1)
    pts_frac = [(0.05, 0.24), (0.20, 0.17), (0.35, 0.31), (0.47, 0.26),
                (0.58, 0.50), (0.69, 0.44), (0.80, 0.72), (0.90, 0.88), (0.97, 0.80)]
    pts = [(x0 + int(fx * (x1 - x0)), y0 + int(fy * (y1 - y0))) for fx, fy in pts_frac]
    draw.line(pts, fill=(235, 70, 50), width=3, joint="curve")
    area = pts + [(x1 - 4, y1 - 4), (x0 + 4, y1 - 4)]
    draw.polygon(area, fill=(90, 30, 26))
    draw.line(pts, fill=(255, 110, 80), width=2, joint="curve")
    # coin
    ccx, ccy, cr = x0 + 30, y0 + 30, 21
    draw.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=(240, 160, 40), outline=(255, 210, 110), width=2)
    label = "BTC"
    fnt = sans_b(12)
    tw = draw.textlength(label, font=fnt)
    draw.text((ccx - tw / 2, ccy - 7), label, font=fnt, fill=(40, 26, 0))
    note = "\u221214% OVERNIGHT"
    nf = sans_b(12)
    draw.text((x1 - draw.textlength(note, font=nf) - 8, y1 - 20), note, font=nf, fill=(255, 120, 95))


ICON_DRAW = {}


def icon_banner(draw, box, icon, color):
    """A flat colour banner with a simple white line icon on the left."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=color)
    cx, cy = x0 + 30, (y0 + y1) // 2
    w = WHITE
    if icon == "flag":
        draw.line([cx - 12, cy - 14, cx - 12, cy + 14], fill=w, width=3)
        draw.polygon([(cx - 12, cy - 14), (cx + 16, cy - 8), (cx - 12, cy - 2)], fill=w)
    elif icon == "medal":
        draw.polygon([(cx - 10, cy - 16), (cx - 2, cy - 2), (cx - 14, cy - 2)], fill=w)
        draw.polygon([(cx + 10, cy - 16), (cx + 2, cy - 2), (cx + 14, cy - 2)], fill=w)
        draw.ellipse([cx - 11, cy - 1, cx + 11, cy + 21], outline=w, width=3)
    elif icon == "dome":
        draw.arc([cx - 16, cy - 12, cx + 16, cy + 14], 180, 360, fill=w, width=3)
        draw.line([cx, cy - 16, cx, cy - 10], fill=w, width=3)
        for dx in (-12, -4, 4, 12):
            draw.line([cx + dx, cy + 2, cx + dx, cy + 14], fill=w, width=3)
        draw.line([cx - 17, cy + 15, cx + 17, cy + 15], fill=w, width=3)
    elif icon == "scales":
        draw.line([cx, cy - 15, cx, cy + 12], fill=w, width=3)
        draw.line([cx - 15, cy - 10, cx + 15, cy - 10], fill=w, width=3)
        for sgn in (-1, 1):
            px = cx + sgn * 15
            draw.polygon([(px, cy - 10), (px - 7, cy + 4), (px + 7, cy + 4)], outline=w, width=2)
        draw.line([cx - 8, cy + 15, cx + 8, cy + 15], fill=w, width=3)
    elif icon == "shield":
        draw.polygon([(cx, cy - 16), (cx + 13, cy - 11), (cx + 13, cy + 3),
                      (cx, cy + 17), (cx - 13, cy + 3), (cx - 13, cy - 11)], outline=w, width=3)
        draw.arc([cx - 20, cy - 18, cx + 6, cy + 2], 300, 60, fill=w, width=2)
    elif icon == "peaks":
        draw.polygon([(cx - 20, cy + 13), (cx - 6, cy - 13), (cx + 4, cy + 13)], outline=w, width=3)
        draw.polygon([(cx - 2, cy + 13), (cx + 10, cy - 8), (cx + 20, cy + 13)], outline=w, width=3)
    elif icon == "stars":
        import math
        for k in range(10):
            ang = math.radians(k * 36 - 90)
            sx = cx + int(13 * math.cos(ang))
            sy = cy + int(13 * math.sin(ang))
            draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=w)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], outline=w, width=2)
    elif icon == "vatican":
        draw.arc([cx - 14, cy - 6, cx + 14, cy + 16], 180, 360, fill=w, width=3)
        draw.line([cx - 16, cy + 6, cx + 16, cy + 6], fill=w, width=3)
        draw.line([cx, cy - 16, cx, cy - 6], fill=w, width=3)
        draw.line([cx - 4, cy - 12, cx + 4, cy - 12], fill=w, width=3)
        draw.line([cx - 15, cy + 14, cx + 15, cy + 14], fill=w, width=3)

# ----------------------------------------------------------------- layout
# Vertical budget (1024 px, fixed anchors):
#   masthead 0-116 - dek 120-140 - region bar 146-172 - ticker 178-200
#   heroes 208-478 - secondary grid 488-748 - bottom 756-996 - footer 1004+

MARGIN = 28
RIGHT = W - MARGIN


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    counts = region_counts()
    total = sum(counts.values())

    # ---- masthead
    d.rectangle([0, 0, W, 7], fill=INK)
    d.rectangle([0, 11, W, 13], fill=INK)
    d.text((MARGIN, 20), "EST. 2026 \u00b7 DRAWN IN CODE", font=sans_b(11), fill=GREY)
    right_tag = "make.fun \u00b7 PICTURE OF THE DAY"
    d.text((RIGHT - d.textlength(right_tag, font=sans_b(11)), 20), right_tag, font=sans_b(11), fill=GREY)
    title = "THE WORLD TODAY"
    tf = serif_b(58)
    d.text(((W - d.textlength(title, font=tf)) / 2, 30), title, font=tf, fill=INK)
    d.line([MARGIN, 100, RIGHT, 100], fill=INK, width=2)
    dateline = "Friday 4 December 2026  \u00b7  One image, the whole day  \u00b7  %d stories, %d regions" % (
        total, len(counts))
    df = serif_i(16)
    d.text(((W - d.textlength(dateline, font=df)) / 2, 104), dateline, font=df, fill=INK)
    d.line([MARGIN, 128, RIGHT, 128], fill=INK, width=1)

    # ---- dek: the day in one line
    dek = ("El Ni\u00f1o like none since 1950 runs into 2027 \u00b7 Israel's kingmaker closes "
           "on power \u00b7 Bitcoin at a two-year low")
    d.text((MARGIN, 134), dek, font=serif_i(15), fill=(60, 60, 66))

    # ---- region bar (counts computed from the final story list)
    y = 152
    x = MARGIN
    order = ["EUROPE", "ASIA", "AMERICAS", "MIDDLE EAST", "GLOBAL", "AFRICA", "OCEANIA", "SPORT"]
    for region in order:
        label = "%s %d" % (region, counts.get(region, 0))
        fnt = sans_b(12)
        w = d.textlength(label, font=fnt) + 13
        d.rectangle([x, y, x + w, y + 20], fill=REGION_COLORS[region])
        d.text((x + 6, y + 4), label, font=fnt, fill=WHITE)
        x += w + 7
    d.line([MARGIN, 178, RIGHT, 178], fill=GREY, width=1)

    # ---- numbers ticker
    ticker = ("2\u00b0C \u2014 NOVEMBER, HOTTEST MONTH EVER  \u00b7  19M FACE HUNGER IN SUDAN  \u00b7  "
              "$52K BITCOIN  \u00b7  81\u201325 PNG VOTE  \u00b7  5\u20133 SINDAROV LEADS GUKESH")
    d.text((MARGIN, 184), ticker, font=mono_b(12), fill=RED)
    d.line([MARGIN, 204, RIGHT, 204], fill=INK, width=2)

    # ---- heroes: lead (left) + Ukraine (right)
    lead_w = 596
    scene_globe(d, [MARGIN, 212, MARGIN + lead_w, 300])
    ly = 306
    kicker(d, (MARGIN, ly), LEAD["region"], LEAD["place"], size=12)
    ly = text_block(d, (MARGIN, ly + 24), LEAD["headline"], serif_b(25), lead_w, 28)
    ly = text_block(d, (MARGIN, ly + 3), LEAD["deck"], sans(12), lead_w, 15)
    d.text((MARGIN, ly + 3), "\u2014 " + LEAD["source"], font=serif_i(12), fill=GREY)

    hx = MARGIN + lead_w + 16
    hw = RIGHT - hx
    scene_kyiv(d, [hx, 212, RIGHT, 300])
    hy = 306
    kicker(d, (hx, hy), HERO2["region"], HERO2["place"], size=12)
    hy = text_block(d, (hx, hy + 24), HERO2["headline"], serif_b(18), hw, 21)
    hy = text_block(d, (hx, hy + 2), HERO2["deck"], sans(11), hw, 14)
    d.text((hx, hy + 2), "\u2014 " + HERO2["source"], font=serif_i(11), fill=GREY)
    d.line([MARGIN, 480, RIGHT, 480], fill=INK, width=2)

    # ---- secondary grid: row 1 = markets wide card + 2 cards; row 2 = 4 cards
    col_w = 231
    gap = 14
    row_h = 126
    grid_y = 488
    # markets wide card
    cx, cy = MARGIN, grid_y
    scene_chart(d, [cx, cy, cx + 168, cy + row_h])
    tx = cx + 180
    kicker(d, (tx, cy + 2), HERO3["region"], HERO3["place"], size=11)
    ty = text_block(d, (tx, cy + 24), HERO3["headline"], serif_b(16), 288, 19)
    text_block(d, (tx, ty + 2), HERO3["deck"] + " \u2014 " + HERO3["source"], sans(10), 288, 13, max_lines=5)
    # two cards beside it, then the second row
    grid_cards = [(2, 0, SECONDARY[0]), (3, 0, SECONDARY[1]),
                  (0, 1, SECONDARY[2]), (1, 1, SECONDARY[3]),
                  (2, 1, SECONDARY[4]), (3, 1, SECONDARY[5])]
    for col, row, card in grid_cards:
        cx = MARGIN + col * (col_w + gap)
        cy = grid_y + row * (row_h + 8)
        icon_banner(d, [cx, cy, cx + col_w, cy + 30], card["icon"], REGION_COLORS[card["region"]])
        d.text((cx + 52, cy + 4), card["region"], font=sans_b(11), fill=WHITE)
        d.text((cx + 52, cy + 17), card["place"], font=sans(9), fill=(230, 230, 230))
        hy = text_block(d, (cx, cy + 35), card["headline"], serif_b(14), col_w, 16, max_lines=3)
        hy = text_block(d, (cx, hy + 1), card["deck"], sans(10), col_w, 12, max_lines=3)
        d.text((cx, hy + 1), "\u2014 " + card["source"], font=serif_i(10), fill=GREY)
    for col in range(1, 4):
        sx = MARGIN + col * (col_w + gap) - 7
        d.line([sx, grid_y, sx, grid_y + 2 * row_h + 8], fill=(200, 196, 182), width=1)
    d.line([MARGIN, 752, RIGHT, 752], fill=INK, width=2)

    # ---- bottom: briefs (left, two columns) + map and sport (right rail)
    d.text((MARGIN, 758), "THE DAY IN BRIEF", font=serif_b(17), fill=INK)
    half = (len(BRIEFS) + 1) // 2
    brief_cols = [BRIEFS[:half], BRIEFS[half:]]
    col_x = [MARGIN, MARGIN + 330]
    col_w_b = 318
    for ci, items in enumerate(brief_cols):
        by = 778
        for region, place, text, src in items:
            color = REGION_COLORS[region]
            d.rectangle([col_x[ci], by + 2, col_x[ci] + 7, by + 9], fill=color)
            head = place + " \u2014 "
            hf = sans_b(11)
            d.text((col_x[ci] + 11, by), head, font=hf, fill=color)
            hx2 = col_x[ci] + 11 + d.textlength(head, font=hf)
            first_w = col_x[ci] + col_w_b - hx2
            words = (text + (" (%s)" % src if src else "")).split()
            line1, rest = "", []
            for wd in words:
                trial = wd if not line1 else line1 + " " + wd
                if d.textlength(trial, font=sans(10)) <= first_w:
                    line1 = trial
                else:
                    rest.append(wd)
            d.text((hx2, by), line1, font=sans(10), fill=INK)
            by += 12
            if rest:
                by = text_block(d, (col_x[ci] + 11, by), " ".join(rest), sans(10),
                                col_w_b - 11, 12, max_lines=1)
            by += 3

    rx = MARGIN + 664
    rw = RIGHT - rx
    d.text((rx, 758), "WHERE IT HAPPENED", font=serif_b(14), fill=INK)
    d.rectangle([rx, 776, RIGHT, 840], fill=(240, 236, 222), outline=GREY, width=1)
    pins = [(55, 11, 1), (54, 4, 2), (85, 9, 3), (49, 3, 4),
            (27, 8, 5), (58, 9, 6), (71, 10, 7), (93, 17, 8)]
    draw_world_map(d, [rx + 5, 780, RIGHT - 5, 836], pins)
    legend = "1 Pacific  2 Kyiv  3 Seoul  4 Oslo  5 Washington  6 Riyadh  7 Kathmandu  8 Port Moresby"
    text_block(d, (rx, 844), legend, sans(9), rw, 11, fill=GREY, max_lines=2)
    sy = 872
    d.line([rx, sy, RIGHT, sy], fill=INK, width=1)
    d.text((rx, sy + 4), "SPORT", font=serif_b(14), fill=INK)
    sy += 22
    for tag, text, src in SPORTS:
        d.text((rx, sy), tag, font=sans_b(10), fill=REGION_COLORS["SPORT"])
        tw = d.textlength(tag + " ", font=sans_b(10))
        words = (text + " (%s)" % src).split()
        line1, rest = "", []
        for wd in words:
            trial = wd if not line1 else line1 + " " + wd
            if d.textlength(trial, font=sans(10)) <= rw - tw:
                line1 = trial
            else:
                rest.append(wd)
        d.text((rx + tw, sy), line1, font=sans(10), fill=INK)
        sy += 12
        if rest:
            sy = text_block(d, (rx, sy), " ".join(rest), sans(10), rw, 12, max_lines=1)
        sy += 1

    # ---- footer: the date check
    d.line([MARGIN, 1002, RIGHT, 1002], fill=INK, width=2)
    check = ("DATE CHECK: every story above was reported on Friday 4 December 2026. The Kyiv embassy "
             "strike (2\u20133 Dec) appears only as aftermath \u2014 Berlin's summons.")
    d.text((MARGIN, 1008), check, font=sans_b(10), fill=INK)
    tail = "Drawn in code \u00b7 no photographs"
    d.text((RIGHT - d.textlength(tail, font=sans(10)), 1008), tail, font=sans(10), fill=GREY)
    return img


if __name__ == "__main__":
    build().save("entry.png")
    print("wrote entry.png")
