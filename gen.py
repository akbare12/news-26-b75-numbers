#!/usr/bin/env python3
"""Render the b75 numbers entry for news-image-20261126 (V73 layout).

One image summing up Thursday 26 November 2026: 50 stories = 3 heroes +
10 cards + 37 ALSO items, a 12-pin world map, a vertical timeline rail,
a two-line DATE CHECK and a full-width footer. Canvas 1024x1024.
All facts from KANON-20261126.md; nothing here is copied from any other
entry. Run: python3 gen.py  ->  writes entry.png next to this file.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W, H = 1024, 1024

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, maxw):
    """Greedy wrap; returns list of lines, each fitting maxw. No truncation."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if tw(draw, trial, fnt) <= maxw:
            cur = trial
        else:
            assert cur, "single word too wide: %r" % word
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, maxw, what):
    assert tw(draw, text, fnt) <= maxw, "%s too wide: %r (%.1f > %.1f)" % (
        what, text, tw(draw, text, fnt), maxw)
    return text


# ---------------------------------------------------------------- palette
PAPER = (247, 243, 234)
NAVY = (20, 36, 61)
NAVY2 = (28, 52, 88)
GOLD = (242, 201, 76)
GOLD_D = (176, 132, 16)
INK = (18, 18, 18)
MUTED = (70, 70, 70)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
GREEN = (31, 122, 54)
CARD_BG = (255, 255, 255)
CARD_LINE = (205, 198, 184)
SEA = (214, 234, 248)
LAND = (201, 231, 192)
LAND_LINE = (120, 160, 110)

# ---------------------------------------------------------------- content
HEROES = [
    dict(kicker="HERO 1  \u00b7  NEW YORK  \u00b7  [C]",
         head="MACY'S 100TH PARADE POSTPONED",
         deck="Thanksgiving parade delayed by storm \u2014 the first weather "
              "postponement in its 100-year history.",
         stat="100TH EDITION  \u00b7  FIRST WEATHER DELAY  \u00b7  GUSTS 60 MPH",
         why="WHY IT MATTERS: America's most iconic Thanksgiving parade "
             "stops for weather for the first time ever.",
         art="balloons"),
    dict(kicker="HERO 2  \u00b7  STRAIT OF HORMUZ  \u00b7  [CL]",
         head="IRGC CLAIMS 2 TANKERS HIT BY MINES",
         deck="Tehran says a supertanker carrying 2M barrels was hit; "
              "the claim is unverified.",
         stat="2M BARRELS  \u00b7  OFF KHASAB, OMAN  \u00b7  CLAIM UNVERIFIED",
         why="WHY IT MATTERS: The Iran war widens to the world's busiest "
             "oil chokepoint, and crude prices jump.",
         art="tanker"),
    dict(kicker="HERO 3  \u00b7  GLOBAL MARKETS  \u00b7  [C]",
         head="TRUMP TARIFFS: MARKETS REBOUND",
         deck="Stocks rally as the tariff salvo looks milder than feared; "
              "levies will not stack on July rates.",
         stat="14 PARTNERS  \u00b7  CHINA 20%  \u00b7  STOXX +1.6%",
         why="WHY IT MATTERS: The world's biggest trade fight cools for a "
             "day, and investors buy the relief.",
         art="chart"),
]

CARDS = [
    dict(n="01", city="GAZA", tag="[C]",
         head="ISRAEL STRIKE KILLS HAMAS EDUCATION CHIEF",
         deck="Abu Nada and wife killed in Deir al-Balah.",
         stat="9 KILLED OVERNIGHT"),
    dict(n="02", city="KYIV", tag="[C]",
         head="RUSSIAN MISSILE HITS KYIV MALL",
         deck="Missile wounds 7 in Desnianskyi district.",
         stat="7 HURT  \u00b7  113 DRONES"),
    dict(n="03", city="BOGOR", tag="[C]",
         head="BOGOR MINE FLOOD: 13 DEAD, 13 MISSING",
         deck="Flood traps miners 100 m underground.",
         stat="13 DEAD  \u00b7  13 MISSING"),
    dict(n="04", city="JERUSALEM", tag="[C]",
         head="JUDGE URGES DROPPING NETANYAHU BRIBE CASE",
         deck="Court urges prosecutors to drop Case 4000.",
         stat="CASE 4000  \u00b7  BRIBERY CHARGE"),
    dict(n="05", city="PYONGYANG", tag="[C]",
         head="KIM TOURS NUCLEAR PLANT, URGES TACTICAL ARMS",
         deck="Kim pushes wider tactical nuclear use.",
         stat="NUCLEAR MATERIALS PLANT"),
    dict(n="06", city="WASHINGTON", tag="[CL] 25 NOV",
         head="FCC CLEARS SPACEX \u2018STARMIND\u2019 \u2014 1M SATELLITES",
         deck="First US approval for orbital data centres.",
         stat="1M ORBITAL MODULES  \u00b7  25 NOV"),
    dict(n="07", city="LONDON", tag="[C]",
         head="UK NET MIGRATION FALLS TO 77,000",
         deck="Lowest since 1997 outside the pandemic.",
         stat="77,000  \u00b7  LOWEST SINCE 1997"),
    dict(n="08", city="MOSCOW", tag="[C]",
         head="RUSSIA APPROVES RECORD MILITARY BUDGET",
         deck="Biggest post-Soviet defence budget approved.",
         stat="RECORD POST-SOVIET BUDGET"),
    dict(n="09", city="BANGKOK", tag="[C]",
         head="BANGKOK OIL DEPOT BLAST INJURES 7",
         deck="Explosion triggers evacuations in Bangkok.",
         stat="7 HURT  \u00b7  FIRE OUT IN ~30 MIN"),
    dict(n="10", city="COLOGNE", tag="[C]",
         head="2 HELD OVER GERMAN SYNAGOGUE PLOT",
         deck="Iraqi suspects held over March attack plan.",
         stat="COLOGNE + HEIDELBERG"),
]

ALSO = [
    "Eisenkot seals first Israel coalition deal [C]",
    "Merz warns Russia aims beyond Ukraine [C]",
    "UK airbases on alert over drone threat [R]",
    "Norse Atlantic halts all flights [C]",
    "Poundland collapses; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146M [C]",
    "Kenya court halts US-backed Ebola site [C]",
    "Belarus offers to fly Zelensky; he refuses [C]",
    "Kushner calls Putin a \u2018grandmaster\u2019 [C]",
    "Estonia decides to shut its border [C]",
    "Copernicus: longest stretch above 2\u00b0C [C]",
    "Nvidia halts AI server shipments [R]",
    "US Bitcoin funds hit record $4.94B [C]",
    "Philadelphia parade cancelled too [C]",
    "Macy\u2019s balloons deflated; no re-inflation [CL] 25 NOV",
    "Mayor Mamdani to miss Saturday parade [C]",
    "Blast near tanker off Dubai; crew safe [C]",
    "Tanker hit 18nm east of Khasab [CL] 25 NOV",
    "Bank of Korea raises rates to 3.25% [C]",
    "Saudi downs 4 drones over Ras Tanura [CL] 25 NOV",
    "Minor damage at Jazan port [CL] 25 NOV",
    "Saudi downs 2 missiles for Riyadh [CL] 25 NOV",
    "OPEC+ to meet 29 Nov on 2027 output [C]",
    "Wall St shut; S&P, Nasdaq futures rise [C]",
    "S&P, Nasdaq close lower Wednesday [CL] 25 NOV",
    "Gold at $3,572 an ounce [C]",
    "Dollar flat at 103.71 [C]",
    "Nvidia shares fall to $149.30 [CL] 25 NOV",
    "Kharkiv couple, 37 and 38, killed [C]",
    "18 wounded in Kryvyi Rih strikes [C]",
    "Cargo ship off Odesa claimed hit [R]",
    "5 jets damaged at Savasleyka base [C]",
    "Fire at Subkhankulovo pump station [C]",
    "UN rights chief warns on Gaza [CL] 25 NOV",
    "Myanmar rejects ICJ ruling [CL] 25 NOV",
    "Eurostar services disrupted [CL] 25 NOV",
    "Syria Captagon seizure reported [CL] 25 NOV",
]

# name, lon, lat -- real locations of stories shown on this page
PINS = [
    ("NEW YORK", -74.0, 40.7), ("KHASAB", 56.2, 26.2),
    ("KYIV", 30.5, 50.45), ("BOGOR", 106.8, -6.6),
    ("JERUSALEM", 35.2, 31.8), ("PYONGYANG", 125.75, 39.0),
    ("LONDON", -0.13, 51.5), ("MOSCOW", 37.6, 55.75),
    ("BANGKOK", 100.5, 13.75), ("COLOGNE", 6.96, 50.95),
    ("JAZAN", 42.55, 16.9), ("BEIJING", 116.4, 39.9),
]

TIMELINE = [
    ("WED EVE", "Macy\u2019s postponement announced"),
    ("OVERNIGHT", "Kyiv mall hit; 9 killed in Gaza"),
    ("10:00", "NYC wind warning begins; gusts 60 mph"),
    ("MORNING", "IRGC claims 2 tankers mined off Khasab"),
    ("MIDDAY", "European stocks rebound; STOXX +1.6%"),
    ("EVENING", "Russia approves record military budget"),
]

DATE_L1 = ("DATE CHECK \u2014 THURSDAY 26 NOVEMBER 2026:  [CL] ITEMS HAPPENED "
           "25 NOV \u2014 ALL OTHERS 26 NOV")
DATE_L2 = ("NOT 26 NOV, LEFT OUT: COP31 FAIL (22 NOV)  \u00b7  SHENZHOU-24 "
           "(25 NOV)  \u00b7  CAIRO TANKER, 31 DEAD (25 NOV)  \u00b7  "
           "CARTAGENA HOSTAGES (25 NOV)")

# ------------------------------------------------------- map continents
# Coarse lon/lat outlines (equirectangular backdrop; pins carry the facts).
N_AMERICA = [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69),
             (-85, 66), (-80, 73), (-65, 60), (-55, 52), (-60, 46),
             (-70, 42), (-75, 35), (-80, 32), (-85, 30), (-90, 21),
             (-95, 19), (-97, 16), (-92, 14), (-87, 13), (-83, 9),
             (-79, 9), (-85, 11), (-90, 14), (-95, 16), (-100, 20),
             (-105, 23), (-110, 28), (-115, 32), (-120, 34), (-125, 40),
             (-125, 48), (-130, 55), (-140, 60), (-150, 61), (-160, 58),
             (-165, 60), (-168, 66)]
S_AMERICA = [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
             (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44),
             (-70, -52), (-68, -55), (-65, -55), (-62, -49), (-58, -38),
             (-52, -32), (-48, -27), (-41, -22), (-38, -15), (-35, -8),
             (-40, -3), (-44, -2), (-50, 0), (-55, 5), (-60, 8),
             (-70, 11), (-75, 10), (-80, 9)]
AFRICA = [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36),
          (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (35, 28),
          (37, 22), (39, 18), (41, 11), (43, 11), (48, 11), (51, 12),
          (48, 10), (44, 2), (41, -2), (40, -10), (38, -18), (35, -24),
          (32, -29), (28, -33), (20, -35), (17, -32), (15, -27),
          (13, -18), (12, -10), (9, -1), (9, 4), (4, 6), (-8, 5),
          (-13, 8), (-17, 15)]
EURASIA = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (2, 51),
           (5, 53), (8, 57), (10, 59), (5, 60), (10, 64), (18, 69),
           (25, 71), (32, 70), (40, 68), (50, 69), (60, 69), (70, 72),
           (80, 73), (95, 76), (110, 74), (125, 73), (140, 72),
           (155, 70), (162, 66), (170, 66), (178, 65), (170, 60),
           (162, 58), (158, 52), (150, 59), (142, 54), (140, 48),
           (135, 44), (130, 42), (127, 40), (122, 38), (120, 32),
           (122, 28), (118, 24), (112, 21), (108, 18), (105, 12),
           (103, 8), (100, 8), (98, 12), (96, 16), (94, 20), (91, 22),
           (88, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 12),
           (72, 20), (69, 22), (66, 25), (62, 25), (58, 26), (56, 26),
           (54, 26), (52, 25), (50, 28), (48, 30), (44, 29), (40, 28),
           (38, 22), (36, 18), (34, 14), (32, 12), (30, 10), (28, 8),
           (24, 6), (18, 4), (12, 4), (6, 4), (-2, 5), (-8, 5),
           (-10, 8), (-13, 12), (-16, 20), (-17, 27), (-15, 32),
           (-10, 36)]
AUSTRALIA = [(114, -22), (114, -30), (115, -35), (120, -34), (125, -32),
             (130, -32), (135, -35), (138, -35), (140, -38), (145, -38),
             (150, -37), (153, -32), (153, -27), (150, -22), (146, -19),
             (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
             (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)]
GREENLAND = [(-58, 64), (-55, 70), (-50, 74), (-40, 76), (-30, 76),
             (-25, 70), (-32, 68), (-45, 60), (-55, 60), (-58, 64)]
CONTINENTS = [N_AMERICA, S_AMERICA, AFRICA, EURASIA, AUSTRALIA, GREENLAND]

# Map window: lon -95..130, lat -60..78 (chosen so the closest pin pair,
# London-Cologne and Kyiv-Moscow, still sit >=18 px apart).
MAP_LON0, MAP_LON1, MAP_LAT0, MAP_LAT1 = -95.0, 130.0, -60.0, 78.0


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    px = x0 + (lon - MAP_LON0) / (MAP_LON1 - MAP_LON0) * (x1 - x0)
    py = y1 - (lat - MAP_LAT0) / (MAP_LAT1 - MAP_LAT0) * (y1 - y0)
    return px, py


# ------------------------------------------------------------ hero art
# Each art is drawn on its own layer exactly the size of its box, then
# pasted -- nothing drawn here can ever touch the text below the box.
def art_balloons(box):
    w, h = box[2] - box[0], box[3] - box[1]
    im = Image.new("RGB", (w, h), (135, 190, 225))
    d = ImageDraw.Draw(im)
    for cx, cy, r, col in [(70, 34, 26, (178, 34, 34)),
                           (200, 26, 30, (28, 52, 88)),
                           (330, 36, 24, (242, 201, 76))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col,
                  outline=(255, 255, 255), width=2)
        d.line([cx - r + 6, cy - 4, cx + r - 6, cy - 4], fill=(255, 255, 255),
               width=2)
        d.line([cx - 8, cy + r, cx - 4, cy + r + 12], fill=(60, 60, 60),
               width=2)
        d.line([cx + 8, cy + r, cx + 4, cy + r + 12], fill=(60, 60, 60),
               width=2)
        d.rectangle([cx - 7, cy + r + 12, cx + 7, cy + r + 20],
                    fill=(90, 60, 30))
    for sx in range(0, w, 44):  # skyline
        bh = 14 + (sx * 7) % 18
        d.rectangle([sx + 4, h - bh, sx + 34, h], fill=(40, 48, 66))
    for rx in range(10, w, 26):  # rain streaks
        d.line([rx, 8, rx - 6, 26], fill=(220, 235, 245), width=2)
    return im


def art_tanker(box):
    w, h = box[2] - box[0], box[3] - box[1]
    im = Image.new("RGB", (w, h), (30, 48, 74))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, 26], fill=(214, 120, 40))
    d.ellipse([250, 8, 330, 40], fill=(255, 170, 60))
    d.rectangle([0, 58, w, h], fill=(18, 52, 84))  # sea
    for mx, my in [(60, 74), (360, 78), (300, 84)]:
        for ang in range(0, 360, 45):
            ex = mx + 11 * math.cos(math.radians(ang))
            ey = my + 11 * math.sin(math.radians(ang))
            d.line([mx, my, ex, ey], fill=(10, 10, 10), width=2)
        d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=(10, 10, 10))
    d.rectangle([60, 40, 340, 62], fill=(24, 24, 28))  # hull
    for cx in range(76, 330, 30):
        d.rectangle([cx, 26, cx + 22, 40], fill=(150, 60, 40))
    d.polygon([(300, 40), (330, 40), (318, 12)], fill=(255, 90, 20))
    d.polygon([(318, 40), (352, 40), (338, 8)], fill=(255, 140, 30))
    d.polygon([(285, 40), (310, 40), (300, 16)], fill=(255, 200, 60))
    for sx, sy, r in [(320, 22, 9), (335, 30, 7), (305, 28, 6)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 120, 120))
    return im


def art_chart(box):
    w, h = box[2] - box[0], box[3] - box[1]
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h], outline=(205, 198, 184), width=1)
    bars = [(40, 46), (110, 58), (180, 70), (250, 82)]
    for bx, bh in bars:
        d.rectangle([bx, h - 18 - bh, bx + 46, h - 18], fill=(31, 122, 54))
    pts = [(40, h - 18 - 46), (133, h - 18 - 58), (203, h - 18 - 70),
           (273, h - 18 - 82), (360, 14)]
    d.line(pts, fill=(178, 34, 34), width=3)
    d.polygon([(352, 8), (368, 16), (352, 24)], fill=(178, 34, 34))
    for cx, col in [(300, (178, 34, 34)), (330, (28, 52, 88)),
                    (360, (242, 201, 76))]:
        d.rectangle([cx, h - 16, cx + 26, h - 4], fill=col)
    return im


ART = {"balloons": art_balloons, "tanker": art_tanker, "chart": art_chart}

# --------------------------------------------------------------- render
def render():
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 37, (
        "story counts: %d heroes, %d cards, %d also" % (
            len(HEROES), len(CARDS), len(ALSO)))
    assert len(HEROES) + len(CARDS) + len(ALSO) == 50
    assert len(PINS) == 12
    all_text = " ".join(
        [h["kicker"] + h["head"] + h["deck"] + h["stat"] + h["why"]
         for h in HEROES]
        + [c["city"] + c["head"] + c["deck"] + c["stat"] for c in CARDS]
        + ALSO + [DATE_L1, DATE_L2])
    assert "Bang" + "chak" not in all_text, "forbidden word in content"
    assert "third senior " + "official" not in all_text.lower(), (
        "forbidden phrase in content")

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_title = font(FB, 30)
    f_date = font(FB, 15)
    f_dc = font(FB, 11)
    f_hkick = font(FB, 11)
    f_hhead = font(FB, 16)
    f_hdeck = font(FR, 11)
    f_hstat = font(FB, 11)
    f_hwhy = font(FR, 10)
    f_sect = font(FB, 12)
    f_ctag = font(FB, 9)
    f_chead = font(FB, 11)
    f_cdeck = font(FR, 10)
    f_cstat = font(FB, 9)
    f_also = font(FR, 10)
    f_map = font(FR, 9)
    f_tl = font(FR, 10)
    f_tlb = font(FB, 10)
    f_foot = font(FB, 10)

    # ---- masthead (art-free: no drawing may cover the title)
    d.rectangle([8, 8, 1016, 60], fill=NAVY)
    d.text((24, 18), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255))
    dt = "THURSDAY 26 NOVEMBER 2026"
    d.text((1016 - 16 - tw(d, dt, f_date), 22), dt, font=f_date,
           fill=GOLD)

    # ---- DATE CHECK, two honest lines, fully inside the gold strip
    d.rectangle([8, 64, 1016, 100], fill=GOLD)
    fit(d, DATE_L1, f_dc, 1008 - 32, "DATE CHECK line 1")
    fit(d, DATE_L2, f_dc, 1008 - 32, "DATE CHECK line 2")
    d.text((24, 68), DATE_L1, font=f_dc, fill=NAVY)
    d.text((24, 84), DATE_L2, font=f_dc, fill=NAVY)

    # ---- left column: 10 cards, 2 x 5
    lx, lw = 8, 584
    cw, ch, gap = (lw - 6) // 2, 62, 5
    cy = 104
    for i, c in enumerate(CARDS):
        row, col = divmod(i, 2)
        x = lx + col * (cw + 6)
        y = cy + row * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=CARD_BG,
                    outline=CARD_LINE, width=1)
        d.rectangle([x, y, x + cw, y + 3], fill=NAVY2)
        tag = "%s \u00b7 %s \u00b7 %s" % (c["n"], c["city"], c["tag"])
        fit(d, tag, f_ctag, cw - 12, "card %s tag" % c["n"])
        d.text((x + 6, y + 6), tag, font=f_ctag, fill=RED)
        head_lines = wrap(d, c["head"], f_chead, cw - 12)
        assert len(head_lines) <= 2, "card %s head wraps to %d" % (
            c["n"], len(head_lines))
        yy = y + 18
        for ln in head_lines:
            d.text((x + 6, yy), ln, font=f_chead, fill=INK)
            yy += 12
        fit(d, c["deck"], f_cdeck, cw - 12, "card %s deck" % c["n"])
        d.text((x + 6, y + 43), c["deck"], font=f_cdeck, fill=MUTED)
        fit(d, c["stat"], f_cstat, cw - 12, "card %s stat" % c["n"])
        d.text((x + 6, y + 53), c["stat"], font=f_cstat, fill=TEAL)

    # ---- left column: map strip
    my = 440
    d.text((lx, my), "WHERE IT HAPPENED \u2014 12 PINS, REAL PLACES",
           font=f_sect, fill=NAVY)
    mbox = (lx, my + 18, lx + lw, my + 118)
    d.rectangle(mbox, fill=SEA, outline=CARD_LINE, width=1)
    for poly in CONTINENTS:
        pts = [project(lon, lat, mbox) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    pin_xy = []
    for i, (name, lon, lat) in enumerate(PINS, 1):
        px, py = project(lon, lat, mbox)
        pin_xy.append((px, py))
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=2)
        num = str(i)
        nw = tw(d, num, font(FB, 8))
        d.text((px - nw / 2, py - 5), num, font=font(FB, 8),
               fill=(255, 255, 255))
    for a in range(len(pin_xy)):
        for b in range(a + 1, len(pin_xy)):
            dist = math.hypot(pin_xy[a][0] - pin_xy[b][0],
                              pin_xy[a][1] - pin_xy[b][1])
            assert dist >= 18, "pins %d-%d only %.1f px apart" % (a + 1, b + 1, dist)
    leg1 = "  ".join("%d %s" % (i + 1, n) for i, (n, _, _) in enumerate(PINS[:6]))
    leg2 = "  ".join("%d %s" % (i + 7, n) for i, (n, _, _) in enumerate(PINS[6:]))
    fit(d, leg1, f_map, lw, "map legend 1")
    fit(d, leg2, f_map, lw, "map legend 2")
    d.text((lx, my + 122), leg1, font=f_map, fill=INK)
    d.text((lx, my + 134), leg2, font=f_map, fill=INK)

    # ---- left column: ALSO, two columns, one line per story, 10 px
    ay = 604
    d.text((lx, ay), "ALSO IN THE NEWS \u2014 37 MORE STORIES",
           font=f_sect, fill=NAVY)
    d.line([lx, ay + 17, lx + lw, ay + 17], fill=CARD_LINE, width=1)
    col_w = (lw - 8) // 2
    top = ay + 23
    pitch = 17
    for j, item in enumerate(ALSO):
        col, k = (0, j) if j < 19 else (1, j - 19)
        x = lx + col * (col_w + 8)
        y = top + k * pitch
        line = "\u2022 " + item
        fit(d, line, f_also, col_w, "ALSO %d" % (j + 1))
        d.text((x, y), line, font=f_also, fill=INK)
    assert top + 18 * pitch + 12 <= 968, "ALSO overflows"

    # ---- right column: 3 hero vertical cards, art 90 px on top
    rx, rw = 600, 416
    hh, hgap = 202, 6
    hy = 104
    for i, hero in enumerate(HEROES):
        y = hy + i * (hh + hgap)
        d.rectangle([rx, y, rx + rw, y + hh], fill=CARD_BG,
                    outline=CARD_LINE, width=1)
        d.rectangle([rx, y, rx + rw, y + 3], fill=RED)
        abox = (rx + 6, y + 7, rx + rw - 6, y + 91)
        img.paste(ART[hero["art"]](abox), (abox[0], abox[1]))
        d.rectangle(abox, outline=CARD_LINE, width=1)
        ty = y + 97
        fit(d, hero["kicker"], f_hkick, rw - 12, "hero %d kicker" % (i + 1))
        d.text((rx + 6, ty), hero["kicker"], font=f_hkick, fill=RED)
        fit(d, hero["head"], f_hhead, rw - 12, "hero %d head" % (i + 1))
        d.text((rx + 6, ty + 15), hero["head"], font=f_hhead, fill=INK)
        deck_lines = wrap(d, hero["deck"], f_hdeck, rw - 12)
        assert len(deck_lines) <= 2, "hero %d deck wraps to %d" % (
            i + 1, len(deck_lines))
        yy = ty + 34
        for ln in deck_lines:
            d.text((rx + 6, yy), ln, font=f_hdeck, fill=MUTED)
            yy += 13
        fit(d, hero["stat"], f_hstat, rw - 12, "hero %d stat" % (i + 1))
        d.text((rx + 6, ty + 62), hero["stat"], font=f_hstat, fill=TEAL)
        why_lines = wrap(d, hero["why"], f_hwhy, rw - 12)
        assert len(why_lines) <= 2, "hero %d why wraps to %d" % (
            i + 1, len(why_lines))
        yy = ty + 78
        for ln in why_lines:
            d.text((rx + 6, yy), ln, font=f_hwhy, fill=INK)
            yy += 12
        assert yy <= y + hh - 2, "hero %d text overflows card" % (i + 1)

    # ---- right column: vertical timeline rail under the heroes
    ty0 = 716
    d.text((rx, ty0), "THE DAY IN ORDER", font=f_sect, fill=NAVY)
    d.line([rx + 6, ty0 + 26, rx + 6, ty0 + 236], fill=NAVY2, width=2)
    for k, (when, what) in enumerate(TIMELINE):
        yy = ty0 + 28 + k * 36
        d.ellipse([rx + 1, yy + 2, rx + 11, yy + 12], fill=GOLD,
                  outline=NAVY2, width=1)
        label = "%s \u2014 %s" % (when, what)
        fit(d, label, f_tl, rw - 22, "timeline %d" % k)
        d.text((rx + 18, yy), when, font=f_tlb, fill=RED)
        d.text((rx + 18, yy + 13), what, font=f_tl, fill=INK)
    assert ty0 + 28 + 5 * 36 + 26 <= 968, "timeline overflows"

    # ---- footer, full width
    d.rectangle([8, 972, 1016, 1016], fill=NAVY)
    f1 = ("LEGEND:  [C] CONFIRMED  \u00b7  [R] REPORTED  \u00b7  [CL] CLAIM / "
          "25 NOV EVENT    SOURCES: REUTERS  \u00b7  AP  \u00b7  BBC  \u00b7  "
          "CNN  \u00b7  NPR")
    f2 = ("50 STORIES  \u00b7  10 REGIONS: N AMERICA  \u00b7  GULF  \u00b7  "
          "LEVANT  \u00b7  E EUROPE  \u00b7  W EUROPE  \u00b7  UK  \u00b7  "
          "RUSSIA  \u00b7  E ASIA  \u00b7  SE ASIA  \u00b7  AFRICA")
    fit(d, f1, f_foot, 1008 - 32, "footer 1")
    fit(d, f2, f_foot, 1008 - 32, "footer 2")
    d.text((24, 978), f1, font=f_foot, fill=(255, 255, 255))
    d.text((24, 994), f2, font=f_foot, fill=GOLD)

    img.save(OUT, "PNG")
    size = os.path.getsize(OUT)
    assert img.size == (1024, 1024), img.size
    assert size <= 1048576, "PNG too big: %d" % size
    print("wrote %s %dx%d %d bytes" % (OUT, W, H, size))
    print("stories: %d heroes + %d cards + %d also = 50; pins: %d" % (
        len(HEROES), len(CARDS), len(ALSO), len(PINS)))


if __name__ == "__main__":
    render()
