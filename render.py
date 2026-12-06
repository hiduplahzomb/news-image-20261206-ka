#!/usr/bin/env python3
"""Render entry.png for news-image-20261206-ka (make.fun).

Draws a one-page visual newspaper: dark header, KPI strip, 3 hero panels,
11 illustrated panels, a large world map with numbered pins, a DATE CHECK
box, a UTC timeline strip and a numbered ALSO ON list (stories 15-47).
Build-time only; uses Pillow.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(size, bold=False):
    return ImageFont.truetype(FDB if bold else FD, size)

# palette
NAVY = (11, 30, 58)
NAVY2 = (16, 44, 82)
INK = (18, 24, 33)
CREAM = (247, 240, 224)
PAPER = (252, 248, 238)
GOLD = (212, 175, 55)
GOLD_L = (240, 200, 90)
WHITE = (255, 255, 255)
GREY = (90, 98, 110)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
ORANGE = (214, 110, 30)

STATUS = {
    "OFFICIAL": ((18, 120, 60), WHITE),
    "CONFIRMED": ((24, 90, 170), WHITE),
    "REPORTED": ((176, 124, 0), WHITE),
    "CLAIM": ((150, 40, 40), WHITE),
}
CAT = {
    "GAZA": (150, 40, 40), "F1": (24, 90, 170), "CRYPTO": (176, 124, 0),
    "INDIA": (200, 90, 20), "AFRICA": (20, 120, 80), "GULF": (120, 60, 140),
    "MOTORSPORT": (24, 90, 170), "SPORT": (20, 120, 80), "FOOTBALL": (20, 120, 80),
    "BOXING": (150, 40, 40), "USA": (24, 90, 170), "BRAZIL": (20, 120, 80),
    "ASIA": (200, 90, 20), "SOMALIA": (150, 40, 40),
}

def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def vgrad(d, box, top, bottom):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for i in range(h):
        t = i / h
        c = tuple(int(top[j] + (bottom[j] - top[j]) * t) for j in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)

def pill(d, x, y, text, fnt, bg, fg=WHITE, pad=4):
    w = int(d.textlength(text, font=fnt)) + pad * 2
    h = fnt.size + pad
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg)
    d.text((x + pad, y + pad // 2 - 1), text, font=fnt, fill=fg)
    return w

def num_badge(d, x, y, n, size=20):
    d.ellipse([x, y, x + size, y + size], fill=GOLD)
    t = str(n)
    f = font(max(9, size - 7), bold=True)
    tw = d.textlength(t, font=f)
    d.text((x + (size - tw) / 2, y + size / 2 - f.size / 2 - 1), t, font=f, fill=NAVY)

# ---------------- scene painters (draw inside given box) ----------------
def scene_gaza(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (232, 150, 90), (120, 60, 90))
    d.ellipse([x0 + (x1 - x0) * 0.68, y0 + 8, x0 + (x1 - x0) * 0.68 + 34, y0 + 42], fill=(255, 214, 140))
    # buildings
    for bx, bw, bh in [(0, 46, 46), (52, 38, 62), (96, 52, 40), (154, 40, 58), (200, 44, 48), (250, 40, 66), (296, 32, 44)]:
        d.rectangle([x0 + bx, y1 - bh, x0 + bx + bw, y1], fill=(52, 40, 52))
        for wy in range(y1 - bh + 6, y1 - 4, 12):
            for wx in range(x0 + bx + 6, x0 + bx + bw - 6, 12):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 200, 90))
    # smoke columns (kept inside the scene box)
    for sx, sw in [(70, 26), (180, 32), (265, 22)]:
        for i, r in enumerate([12, 9, 7]):
            d.ellipse([x0 + sx - r, y0 + 4 + i * 10, x0 + sx + r, y0 + 4 + i * 10 + r * 2], fill=(120, 110, 115))

def scene_f1(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (40, 30, 90), (150, 60, 120))
    # floodlights
    for fx in (30, 160, 290):
        d.line([(x0 + fx, y0 + 4), (x0 + fx, y0 + 26)], fill=(200, 200, 210), width=3)
        d.ellipse([x0 + fx - 12, y0 + 22, x0 + fx + 12, y0 + 34], fill=(255, 240, 180))
    # track
    d.polygon([(x0, y1), (x1, y1), (x1, y1 - 26), (x0, y1 - 26)], fill=(40, 40, 48))
    d.line([(x0, y1 - 13), (x1, y1 - 13)], fill=(255, 255, 255), width=2)
    # car
    cx, cy = x0 + 120, y1 - 40
    d.rounded_rectangle([cx, cy, cx + 110, cy + 16], radius=7, fill=(200, 20, 30))
    d.polygon([(cx + 30, cy), (cx + 55, cy - 12), (cx + 75, cy - 12), (cx + 85, cy)], fill=(200, 20, 30))
    d.rectangle([cx - 8, cy - 6, cx + 4, cy + 16], fill=(120, 10, 15))
    for wx in (cx + 22, cx + 88):
        d.ellipse([wx, cy + 12, wx + 18, cy + 30], fill=(15, 15, 15))
        d.ellipse([wx + 5, cy + 17, wx + 13, cy + 25], fill=(180, 180, 180))
    # speed lines
    for i in range(3):
        d.line([(x0 + 10 + i * 14, cy + 4 + i * 7), (x0 + 70 + i * 14, cy + 4 + i * 7)], fill=(255, 255, 255), width=2)

def scene_btc(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (10, 25, 45), (16, 60, 70))
    # grid
    for gy in range(y0 + 12, y1 - 6, 14):
        d.line([(x0 + 6, gy), (x1 - 6, gy)], fill=(30, 55, 75), width=1)
    pts = [(x0 + 10, y1 - 18), (x0 + 60, y1 - 34), (x0 + 100, y1 - 26), (x0 + 150, y1 - 48),
           (x0 + 195, y1 - 40), (x0 + 240, y1 - 66), (x0 + 290, y1 - 58), (x1 - 12, y1 - 84)]
    d.line(pts, fill=(60, 220, 120), width=3, joint="curve")
    for p in pts[1:-1]:
        d.ellipse([p[0] - 3, p[1] - 3, p[0] + 3, p[1] + 3], fill=(60, 220, 120))
    # coin
    cx, cy, r = x1 - 52, y0 + 30, 24
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 180, 40), outline=(255, 220, 120), width=2)
    d.text((cx - 8, cy - 13), "B", font=font(24, bold=True), fill=(120, 70, 0))

def scene_mountains(d, b, sky=(150, 200, 235), snow=True):
    x0, y0, x1, y1 = b
    vgrad(d, b, sky, (235, 225, 200))
    d.polygon([(x0, y1), (x0 + 60, y0 + 18), (x0 + 130, y1)], fill=(90, 100, 130))
    d.polygon([(x0 + 90, y1), (x0 + 180, y0 + 6), (x0 + 260, y1)], fill=(70, 80, 115))
    if snow:
        d.polygon([(x0 + 48, y0 + 30), (x0 + 60, y0 + 18), (x0 + 72, y0 + 30)], fill=WHITE)
        d.polygon([(x0 + 168, y0 + 18), (x0 + 180, y0 + 6), (x0 + 192, y0 + 18)], fill=WHITE)
    d.rectangle([x0, y1 - 14, x1, y1], fill=(120, 105, 80))

def scene_ballot(d, b, stripes=((220, 40, 40), (40, 90, 200), (30, 140, 70))):
    x0, y0, x1, y1 = b
    sh = (y1 - y0) // 3
    for i, c in enumerate(stripes):
        d.rectangle([x0, y0 + i * sh, x1, y0 + (i + 1) * sh], fill=c)
    # ballot box (fits the short scene box)
    bx, by, bw, bh = x0 + (x1 - x0) // 2 - 34, y1 - 26, 68, 24
    d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=3, fill=(250, 245, 235), outline=NAVY, width=2)
    d.rectangle([bx + 18, by - 4, bx + bw - 18, by + 1], fill=NAVY)
    d.line([(bx + 24, by - 16), (bx + 34, by - 6)], fill=RED, width=3)
    d.line([(bx + 34, by - 6), (bx + 48, by - 20)], fill=RED, width=3)
    d.text((bx + 20, by + 7), "VOTE", font=font(11, bold=True), fill=NAVY)

def scene_tower(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (20, 25, 55), (70, 60, 90))
    d.ellipse([x0 + 20, y0 + 6, x0 + 40, y0 + 26], fill=(230, 230, 235))
    tx = x0 + (x1 - x0) // 2
    d.rectangle([tx - 13, y0 + 28, tx + 13, y1], fill=(120, 125, 140))
    d.ellipse([tx - 22, y0 + 10, tx + 22, y0 + 34], fill=(160, 165, 180), outline=(220, 225, 235), width=2)
    d.rectangle([tx - 8, y0 + 36, tx + 8, y0 + 39], fill=(255, 220, 120))
    # fireball
    fx, fy = x0 + (x1 - x0) * 0.78, y0 + 18
    d.ellipse([fx - 14, fy - 14, fx + 14, fy + 14], fill=(255, 140, 30))
    d.ellipse([fx - 8, fy - 8, fx + 8, fy + 8], fill=(255, 210, 80))
    # drones
    for dx, dy in [(x0 + 36, y0 + 12), (x0 + 60, y0 + 24)]:
        d.ellipse([dx - 4, dy - 2, dx + 4, dy + 2], fill=(200, 200, 210))

def scene_checker(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (30, 35, 60), (90, 90, 110))
    # checkered flag (fits the short scene box)
    fx, fy = x0 + 12, y0 + 3
    for r in range(4):
        for c in range(5):
            col = (20, 20, 20) if (r + c) % 2 == 0 else WHITE
            d.rectangle([fx + c * 9, fy + r * 8, fx + c * 9 + 9, fy + r * 8 + 8], fill=col)
    d.line([(fx, fy), (fx, y1 - 2)], fill=(200, 200, 210), width=2)
    # car
    cx, cy = x0 + 120, y1 - 20
    d.rounded_rectangle([cx, cy, cx + 80, cy + 11], radius=5, fill=(30, 120, 200))
    d.polygon([(cx + 22, cy), (cx + 40, cy - 8), (cx + 54, cy - 8), (cx + 62, cy)], fill=(30, 120, 200))
    for wx in (cx + 14, cx + 62):
        d.ellipse([wx, cy + 8, wx + 13, cy + 21], fill=(15, 15, 15))

def scene_runner(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (250, 200, 120), (220, 120, 60))
    d.ellipse([x0 + (x1 - x0) * 0.72, y0 + 4, x0 + (x1 - x0) * 0.72 + 22, y0 + 26], fill=(255, 240, 180))
    d.rectangle([x0, y1 - 8, x1, y1], fill=(90, 85, 95))
    d.line([(x0, y1 - 4), (x1, y1 - 4)], fill=WHITE, width=1)
    # runner (stick figure, mid-stride, fits the short scene box)
    cx, cy = x0 + (x1 - x0) // 2, y1 - 26
    d.ellipse([cx - 5, cy - 11, cx + 5, cy - 1], fill=(30, 30, 40))
    d.line([(cx, cy), (cx + 1, cy + 13)], fill=(30, 30, 40), width=4)
    d.line([(cx, cy + 2), (cx - 11, cy - 3)], fill=(30, 30, 40), width=3)
    d.line([(cx, cy + 2), (cx + 11, cy + 6)], fill=(30, 30, 40), width=3)
    d.line([(cx + 1, cy + 13), (cx - 9, cy + 22)], fill=(30, 30, 40), width=3)
    d.line([(cx + 1, cy + 13), (cx + 12, cy + 19)], fill=(30, 30, 40), width=3)
    d.rectangle([cx - 4, cy - 1, cx + 6, cy + 10], fill=(200, 30, 40))

def scene_stadium(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (40, 90, 60), (20, 50, 35))
    # stands
    d.rectangle([x0, y0 + 4, x1, y0 + 16], fill=(150, 40, 50))
    for sx in range(x0 + 6, x1 - 6, 10):
        d.ellipse([sx, y0 + 8, sx + 4, y0 + 12], fill=(255, 255, 255))
    d.rectangle([x0, y1 - 10, x1, y1], fill=(60, 160, 80))
    # ball (fits the short scene box)
    cx, cy, r = x0 + (x1 - x0) // 2, y0 + 27, 10
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK, width=2)
    d.polygon([(cx, cy - 4), (cx + 4, cy - 1), (cx + 3, cy + 4), (cx - 3, cy + 4), (cx - 4, cy - 1)], fill=INK)

def scene_boxing(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (45, 40, 70), (25, 20, 40))
    d.rectangle([x0 + 8, y1 - 8, x1 - 8, y1 - 4], fill=(180, 40, 40))
    for rx in (x0 + 12, x1 - 12):
        d.line([(rx, y0 + 4), (rx, y1 - 4)], fill=(200, 200, 210), width=2)
    # gloves (fit the short scene box)
    for gx, gy, col in [(x0 + 56, y0 + 8, (200, 30, 30)), (x0 + 140, y0 + 6, (30, 90, 200))]:
        d.ellipse([gx, gy, gx + 34, gy + 22], fill=col)
        d.rectangle([gx + 26, gy + 7, gx + 38, gy + 17], fill=col)

def scene_capitol(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (200, 215, 235), (160, 180, 200))
    cx = x0 + (x1 - x0) // 2
    d.rectangle([cx - 70, y1 - 10, cx + 70, y1], fill=(240, 240, 235))
    d.rectangle([cx - 46, y1 - 18, cx + 46, y1 - 10], fill=(235, 235, 230))
    d.pieslice([cx - 26, y1 - 36, cx + 26, y1 - 12], 180, 360, fill=(235, 235, 230))
    d.rectangle([cx - 2, y1 - 40, cx + 2, y1 - 34], fill=(235, 235, 230))
    for wx in range(cx - 60, cx + 61, 16):
        d.rectangle([wx, y1 - 8, wx + 7, y1 - 2], fill=(120, 130, 145))

def scene_court(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (30, 120, 80), (20, 80, 55))
    d.rectangle([x0, y0 + 6, x1, y0 + 12], fill=(240, 230, 200))
    for i in range(5):
        px = x0 + 24 + i * 44
        d.rectangle([px, y0 + 12, px + 12, y1 - 6], fill=(240, 230, 200))
    d.rectangle([x0, y1 - 6, x1, y1], fill=(240, 230, 200))
    d.ellipse([x0 + (x1 - x0) // 2 - 9, y0 + 16, x0 + (x1 - x0) // 2 + 9, y0 + 34], fill=(255, 215, 0), outline=(200, 160, 0), width=2)

def scene_quake(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (15, 35, 60), (40, 70, 100))
    # seismograph line (fits the short scene box)
    pts = [(x0 + 8, y0 + 21)]
    import math
    for i in range(1, 30):
        px = x0 + 8 + i * 8
        amp = 12 if 10 <= i <= 18 else 3
        py = y0 + 21 + math.sin(i * 1.7) * amp
        pts.append((px, py))
    d.line(pts, fill=(255, 90, 60), width=2)
    d.rectangle([x0, y1 - 8, x1, y1], fill=(30, 60, 45))
    d.polygon([(x0 + 30, y1 - 8), (x0 + 60, y1 - 26), (x0 + 90, y1 - 8)], fill=(50, 90, 65))
    d.polygon([(x0 + 120, y1 - 8), (x0 + 170, y1 - 32), (x0 + 220, y1 - 8)], fill=(50, 90, 65))

def scene_city(d, b):
    x0, y0, x1, y1 = b
    vgrad(d, b, (235, 190, 130), (180, 110, 70))
    d.ellipse([x0 + (x1 - x0) * 0.75, y0 + 6, x0 + (x1 - x0) * 0.75 + 24, y0 + 30], fill=(255, 230, 160))
    for bx, bw, bh in [(0, 40, 26), (46, 34, 32), (86, 48, 22), (140, 36, 30), (182, 44, 24), (232, 34, 28)]:
        d.rectangle([x0 + bx, y1 - bh, x0 + bx + bw, y1], fill=(90, 70, 55))
    # crossfire lines
    d.line([(x0 + 60, y0 + 6), (x0 + 150, y0 + 28)], fill=(255, 220, 90), width=2)
    d.line([(x0 + 200, y0 + 4), (x0 + 120, y0 + 30)], fill=(255, 220, 90), width=2)

SCENES = {1: scene_gaza, 2: scene_f1, 3: scene_btc, 4: scene_mountains,
          5: scene_ballot, 6: scene_tower, 7: scene_checker, 8: scene_runner,
          9: scene_stadium, 10: scene_boxing, 11: scene_capitol, 12: scene_court,
          13: scene_quake, 14: scene_city}

PANELS = [
    (1, "GAZA", "GAZA", "Israel strike kills Hamas military chief", "Nafiz Sobaih, 52, + 3 commanders; 6 dead incl. 2 children.", "OFFICIAL", "IDF / Reuters"),
    (2, "F1", "F1 ABU DHABI", "Verstappen wins; Red Bull take P3", "Norris 5s penalty flips constructors 485-484. Antonelli champion 442.", "OFFICIAL", "formula1.com"),
    (3, "CRYPTO", "BITCOIN", "Bitcoin rebounds to $46,424", "+4.5% on the day; high $47,314. Fear & Greed 8 - Extreme Fear.", "CONFIRMED", "Binance / Finnhub"),
    (4, "INDIA", "LADAKH", "Congress sweeps Ladakh hill councils", "50 seats; Independents 23, BJP 20. Wins 5 of 8 councils.", "OFFICIAL", "thehindubusinessline.com"),
    (5, "AFRICA", "GAMBIA", "Barrow leads, result still provisional", "39.31% (309,674 votes) vs Darboe 34.50% at 100% counted.", "REPORTED", "Reuters"),
    (6, "GULF", "RIYADH", "Drone hits Faisaliah Tower, no deaths", "267 m tower struck; fireball, zero casualties; 2 drones downed.", "CONFIRMED", "Reuters"),
    (7, "MOTORSPORT", "F2", "Dunne is 2026 F2 champion", "242 pts; wins race after Ugochukwu DQ. Tsolov DNF lap 1.", "CONFIRMED", "feederseries.net"),
    (8, "SPORT", "VALENCIA MARATHON", "Deriba 2:03:11; Ngetich 2:15:31", "Debut marathon win for Ngetich. No world record; Bekele DNF.", "OFFICIAL", "World Athletics"),
    (9, "FOOTBALL", "SUNDERLAND", "Sunderland win Tyne-Wear derby 1-0", "Hume penalty 45+5' at Newcastle.", "CONFIRMED", "Reuters"),
    (10, "BOXING", "BENAVIDEZ", "Benavidez TKO in round 3 (2:19)", "Stops Cieslak; 3 cruiserweight belts. Now 33-0.", "CONFIRMED", "—"),
    (11, "USA", "SCHUMER", "Schumer will not seek re-election", "Senate Democratic leader ends 2028 run. Announced 16:00 UTC.", "OFFICIAL", "NPR"),
    (12, "BRAZIL", "BRAZIL", "Court backs easing Bolsonaro sentence", "Majority backs law that could cut 27y 3m term.", "CONFIRMED", "Reuters"),
    (13, "ASIA", "INDONESIA", "M5.6 quake off Bangkalan, deep", "06:03 UTC, 589 km deep. Felt in Bali; no damage.", "OFFICIAL", "USGS"),
    (14, "SOMALIA", "SOMALIA", "Baidoa clashes since 01:30 UTC", "1 killed, 24-28 hurt; hospital hit by crossfire.", "CONFIRMED", "Reuters"),
]

ALSO_ON = [
    (15, "N. Cyprus: voting ends, turnout 62.26%", "CONFIRMED"),
    (16, "Peru: regional runoff; official result 00:00 UTC 7 Dec", "CONFIRMED"),
    (17, "Hegseth seeks $1.5tn Pentagon budget (speech 5 Dec)", "REPORTED"),
    (18, "Eisenkot: govt deadline 22:00 UTC, no announcement yet", "REPORTED"),
    (19, "Doha Forum closes, no communique", "CONFIRMED"),
    (20, "3rd Qatar Mediation Forum opens", "CONFIRMED"),
    (21, "CIA chief Ratcliffe: US needs no peace with Iran", "REPORTED"),
    (22, "Babis arrives in Hanoi, 4-day visit", "CONFIRMED"),
    (23, "Modi in Madurai: temple prayer + 2 km roadshow", "CONFIRMED"),
    (24, "F-16 friendly-fire probe; IRGC claims US drone ship seized", "CLAIM"),
    (25, "Everton 2-2 Fulham", "CONFIRMED"),
    (26, "Athletic Bilbao 1-1 Real Madrid", "CONFIRMED"),
    (27, "Schalke 0-1 Dortmund; Dortmund top", "CONFIRMED"),
    (28, "NBA Cup: Boston 117-103 Detroit; Memphis 102-88 Portland", "CONFIRMED"),
    (29, "College Football Playoff: Georgia 1, Utah 2, Notre Dame 3, Wake Forest 4", "CONFIRMED"),
    (30, "Golf: Niemann wins Australian Open playoff", "CONFIRMED"),
    (31, "Reko Diq: Barrick halts mine operations", "CONFIRMED"),
    (32, "Lebanon: Aoun urges calm, 80+ officers hurt", "CONFIRMED"),
    (33, "Greece: cyberattack still ongoing", "CONFIRMED"),
    (34, "Meta: 1,536,000 teen accounts blocked in Australia", "CONFIRMED"),
    (35, "Bondi: 15,000 at vigil, 1 year on", "CONFIRMED"),
    (36, "Fujian: tunnel fire update, 5 detained", "CONFIRMED"),
    (37, "MI6: Doha speech on Russian disinformation (5 Dec)", "OFFICIAL"),
    (38, "BIFA: London ceremony, top winners after 18:00 UTC cutoff", "CONFIRMED"),
    (39, "Fete des Lumieres Lyon, day 2", "CONFIRMED"),
    (40, "NeurIPS opens in Sydney", "CONFIRMED"),
    (41, "AMR Conference Abuja, day 1", "CONFIRMED"),
    (42, "Philippines: Ms 3.8 + 2.3 quakes, no damage", "OFFICIAL"),
    (43, "Ecuador: floods, 1 dead, 3 missing", "CONFIRMED"),
    (44, "UK: 2 arrested over girl killed in Channel", "REPORTED"),
    (45, "UK: Minister Reynolds warns law must not slow AI", "REPORTED"),
    (46, "Frankfurt 2-1 Bremen", "REPORTED"),
    (47, "Hanukkah day 3 + 2nd Sunday of Advent", "CONFIRMED"),
]

DATE_CHECK = [
    ("Buffett + Caine", "1 Dec"),
    ("Migrant boat Mauritania", "1 Dec"),
    ("OneWeb launch", "7 Dec 15:50"),
    ("Guinea-Bissau vote", "Nov 2028"),
    ("Nidal Hasan executed", "5 Dec"),
    ("Chelsea 3-0 Liverpool", "5 Dec"),
    ("RBI +50 bps", "4 Dec"),
    ("US nonfarm payrolls", "4 Dec"),
    ("John Wayne renamed", "4 Dec"),
    ("Mangione memo", "5 Dec"),
    ("Mehndi UNESCO listed", "3 Dec"),
    ("Hobbs leads DGA", "5 Dec"),
    ("Shark attack Australia", "5 Dec 20:40"),
    ("M8.2 Mindanao claim", "FAKE (8 Jun 26)"),
    ("Spurs-Arsenal result", "after 18:00 UTC"),
    ("Peru result", "7 Dec 00:00"),
]

UTC_MARKS = [
    ("01:30", "Baidoa"), ("06:03", "Quake"), ("07:54", "Gaza"),
    ("09:15", "F2"), ("11:15", "Modi"), ("13:00", "F1"),
    ("15:00", "F1 end"), ("15:52", "Riyadh"), ("16:00", "Schumer"),
    ("17:20", "CFP"), ("17:39", "Norris"), ("17:58", "BTC"),
]

PINS = [  # (num, label, lat, lon)
    (1, "Gaza", 31.5, 34.45), (2, "Abu Dhabi F1", 24.47, 54.37),
    (3, "Bitcoin", 40.7, -74.0), (4, "Ladakh", 34.15, 77.58),
    (5, "Gambia", 13.45, -16.58), (6, "Riyadh", 24.7, 46.68),
    (8, "Valencia", 39.47, -0.38), (9, "Sunderland", 54.9, -1.38),
    (10, "Las Vegas", 36.17, -115.14), (11, "Washington DC", 38.9, -77.03),
    (12, "Brasilia", -15.79, -47.88), (13, "Bangkalan", -7.03, 112.74),
    (14, "Baidoa", 3.11, 43.65),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 73), (-70, 62), (-60, 55), (-55, 47), (-65, 45), (-75, 40), (-80, 32), (-85, 30), (-90, 21), (-95, 19), (-100, 16), (-105, 20), (-110, 23), (-115, 30), (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 10), (-65, 10), (-55, 5), (-50, 0), (-45, -5), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50), (-73, -53), (-70, -40), (-72, -20), (-77, -12), (-80, -5)],
    [(-17, 15), (-15, 27), (-10, 31), (-5, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (30, -28), (20, -35), (15, -30), (12, -18), (13, -10), (9, 4), (-8, 4), (-15, 8)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (32, 70), (40, 68), (45, 68), (40, 60), (35, 55), (30, 50), (28, 45), (23, 40), (20, 40), (15, 44), (12, 44), (8, 44), (3, 42), (0, 40), (-2, 37), (-6, 36)],
    [(32, 70), (45, 68), (60, 69), (70, 72), (80, 73), (90, 75), (100, 77), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 69), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (150, 59), (142, 50), (140, 40), (135, 35), (130, 33), (127, 35), (122, 38), (120, 32), (115, 23), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 13), (77, 8), (73, 20), (68, 25), (62, 25), (58, 26), (55, 26), (50, 29), (48, 30), (44, 29), (40, 36), (36, 36), (32, 42), (30, 45), (35, 50), (40, 55), (42, 60)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32), (136, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (146, -19), (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]

def trunc(d, text, fnt, max_w):
    if d.textlength(text, font=fnt) <= max_w:
        return text
    while text and d.textlength(text + "…", font=fnt) > max_w:
        text = text[:-1]
    return text + "…"

def draw_panel(d, x, y, w, h, p, hero=False):
    n, cat, title, fact, status, src = p[0], p[1], p[3], p[4], p[5], p[6]
    scene_h = 84 if hero else 42
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=(200, 190, 170), width=1)
    # scene
    SCENES[n](d, (x + 1, y + 1, x + w - 1, y + scene_h))
    # number badge
    num_badge(d, x + 6, y + 6, n, 22 if hero else 18)
    # category tag top-right of scene
    tf = font(8 if not hero else 9, bold=True)
    tw = d.textlength(cat, font=tf)
    d.rectangle([x + w - tw - 10, y + 6, x + w - 4, y + 6 + tf.size + 6], fill=CAT.get(cat, GREY))
    d.text((x + w - tw - 7, y + 8), cat, font=tf, fill=WHITE)
    ty = y + scene_h + 5
    # title (single line, truncated)
    tf2 = font(14 if hero else 11, bold=True)
    d.text((x + 5, ty), trunc(d, title, tf2, w - 10), font=tf2, fill=INK)
    ty += tf2.size + 1
    # fact
    ff = font(10 if hero else 8)
    fh = ff.size + 2
    for i, ln in enumerate(wrap(d, fact, ff, w - 10)):
        if i >= 2:
            break
        d.text((x + 5, ty), ln, font=ff, fill=(60, 66, 76))
        ty += fh
    # status pill + source at bottom
    by = y + h - 17
    bg, fg = STATUS[status]
    pill(d, x + 5, by, status, font(8, bold=True), bg, fg)
    sf = font(8)
    sw = d.textlength(src, font=sf)
    d.text((x + w - sw - 5, by + 2), src, font=sf, fill=GREY)

def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 8

    # ---- header band ----
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.rectangle([0, 88, W, 92], fill=GOLD)
    d.text((M + 4, 8), "SUNDAY 6 DECEMBER 2026", font=font(40, bold=True), fill=WHITE)
    d.text((M + 4, 54), "The World in One Page", font=font(20), fill=GOLD_L)
    d.text((W - M - 4 - d.textlength("47", font=font(38, bold=True)), 6), "47",
           font=font(38, bold=True), fill=GOLD_L)
    d.text((W - M - 4 - d.textlength("STORIES  ·  15 REGIONS", font=font(13, bold=True)), 50),
           "STORIES  ·  15 REGIONS", font=font(13, bold=True), fill=WHITE)

    # ---- KPI strip ----
    kpis = [("6", "KILLED · GAZA"), ("$46,424", "BITCOIN +4.5%"), ("485-484", "RED BULL v McLAREN"),
            ("50", "SEATS · LADAKH CONG."), ("47", "STORIES · 15 REGIONS")]
    kx, ky, kw, kh = M, 96, (W - 2 * M - 4 * 4) // 5, 42
    for i, (num, lab) in enumerate(kpis):
        x = kx + i * (kw + 4)
        d.rounded_rectangle([x, ky, x + kw, ky + kh], radius=6, fill=NAVY2)
        nf = font(20, bold=True)
        d.text((x + 8, ky + 3), num, font=nf, fill=GOLD_L)
        d.text((x + 8, ky + 26), lab, font=font(8, bold=True), fill=WHITE)

    # ---- hero row (3 panels) ----
    hy, hh = 142, 156
    hw = (W - 2 * M - 2 * 4) // 3
    for i, p in enumerate(PANELS[:3]):
        draw_panel(d, M + i * (hw + 4), hy, hw, hh, p, hero=True)

    # ---- secondary grid 4-14: rows of 4, 4, 3 ----
    gy = 302
    gh = 98
    gw4 = (W - 2 * M - 3 * 4) // 4
    gw3 = (W - 2 * M - 2 * 4) // 3
    rows = [(PANELS[3:7], gw4), (PANELS[7:11], gw4), (PANELS[11:14], gw3)]
    for r, (plist, gw) in enumerate(rows):
        for i, p in enumerate(plist):
            draw_panel(d, M + i * (gw + 4), gy + r * (gh + 4), gw, gh, p)

    # ---- world map + pin legend ----
    my, mh = 608, 120
    d.rounded_rectangle([M, my, W - M, my + mh], radius=6, fill=(16, 38, 66))
    d.text((M + 8, my + 5), "WORLD MAP — WHERE IT HAPPENED", font=font(11, bold=True), fill=GOLD_L)
    mx0, my0, mx1, my1 = M + 8, my + 22, 700, my + mh - 4
    d.rectangle([mx0, my0, mx1, my1], fill=(24, 58, 96))
    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (90 - lat) / 180 * (my1 - my0))
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(120, 160, 110), outline=(200, 210, 190))
    PIN_DX = {3: (14, -3)}  # nudge Bitcoin pin off Washington DC (same spot)
    for n, label, lat, lon in PINS:
        px, py = proj(lon, lat)
        dx, dy = PIN_DX.get(n, (0, 0))
        d.line([(px, py), (px + dx, py + dy)], fill=GOLD, width=1)
        px, py = px + dx, py + dy
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=GOLD, outline=NAVY, width=1)
        t = str(n)
        f = font(9, bold=True)
        d.text((px - d.textlength(t, font=f) / 2, py - 5), t, font=f, fill=NAVY)
    # legend
    lx = 712
    d.text((lx, my + 5), "PIN LEGEND", font=font(11, bold=True), fill=GOLD_L)
    lf = font(9)
    leg = [("1 Gaza strike", "2 F1 Abu Dhabi", "3 Bitcoin"),
           ("4 Ladakh vote", "5 Gambia count", "6 Riyadh drone"),
           ("8 Valencia", "9 Sunderland", "10 Las Vegas"),
           ("11 Washington", "12 Brasilia", "13 Bangkalan"),
           ("14 Baidoa", "", "")]
    ly = my + 24
    for row in leg:
        for j, item in enumerate(row):
            if item:
                d.text((lx + j * 100, ly), item, font=lf, fill=WHITE)
        ly += 13
    d.text((lx, ly + 2), "Status: OFFICIAL green · CONFIRMED blue · REPORTED amber · CLAIM red",
           font=font(8), fill=(200, 205, 215))

    # ---- DATE CHECK (4 columns x 4 rows) ----
    dy, dh = 732, 58
    d.rounded_rectangle([M, dy, W - M, dy + dh], radius=6, fill=(250, 235, 205), outline=RED, width=2)
    d.text((M + 8, dy + 4), "DATE CHECK — NOT 6 DECEMBER (excluded from today's 47)",
           font=font(11, bold=True), fill=RED)
    df = font(8)
    col_w = (W - 2 * M - 20) // 4
    for i, (item, when) in enumerate(DATE_CHECK):
        col, row = i // 4, i % 4
        x = M + 10 + col * col_w
        y = dy + 20 + row * 9
        d.text((x, y), trunc(d, "✕ " + item, df, col_w - 90), font=df, fill=INK)
        d.text((x + col_w - 88, y), "— " + when, font=font(8, bold=True), fill=RED)

    # ---- UTC timeline (vertical labels, no collisions) ----
    uy, uh = 794, 62
    d.rounded_rectangle([M, uy, W - M, uy + uh], radius=6, fill=PAPER, outline=(200, 190, 170), width=1)
    d.text((M + 8, uy + 2), "UTC TIMELINE  00:00-18:00", font=font(10, bold=True), fill=NAVY)
    tx0, tx1, ty = M + 170, W - M - 8, uy + 44
    d.line([(tx0, ty), (tx1, ty)], fill=NAVY, width=2)
    for h in range(0, 19, 3):
        px = tx0 + (tx1 - tx0) * h / 18
        d.line([(px, ty - 3), (px, ty + 3)], fill=NAVY, width=1)
        t = f"{h:02d}:00"
        d.text((px - d.textlength(t, font=font(7)) / 2, ty + 5), t, font=font(7), fill=GREY)
    for tstr, label in UTC_MARKS:
        hh_, mm = int(tstr[:2]), int(tstr[3:])
        frac = (hh_ + mm / 60) / 18
        px = tx0 + (tx1 - tx0) * frac
        d.ellipse([px - 3, ty - 3, px + 3, ty + 3], fill=RED)
        lf = font(7)
        tw = int(d.textlength(label, font=lf))
        tmp = Image.new("RGB", (tw + 2, 10), PAPER)
        td = ImageDraw.Draw(tmp)
        td.text((1, 0), label, font=lf, fill=INK)
        tmp = tmp.rotate(90, expand=True)
        img.paste(tmp, (int(px) - 5, uy + 2))

    # ---- ALSO ON ----
    ay = 860
    d.text((M, ay), "ALSO ON — STORIES 15-47", font=font(12, bold=True), fill=NAVY)
    d.line([(M, ay + 16), (W - M, ay + 16)], fill=NAVY, width=2)
    af = font(9)
    col_w = (W - 2 * M - 2 * 10) // 3
    for i, (n, text, status) in enumerate(ALSO_ON):
        col, row = i // 11, i % 11
        x = M + col * (col_w + 10)
        y = ay + 20 + row * 11
        bg, fg = STATUS[status]
        sw = pill(d, x, y, status, font(7, bold=True), bg, fg, pad=3)
        line = f"{n}. {text}"
        lines = wrap(d, line, af, col_w - sw - 4)
        d.text((x + sw + 3, y + 1), lines[0] if lines else "", font=af, fill=INK)

    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
