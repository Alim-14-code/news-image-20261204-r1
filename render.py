#!/usr/bin/env python3
"""Render the make.fun news-image entry for Friday 4 December 2026.

Draws a 1024x1024 newspaper-style summary of the day's verified world
news: 35 dated stories, 10 regions, 14 fields, a numbered world map, a
local-times timeline, and a DATE CHECK box excluding 2-3 Dec events.
Deterministic: same bytes on every run. Pillow only, no network.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
RED = (176, 42, 48)
GOLD = (201, 162, 39)
MUTED = (90, 90, 90)
CARD = (255, 255, 255)
BORDER = (216, 208, 188)
MAPSEA = (232, 238, 242)
LAND = (206, 219, 228)
LANDLINE = (122, 147, 168)
GREEN = (30, 122, 52)
AMBER = (166, 110, 10)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(bold, size):
    return ImageFont.truetype(FONT_B if bold else FONT_R, size)


def wrap(draw, text, fnt, max_w):
    """Word-wrap text to fit max_w pixels; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def chip(draw, x, y, label, fill):
    """Small tag chip; returns width used."""
    f = font(True, 10)
    tw = draw.textlength(label, font=f)
    w = int(tw) + 10
    h = 14
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=fill)
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def tag_fill(tag):
    return GREEN if tag == "CONFIRMED" else AMBER


# ---------------------------------------------------------------- stories
# (tag, source, headline, stat, summary)
LEADS = [
    ("CONFIRMED", "AP - WSJ",
     "Trump to attend TSMC Phase 5 groundbreaking in Phoenix",
     "$265BN INVESTMENT",
     "Fifth Arizona fab starts building; about 80,000 jobs promised over five years."),
    ("CONFIRMED", "SMH",
     "Sydney swelters on day two of heatwave",
     "39°C — UP TO 41°C",
     "Total fire ban in force; extreme heat warning runs to Sunday."),
    ("CONFIRMED", "SAMSO - YAHOO",
     "Bitcoin tumbles as crypto rout deepens",
     "$52,165  -11.39%",
     "Down 11.39% in early trade; crypto-linked shares fall with it."),
]

MIDS = [
    ("CONFIRMED", "REUTERS",
     "Trump to keynote Reagan defense forum",
     "1ST SITTING PRESIDENT",
     "First for a sitting president."),
    ("REPORTED", "WISEVOTER",
     "US jobs report due at 08:30 ET",
     "+86,000 JOBS FORECAST",
     "Jobless rate seen at 4.1%."),
    ("CONFIRMED", "SAMSO",
     "Wall Street ends mixed",
     "DOW -0.20%, NAS +0.34%",
     "S&P 500 +0.06% to 7,405.98."),
    ("CONFIRMED", "SAMSO",
     "Gold jumps as oil slides",
     "GOLD $3,768.60",
     "Silver +3.38%; Brent -2.70%."),
    ("REPORTED", "DUMPLING - ECB",
     "EU summer weather losses double",
     "EU LOSSES €112BN",
     "Double the 2025 total."),
    ("REPORTED", "DUMPLING",
     "Papua unrest toll reaches 38",
     "38 DEAD",
     "After anniversary protests."),
    ("REPORTED", "DUMPLING",
     "Crime gangs spread in Amazon",
     "423 MUNICIPALITIES",
     "More than half the region."),
    ("REPORTED", "DUMPLING",
     "Second US dairy worker gets bird flu",
     "2ND H5N1 CASE",
     "Oregon worker tests positive."),
]

# (tag, source, headline, summary)
BRIEFS = [
    ("CONFIRMED", "SAMSO", "Nikkei +1.61% to 61,609", "Japan stocks rise Thursday."),
    ("CONFIRMED", "SAMSO", "ASX futures point to +0.1%", "ASX 200 up 0.61% Thursday."),
    ("CONFIRMED", "JAGRAN JOSH", "Sensex -263.32 to 83,367", "Nifty 25,648.50, down 21.50."),
    ("CONFIRMED", "SAMSO", "Cyber shares jump 12%+", "CrowdStrike, Palo Alto climb."),
    ("CONFIRMED", "SAMSO", "US 10-year yield at 5.08%", "Flat vs Wednesday's close."),
    ("REPORTED", "APAC BESS", "Korea ESS awards due", "Samsung 751, SK On 443 MW."),
    ("CONFIRMED", "OKBET", "PBA semis tip off in Manila", "Ginebra-TNT at 17:15 local."),
    ("CONFIRMED", "SWSN", "FA Cup: Wimborne-Bradford", "Second round, Friday night."),
    ("CONFIRMED", "JAGRAN JOSH", "CAT answer key released", "Objections open 8 December."),
    ("CONFIRMED", "JAGRAN JOSH", "Navy guards W. Arabian Sea", "Operation Urja Suraksha sails."),
    ("REPORTED", "JAGRAN JOSH", "India-US trade talks go on", "Talks continue in New Delhi."),
    ("CONFIRMED", "JAGRAN JOSH", "Fog north, rain Tamil Nadu", "IMD fog and rain alerts out."),
    ("REPORTED", "JAGRAN JOSH", "Sweden backs India ties", "Kristersson backs partnership."),
    ("CONFIRMED", "JAGRAN JOSH", "ADB: $350m for Bangladesh", "Backs inclusive education."),
    ("CONFIRMED", "JAGRAN JOSH", "CATCH 2.0 targets cancer", "IndiaAI backs cancer AI push."),
    ("CONFIRMED", "TBS", "BNP meets in Dhaka", "Tarique Rahman in the chair."),
    ("CONFIRMED", "JAGRAN JOSH", "Kashi Tamil Sangamam", "300 students join in Varanasi."),
    ("CONFIRMED", "AGENCE EUROPE", "EU sets 30,000 relocations", "2027 solidarity pool target."),
    ("CONFIRMED", "AGENCE EUROPE", "EU: €175m Syria aid 2027", "Aid earmarked for next year."),
    ("CONFIRMED", "AGENCE EUROPE", "EU clears €2.1bn green aid", "State aid for green jet fuel."),
    ("REPORTED", "AGENCE EUROPE", "EU-India deal signing 9 Dec", "States to approve the signing."),
    ("CONFIRMED", "REUTERS", "Mercosur summit opens", "Leaders meet in Montevideo."),
    ("REPORTED", "DUMPLING", "DRC-Uganda rift grows", "Joint operations under strain."),
    ("CONFIRMED", "JAGRAN JOSH", "India A v England A, T20", "Second T20 of England A tour."),
]

TIMELINE = [
    ("DHAKA 00:30", "BNP meets"),
    ("SYDNEY 07:44", "Heatwave 39°C"),
    ("MANILA 17:15", "PBA semis"),
    ("WASHINGTON 08:30", "Jobs report"),
    ("PHOENIX PM", "TSMC breaks ground"),
    ("SIMI VALLEY PM", "Reagan Forum"),
]

MAP_PINS = [
    (1, "Phoenix - TSMC plant", -112.0, 33.5),
    (2, "Sydney - heatwave", 151.0, -33.9),
    (3, "New York - Bitcoin", -74.0, 40.7),
    (4, "Brussels - EU losses", 4.4, 50.8),
    (5, "Papua - unrest", 140.7, -2.5),
    (6, "Amazon - crime gangs", -62.0, -3.0),
    (7, "New Delhi - India news", 77.2, 28.6),
    (8, "Oregon - bird flu", -122.5, 44.0),
]

EXCLUDED = [
    "El Nino strongest ever - 3 Dec",
    "Kyiv mall strike - 3 Dec",
    "Huang Senate hearing - 3 Dec",
    "Senegal boat toll - 1-2 Dec",
    "Michael Caine dies, 93 - 1 Dec",
    "Syria officers killed - 3 Dec",
]

# Simplified continent outlines as (lon, lat) points.
CONTINENTS = [
    [(-168, 66), (-150, 70), (-135, 70), (-125, 71), (-110, 73), (-95, 80),
     (-85, 80), (-80, 73), (-70, 62), (-60, 55), (-55, 47), (-65, 44),
     (-70, 42), (-76, 35), (-80, 32), (-84, 30), (-90, 21), (-96, 19),
     (-102, 17), (-106, 21), (-111, 24), (-115, 30), (-122, 38),
     (-125, 48), (-135, 58), (-152, 58), (-162, 60), (-168, 66)],
    [(-79, 9), (-75, 4), (-70, 0), (-62, -4), (-51, -4), (-41, -8),
     (-35, -12), (-39, -18), (-41, -24), (-49, -29), (-58, -34),
     (-64, -39), (-68, -48), (-72, -54), (-74, -44), (-76, -32),
     (-79, -20), (-81, -10), (-80, -2), (-79, 9)],
    [(-10, 36), (-8, 43), (-2, 48), (2, 51), (5, 55), (8, 57), (12, 60),
     (18, 64), (24, 69), (30, 70), (35, 66), (40, 62), (38, 56),
     (32, 52), (28, 46), (23, 41), (19, 40), (14, 38), (8, 38), (2, 37),
     (-4, 36), (-10, 36)],
    [(-10, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (39, 22), (43, 15), (49, 11), (51, 10), (46, 4), (41, -3),
     (39, -10), (35, -18), (32, -26), (28, -33), (20, -35), (16, -30),
     (12, -18), (9, -4), (8, 4), (2, 6), (-8, 5), (-14, 11), (-17, 19),
     (-16, 27), (-10, 35)],
    [(35, 68), (45, 70), (60, 71), (75, 72), (90, 75), (105, 76),
     (120, 73), (135, 71), (150, 70), (162, 66), (172, 64), (170, 60),
     (158, 53), (148, 46), (140, 40), (131, 35), (126, 32), (121, 25),
     (113, 22), (108, 14), (104, 8), (100, 7), (97, 14), (92, 21),
     (88, 22), (83, 17), (80, 9), (76, 8), (73, 16), (68, 22), (63, 25),
     (57, 26), (52, 28), (48, 30), (43, 32), (39, 36), (36, 40),
     (31, 42), (28, 45), (30, 50), (33, 56), (33, 62), (35, 68)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32),
     (130, -32), (135, -35), (140, -38), (146, -39), (150, -37),
     (153, -31), (151, -25), (146, -19), (142, -14), (139, -12),
     (134, -12), (130, -13), (126, -14), (122, -18), (117, -20),
     (113, -22)],
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------------- masthead
    d.text((16, 12), "THE WORLD TODAY", font=font(True, 34), fill=NAVY)
    d.text((1008, 20), "FRIDAY 4 DECEMBER 2026", font=font(True, 20),
           fill=RED, anchor="ra")
    d.line([(16, 54), (1008, 54)], fill=GOLD, width=3)
    d.text((16, 60), "35 dated stories  -  10 regions  -  14 fields  -  numbered map  -  timeline  -  date check",
           font=font(False, 15), fill=MUTED)

    # ---------------------------------------------------------------- leads
    for i, (tag, src, head, stat, summ) in enumerate(LEADS):
        x = 16 + i * 333
        y, w, h = 80, 326, 138
        d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
        d.rectangle([x, y, x + w, y + 4], fill=NAVY if i != 1 else RED)
        chip(d, x + 10, y + 12, tag, tag_fill(tag))
        d.text((x + w - 10, y + 13), src, font=font(False, 10), fill=MUTED, anchor="ra")
        lines = wrap(d, head, font(True, 18), w - 20)
        yy = y + 32
        for ln in lines[:2]:
            d.text((x + 10, yy), ln, font=font(True, 18), fill=NAVY)
            yy += 22
        d.text((x + 10, y + 78), stat, font=font(True, 24), fill=RED)
        slines = wrap(d, summ, font(False, 14), w - 20)
        yy = y + 106
        for ln in slines[:2]:
            d.text((x + 10, yy), ln, font=font(False, 14), fill=INK)
            yy += 16

    # ---------------------------------------------------------------- mids
    for i, (tag, src, head, stat, summ) in enumerate(MIDS):
        col, row = i % 4, i // 4
        x = 16 + col * 248
        y = 226 + row * 96
        w, h = 240, 92
        d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
        chip(d, x + 8, y + 6, tag, tag_fill(tag))
        d.text((x + w - 8, y + 7), src, font=font(False, 9), fill=MUTED, anchor="ra")
        lines = wrap(d, head, font(True, 15), w - 16)
        yy = y + 24
        for ln in lines[:2]:
            d.text((x + 8, yy), ln, font=font(True, 15), fill=NAVY)
            yy += 18
        d.text((x + 8, y + 60), stat, font=font(True, 15), fill=RED)
        d.text((x + 8, y + 78), summ, font=font(False, 14), fill=INK)

    # ---------------------------------------------------------------- briefs
    d.text((16, 422), "MORE FROM FRIDAY 4 DECEMBER", font=font(True, 13), fill=NAVY)
    d.line([(16, 440), (1008, 440)], fill=GOLD, width=2)
    for i, (tag, src, head, summ) in enumerate(BRIEFS):
        col, row = i % 4, i // 4
        x = 16 + col * 248
        y = 446 + row * 52
        w, h = 240, 50
        d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
        d.text((x + 8, y + 4), head, font=font(True, 14), fill=NAVY)
        d.text((x + 8, y + 21), summ, font=font(False, 14), fill=INK)
        chip(d, x + 8, y + 36, tag, tag_fill(tag))
        d.text((x + w - 8, y + 37), src, font=font(False, 9), fill=MUTED, anchor="ra")

    # ---------------------------------------------------------------- timeline
    ty = 758
    d.rectangle([16, ty, 1008, ty + 32], fill=NAVY)
    d.text((26, ty + 8), "TIMELINE", font=font(True, 13), fill=(255, 255, 255))
    slot_w = 148
    for i, (when, what) in enumerate(TIMELINE):
        x = 116 + i * slot_w
        if i:
            d.line([(x - 6, ty + 5), (x - 6, ty + 27)], fill=(120, 140, 170), width=1)
        d.text((x, ty + 3), when, font=font(True, 12), fill=(255, 215, 120))
        d.text((x, ty + 17), what, font=font(False, 12), fill=(255, 255, 255))

    # ---------------------------------------------------------------- map
    mx0, my0, mw, mh = 16, 798, 584, 212
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=CARD, outline=BORDER)
    d.text((mx0 + 10, my0 + 6), "WHERE IT HAPPENED", font=font(True, 13), fill=NAVY)
    map_x0, map_y0 = mx0 + 8, my0 + 26
    map_w, map_h = mw - 16, mh - 34
    d.rectangle([map_x0, map_y0, map_x0 + map_w, map_y0 + map_h], fill=MAPSEA)

    def px(lon, lat):
        return (map_x0 + (lon + 180.0) / 360.0 * map_w,
                map_y0 + (75.0 - lat) / 130.0 * map_h)

    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=LAND, outline=LANDLINE)
    labels = [("N. AMERICA", -100, 62), ("S. AMERICA", -60, -14),
              ("EUROPE", 22, 60), ("AFRICA", 18, 4), ("ASIA", 92, 52),
              ("OCEANIA", 132, -26)]
    for name, lon, lat in labels:
        lx, ly = px(lon, lat)
        d.text((lx, ly), name, font=font(True, 10), fill=(90, 110, 130), anchor="mm")
    for num, name, lon, lat in MAP_PINS:
        cx, cy = px(lon, lat)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED, outline=(255, 255, 255), width=2)
        d.text((cx, cy - 1), str(num), font=font(True, 11), fill=(255, 255, 255), anchor="mm")

    # ---------------------------------------------------------------- legend + date check
    rx = 608
    d.rectangle([rx, 798, 1008, 906], fill=CARD, outline=BORDER)
    d.text((rx + 10, 804), "MAP KEY", font=font(True, 13), fill=NAVY)
    for i, (num, name, _lon, _lat) in enumerate(MAP_PINS):
        col, row = i % 2, i // 2
        x = rx + 10 + col * 196
        y = 826 + row * 20
        d.ellipse([x, y, x + 14, y + 14], fill=RED)
        d.text((x + 7, y + 1), str(num), font=font(True, 10), fill=(255, 255, 255), anchor="ma")
        d.text((x + 20, y + 1), name, font=font(False, 12), fill=INK)

    d.rectangle([rx, 914, 1008, 1010], fill=(255, 244, 244), outline=RED, width=2)
    d.text((rx + 10, 920), "DATE CHECK - EXCLUDED: NOT 4 DECEMBER", font=font(True, 12), fill=RED)
    for i, item in enumerate(EXCLUDED):
        col, row = i % 2, i // 2
        x = rx + 10 + col * 196
        y = 940 + row * 22
        d.text((x, y), "x  " + item, font=font(False, 11), fill=INK)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
