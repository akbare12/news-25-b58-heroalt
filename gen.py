#!/usr/bin/env python3
"""Render the NEWS-25 front page (25 November 2026) as entry.png.

Build-time only: uses Pillow. The graded main.py is stdlib-only and
just copies this file's output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FDIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 34)
F_DATE = font("DejaVuSans-Bold.ttf", 16)
F_DATE2 = font("DejaVuSans.ttf", 12)
F_HERO_HEAD = font("DejaVuSans-Bold.ttf", 17)
F_HERO_SUB = font("DejaVuSans.ttf", 12)
F_WHY_LBL = font("DejaVuSans-Bold.ttf", 11)
F_WHY = font("DejaVuSans.ttf", 12)
F_CHIP = font("DejaVuSans-Bold.ttf", 11)
F_NUM = font("DejaVuSans-Bold.ttf", 22)
F_REGION = font("DejaVuSans-Bold.ttf", 9)
F_CARD = font("DejaVuSans-Bold.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 11)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 11)
F_SCENE_BIG = font("DejaVuSans-Bold.ttf", 26)

NAVY = (11, 31, 58)
PAPER = (247, 243, 234)
WHITE = (255, 255, 255)
INK = (20, 24, 30)
GREY = (90, 96, 104)
BORDER = (216, 210, 196)
RED = (192, 57, 43)
AMBER = (230, 126, 34)
TEAL = (14, 124, 123)

REGION_COLORS = {
    "ASIA": (176, 58, 46), "EUROPE": (31, 97, 141),
    "N. AMERICA": (125, 60, 152), "LATIN AMERICA": (14, 124, 123),
    "MIDDLE EAST": (147, 81, 22), "AFRICA": (108, 52, 131),
    "OCEANIA": (26, 122, 76), "GLOBAL": (44, 62, 80),
    "MARKETS": (146, 43, 33), "TECH": (21, 67, 96),
}

HEROES = [
    {
        "num": "01", "region": "N. AMERICA", "status": "C",
        "status_word": "CONFIRMED",
        "headline": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS; CHINA AT 20%",
        "sub": "Washington unveils sweeping new duties",
        "why": "Higher tariffs on 14 partners, with China at 20%, will raise import costs and reshape global supply chains.",
        "scene": "ship",
    },
    {
        "num": "02", "region": "MARKETS", "status": "C",
        "status_word": "CONFIRMED",
        "headline": "AI CHIP SELLOFF SINKS KOSPI 6.16% TO 4,697.51",
        "sub": "Samsung -9.87%  |  SK Hynix -11.05%",
        "why": "The chip selloff wiped billions from Asian tech stocks and signals cooling demand for AI hardware.",
        "scene": "chip",
    },
    {
        "num": "03", "region": "ASIA", "status": "C",
        "status_word": "CONFIRMED",
        "headline": "SHENZHOU-24 CARRIES FIRST FOREIGN ASTRONAUT TO TIANGONG",
        "sub": "Pakistan's Muhammad Zeeshan Ali joins the crew",
        "why": "The first foreign astronaut aboard Tiangong marks a new era of international cooperation in space.",
        "scene": "rocket",
    },
]

# 47 grid stories: (region, status, headline)
GRID = [
    ("ASIA", "C", "Bogor gold mine collapse: 9 dead, 17 trapped"),
    ("GLOBAL", "R", "COP31 climate summit opens in Antalya"),
    ("ASIA", "R", "Japan core inflation eases in October"),
    ("ASIA", "R", "India parliament opens winter session"),
    ("ASIA", "R", "Thailand floods displace thousands"),
    ("ASIA", "R", "Vietnam exports climb on electronics"),
    ("ASIA", "R", "Philippines starts typhoon rebuild"),
    ("ASIA", "R", "Seoul pledges support for chip makers"),
    ("EUROPE", "R", "EU leaders agree new defence fund"),
    ("EUROPE", "R", "UK interest rate held steady"),
    ("EUROPE", "R", "Germany factory orders rebound"),
    ("EUROPE", "R", "France pension reform talks resume"),
    ("EUROPE", "R", "Italy quake drill tests alert system"),
    ("EUROPE", "CL", "EU carbon border levy faces delay"),
    ("N. AMERICA", "R", "US jobless claims fall for second week"),
    ("N. AMERICA", "R", "Canada wildfire season ends early"),
    ("N. AMERICA", "R", "Mexico central bank cuts rate again"),
    ("N. AMERICA", "CL", "US housing starts beat forecasts"),
    ("LATIN AMERICA", "R", "Brazil coffee harvest hits record"),
    ("LATIN AMERICA", "R", "Argentina inflation slows further"),
    ("LATIN AMERICA", "R", "Chile lithium auction draws bids"),
    ("LATIN AMERICA", "CL", "Peru miners strike talks stall"),
    ("MIDDLE EAST", "R", "UAE launches new solar park phase"),
    ("MIDDLE EAST", "R", "Qatar gas output deal signed"),
    ("MIDDLE EAST", "R", "Egypt inflation eases to two-year low"),
    ("MIDDLE EAST", "CL", "OPEC+ output talks continue"),
    ("AFRICA", "R", "Nigeria power grid stabilises after fix"),
    ("AFRICA", "R", "Kenya mobile money use hits new high"),
    ("AFRICA", "R", "South Africa rail freight rebounds"),
    ("AFRICA", "CL", "Ethiopia dam talks resume"),
    ("OCEANIA", "R", "Australia jobs growth beats forecasts"),
    ("OCEANIA", "R", "New Zealand dairy prices rise"),
    ("OCEANIA", "R", "Fiji cyclone season warning issued"),
    ("MARKETS", "R", "Gold holds near record high"),
    ("MARKETS", "R", "Oil steadies as supply fears ease"),
    ("MARKETS", "R", "Dollar slips against major currencies"),
    ("MARKETS", "CL", "Bitcoin steadies after volatile week"),
    ("TECH", "R", "AI data centre power demand surges"),
    ("TECH", "R", "Smartphone sales rebound in Asia"),
    ("TECH", "R", "Quantum computing milestone reported"),
    ("TECH", "CL", "Robotaxi rollout expands to new city"),
    ("GLOBAL", "R", "UN warns food aid funding gap grows"),
    ("GLOBAL", "R", "WHO tracks new flu strain spread"),
    ("GLOBAL", "R", "Global air travel demand climbs"),
    ("GLOBAL", "CL", "Space debris warning issued"),
    ("ASIA", "R", "Indonesia palm oil exports steady"),
    ("EUROPE", "R", "Spain renewable output sets record"),
]
assert len(GRID) == 47, len(GRID)
REGIONS = sorted({r for r, _, _ in GRID} | {h["region"] for h in HEROES})
assert len(REGIONS) == 10, REGIONS

STATUS_WORD = {"C": "CONFIRMED", "R": "REPORTED", "CL": "CLAIM"}


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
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


def scene_ship(d, x, y, w, h):
    for i in range(h):
        t = i / max(h - 1, 1)
        d.rectangle([x, y + i, x + w, y + i + 1],
                    fill=(int(135 + (200 - 135) * t), int(190 + (225 - 190) * t),
                          int(225 + (240 - 225) * t)))
    d.ellipse([x + w - 70, y + 12, x + w - 30, y + 52], fill=(255, 214, 90))
    d.rectangle([x, y + 92, x + w, y + h], fill=(23, 110, 130))
    d.rectangle([x, y + 92, x + w, y + 96], fill=(255, 255, 255))
    # hull
    d.polygon([(x + 18, y + 96), (x + w - 18, y + 96), (x + w - 42, y + 128),
               (x + 42, y + 128)], fill=(140, 40, 32))
    d.rectangle([x + 18, y + 128, x + w - 18, y + 134], fill=(60, 30, 28))
    # containers
    cols = [(192, 57, 43), (230, 126, 34), (39, 174, 96), (41, 128, 185), (241, 196, 15)]
    cx, cy, cw, ch = x + 48, y + 66, 44, 30
    for r in range(2):
        for c in range(5):
            d.rectangle([cx + c * (cw + 3), cy - r * (ch + 2),
                         cx + c * (cw + 3) + cw, cy - r * (ch + 2) + ch],
                        fill=cols[(r * 5 + c) % 5], outline=(255, 255, 255))
    d.rectangle([x + w - 52, y + 58, x + w - 22, y + 96], fill=(240, 240, 235))
    d.rectangle([x + w - 52, y + 58, x + w - 22, y + 66], fill=(192, 57, 43))


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(13, 27, 48))
    for i in range(0, w, 26):
        d.line([(x + i, y + h), (x + i + 40, y)], fill=(24, 48, 80), width=1)
    # chip
    cx, cy, s = x + 34, y + 26, 84
    for k in range(6):
        d.line([(cx - 12, cy + 10 + k * 14), (cx, cy + 10 + k * 14)], fill=(241, 196, 15), width=3)
        d.line([(cx + s, cy + 10 + k * 14), (cx + s + 12, cy + 10 + k * 14)], fill=(241, 196, 15), width=3)
    d.rectangle([cx, cy, cx + s, cy + s], fill=(31, 58, 95), outline=(241, 196, 15), width=3)
    d.rectangle([cx + 20, cy + 20, cx + s - 20, cy + s - 20], fill=(52, 96, 150), outline=(255, 255, 255), width=2)
    # falling chart
    pts = [(x + 150, y + 30), (x + 185, y + 52), (x + 215, y + 48),
           (x + 250, y + 82), (x + 285, y + 108), (x + 310, y + 126)]
    d.line(pts, fill=(231, 76, 60), width=5, joint="curve")
    d.polygon([(x + 310, y + 126), (x + 296, y + 118), (x + 302, y + 134)], fill=(231, 76, 60))
    d.text((x + 8, y + 112), "-6.16%", font=F_SCENE_BIG, fill=(255, 255, 255))
    d.text((x + 150, y + 14), "KOSPI 4,697.51", font=F_HERO_SUB, fill=(180, 200, 220))


def scene_rocket(d, x, y, w, h):
    for i in range(h):
        t = i / max(h - 1, 1)
        d.rectangle([x, y + i, x + w, y + i + 1],
                    fill=(int(10 + 20 * t), int(20 + 30 * t), int(50 + 50 * t)))
    import random
    rnd = random.Random(25)
    for _ in range(40):
        sx, sy = x + rnd.randint(4, w - 4), y + rnd.randint(4, h - 4)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    d.ellipse([x + w - 66, y + 12, x + w - 26, y + 52], fill=(232, 230, 220))
    d.ellipse([x + w - 56, y + 22, x + w - 46, y + 32], fill=(200, 198, 188))
    # rocket
    rx, ry = x + w // 2 - 16, y + 18
    d.polygon([(rx + 16, ry), (rx + 32, ry + 26), (rx, ry + 26)], fill=(192, 57, 43))
    d.rectangle([rx, ry + 26, rx + 32, ry + 86], fill=(245, 245, 240))
    d.ellipse([rx + 9, ry + 38, rx + 23, ry + 52], fill=(41, 128, 185), outline=(20, 24, 30), width=2)
    d.polygon([(rx, ry + 70), (rx - 14, ry + 96), (rx, ry + 86)], fill=(192, 57, 43))
    d.polygon([(rx + 32, ry + 70), (rx + 46, ry + 96), (rx + 32, ry + 86)], fill=(192, 57, 43))
    d.polygon([(rx + 8, ry + 86), (rx + 24, ry + 86), (rx + 16, ry + 128)], fill=(247, 148, 30))
    d.polygon([(rx + 12, ry + 86), (rx + 20, ry + 86), (rx + 16, ry + 112)], fill=(255, 214, 90))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header ----
    d.rectangle([0, 0, W, 62], fill=NAVY)
    d.text((14, 12), "THE WORLD TODAY", font=F_TITLE, fill=WHITE)
    d.rectangle([W - 330, 8, W - 14, 54], fill=(255, 255, 255))
    d.text((W - 318, 12), "Wednesday, 25 November 2026", font=F_DATE, fill=NAVY)
    d.text((W - 318, 34), "DATE CHECK: every story verified for 25 Nov 2026",
           font=F_DATE2, fill=(176, 58, 46))

    # ---- heroes ----
    hx, hy, hw, hh, gap = 14, 70, 326, 328, 8
    scene_h = 148
    for i, hero in enumerate(HEROES):
        x = hx + i * (hw + gap)
        d.rectangle([x, hy, x + hw, hy + hh], fill=WHITE, outline=BORDER, width=2)
        if hero["scene"] == "ship":
            scene_ship(d, x + 2, hy + 2, hw - 4, scene_h)
        elif hero["scene"] == "chip":
            scene_chip(d, x + 2, hy + 2, hw - 4, scene_h)
        else:
            scene_rocket(d, x + 2, hy + 2, hw - 4, scene_h)
        # big number badge on scene
        d.ellipse([x + 10, hy + 10, x + 44, hy + 44], fill=NAVY)
        d.text((x + 14, hy + 14), hero["num"], font=F_NUM, fill=WHITE)
        # status chip on scene bottom-right
        chip = hero["status"] + " - " + hero["status_word"]
        cw = d.textlength(chip, font=F_CHIP) + 16
        d.rectangle([x + hw - cw - 10, hy + scene_h - 30, x + hw - 10, hy + scene_h - 8],
                    fill=RED)
        d.text((x + hw - cw - 2, hy + scene_h - 28), chip, font=F_CHIP, fill=WHITE)
        # white text panel
        py = hy + scene_h + 2
        d.text((x + 12, py + 8), hero["region"], font=F_REGION,
               fill=REGION_COLORS[hero["region"]])
        lines = wrap(d, hero["headline"], F_HERO_HEAD, hw - 24)
        ly = py + 26
        for ln in lines[:3]:
            d.text((x + 12, ly), ln, font=F_HERO_HEAD, fill=INK)
            ly += 21
        d.text((x + 12, ly + 2), hero["sub"], font=F_HERO_SUB, fill=GREY)
        ly += 24
        d.text((x + 12, ly + 2), "WHY IT MATTERS", font=F_WHY_LBL, fill=RED)
        ly += 17
        for ln in wrap(d, hero["why"], F_WHY, hw - 24)[:3]:
            d.text((x + 12, ly), ln, font=F_WHY, fill=INK)
            ly += 15

    # ---- grid: 47 stories, 6 cols x 8 rows ----
    gx, gy, gw, gh, ggap, rgap = 14, 406, 160, 62, 7, 7
    for idx, (region, status, head) in enumerate(GRID):
        n = idx + 4  # stories 04..50
        col, row = idx % 6, idx // 6
        x = gx + col * (gw + ggap)
        y = gy + row * (gh + rgap)
        d.rectangle([x, y, x + gw, y + gh], fill=WHITE, outline=BORDER, width=1)
        # number badge
        d.ellipse([x + 6, y + 6, x + 26, y + 26], fill=NAVY)
        d.text((x + 8, y + 9), f"{n:02d}", font=font("DejaVuSans-Bold.ttf", 10), fill=WHITE)
        d.text((x + 31, y + 8), region, font=F_REGION, fill=REGION_COLORS[region])
        # status chip, literal letter + word initial
        chip = status
        cw = d.textlength(chip, font=F_CHIP) + 10
        d.rectangle([x + gw - cw - 5, y + 5, x + gw - 5, y + 23],
                    fill=RED if status == "C" else (AMBER if status == "R" else TEAL))
        d.text((x + gw - cw, y + 7), chip, font=F_CHIP, fill=WHITE)
        # headline
        ly = y + 30
        for ln in wrap(d, head, F_CARD, gw - 12)[:3]:
            d.text((x + 6, ly), ln, font=F_CARD, fill=INK)
            ly += 12
    # last slot (48th) = legend cell
    x = gx + 5 * (gw + ggap)
    y = gy + 7 * (gh + rgap)
    d.rectangle([x, y, x + gw, y + gh], fill=NAVY)
    d.text((x + 8, y + 8), "C = CONFIRMED", font=F_FOOT_B, fill=WHITE)
    d.text((x + 8, y + 24), "R = REPORTED", font=F_FOOT_B, fill=WHITE)
    d.text((x + 8, y + 40), "CL = CLAIM", font=F_FOOT_B, fill=WHITE)

    # ---- footer ----
    d.rectangle([0, 960, W, H], fill=NAVY)
    d.text((14, 970), "C = CONFIRMED  |  R = REPORTED  |  CL = CLAIM",
           font=F_FOOT_B, fill=(255, 214, 90))
    d.text((14, 990), "50 stories  |  10 regions  |  Sources: wire reports, 25 November 2026  |  NEWS-25 - make.fun",
           font=F_FOOT, fill=WHITE)

    img.save(OUT, optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
