#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page, 1024x1024 PNG.

Deterministic: fixed text, fixed layout, no randomness, no network,
no timestamps. Run: python3 draw.py  -> writes entry.png beside this file.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (18, 18, 18)
PAPER = (250, 247, 238)
MUTED = (90, 86, 78)
ACCENT = (148, 24, 24)
PANEL = (232, 226, 212)
NIGHT = (28, 32, 54)
NIGHT2 = (16, 18, 34)
GOLD = (232, 196, 90)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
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


def para(draw, x, y, width, text, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, fnt):
    draw.text((x, y), text, font=fnt, fill=ACCENT)
    return y + int(fnt.size * 1.5)


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=INK, width=width)


def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + math.pi * i / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def draw_beijing_night(draw, x0, y0, x1, y1):
    """Night scene: Beijing skyline, two flags, armoured train below."""
    draw.rectangle([x0, y0, x1, y1], fill=NIGHT)
    # moon
    draw.ellipse([x1 - 96, y0 + 18, x1 - 52, y0 + 62], fill=(240, 232, 200))
    # skyline silhouettes (fixed heights, no randomness)
    towers = [
        (x0 + 8, 62, 34), (x0 + 50, 78, 30), (x0 + 88, 58, 40),
        (x0 + 136, 88, 30), (x0 + 174, 66, 36), (x0 + 218, 80, 30),
        (x0 + 256, 56, 38), (x0 + 302, 90, 32), (x0 + 342, 70, 36),
        (x0 + 386, 82, 30), (x0 + 424, 60, 34), (x0 + 466, 76, 32),
    ]
    for bx, th, bw in towers:
        draw.rectangle([bx, y1 - 66 - th, bx + bw, y1 - 66], fill=NIGHT2)
        for wy in range(y1 - 66 - th + 12, y1 - 72, 16):
            for wx in range(bx + 6, bx + bw - 6, 12):
                if (wx + wy) % 3 == 0:
                    draw.rectangle([wx, wy, wx + 5, wy + 7], fill=GOLD)
    # pagoda-style pavilion (Forbidden City roof) centre-left
    px, py = x0 + 210, y1 - 66
    draw.rectangle([px - 52, py - 26, px + 52, py], fill=(60, 30, 34))
    draw.polygon([(px - 66, py - 26), (px + 66, py - 26), (px + 40, py - 52),
                  (px - 40, py - 52)], fill=(122, 28, 28))
    draw.rectangle([px - 8, py - 76, px + 8, py - 52], fill=(60, 30, 34))
    draw.polygon([(px - 26, py - 76), (px + 26, py - 76), (px, py - 96)],
                 fill=(122, 28, 28))
    # two flags on poles above the train
    for fx, flag in [(x0 + 30, "china"), (x0 + 96, "korea")]:
        draw.rectangle([fx, y0 + 78, fx + 3, y1 - 66], fill=(200, 200, 200))
        if flag == "china":
            draw.rectangle([fx + 3, y0 + 78, fx + 63, y0 + 108], fill=(222, 32, 32))
            star(draw, fx + 17, y0 + 90, 7, GOLD)
            for sx, sy in [(fx + 32, y0 + 84), (fx + 38, y0 + 92),
                           (fx + 36, y0 + 100), (fx + 28, y0 + 99)]:
                star(draw, sx, sy, 3, GOLD)
        else:
            draw.rectangle([fx + 3, y0 + 78, fx + 63, y0 + 84], fill=(36, 64, 170))
            draw.rectangle([fx + 3, y0 + 84, fx + 63, y0 + 102], fill=(255, 255, 255))
            draw.rectangle([fx + 3, y0 + 102, fx + 63, y0 + 108], fill=(36, 64, 170))
            draw.ellipse([fx + 20, y0 + 84, fx + 46, y0 + 102], fill=(222, 32, 32))
            star(draw, fx + 33, y0 + 93, 7, (255, 255, 255))
    # ground + rails
    draw.rectangle([x0, y1 - 66, x1, y1], fill=(12, 12, 20))
    draw.line([(x0, y1 - 26), (x1, y1 - 26)], fill=(120, 116, 108), width=3)
    draw.line([(x0, y1 - 14), (x1, y1 - 14)], fill=(120, 116, 108), width=3)
    # armoured train: dark green locomotive + two carriages
    ty = y1 - 62
    for i, (cx0, w) in enumerate([(x0 + 130, 150), (x0 + 288, 120), (x0 + 416, 120)]):
        body = (34, 74, 44) if i == 0 else (44, 62, 52)
        draw.rectangle([cx0, ty, cx0 + w, ty + 36], fill=body)
        draw.rectangle([cx0, ty, cx0 + w, ty + 8], fill=(24, 52, 34))
        for wx in range(cx0 + 12, cx0 + w - 12, 26):
            draw.rectangle([wx, ty + 14, wx + 16, ty + 26], fill=(232, 196, 90))
        if i == 0:
            draw.polygon([(cx0 + w, ty + 6), (cx0 + w + 26, ty + 14),
                          (cx0 + w + 26, ty + 36), (cx0 + w, ty + 36)],
                         fill=(30, 66, 40))
            draw.ellipse([cx0 + w + 8, ty + 18, cx0 + w + 20, ty + 30],
                         fill=(250, 230, 140))
            star(draw, cx0 + 30, ty + 4, 6, (222, 32, 32))
    # wheels
    for wx in range(x0 + 140, x1 - 20, 34):
        draw.ellipse([wx, y1 - 30, wx + 14, y1 - 16], fill=(10, 10, 12))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    R = W - M

    # ---- Masthead ----
    f_mast = font(SERIF_B, 62)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 18), title, font=f_mast, fill=INK)
    f_date = font(SANS_B, 25)
    date = "F R I D A Y ,  4  D E C E M B E R  2 0 2 6"
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, 92), date, font=f_date, fill=ACCENT)
    rule(d, M, 132, R, 3)
    rule(d, M, 138, R, 1)

    # ---- Lead story (left, ~58% width) ----
    LX, LW = M, 560
    y = 156
    y = kicker(d, LX, y, "ASIA  —  LEAD STORY", font(SANS_B, 20))
    y = para(d, LX, y, LW, "Kim arrives in Beijing for first state visit",
             font(SERIF_B, 47), leading=54)
    y += 6
    y = para(d, LX, y, LW,
             "North Korea's leader travels by armoured train to meet "
             "President Xi Jinping, in a summit watched around the world.",
             font(SERIF, 24), fill=MUTED, leading=30)
    y += 10
    draw_beijing_night(d, LX, y, LX + LW, y + 168)
    y += 168 + 12
    y = para(d, LX, y, LW,
             "Kim Jong Un's first state visit to China puts the two allies' "
             "ties at the centre of the week's diplomacy, months after Xi's "
             "own visit to Pyongyang in June.",
             font(SERIF, 21), leading=28)
    lead_bottom = y

    # ---- Right column (two stories) ----
    RX, RW = 640, R - 640
    y = 156
    y = kicker(d, RX, y, "EUROPE", font(SANS_B, 20))
    y = para(d, RX, y, RW,
             "Trump: Nobel ouster proves prize is political",
             font(SERIF_B, 31), leading=37)
    y += 4
    y = para(d, RX, y, RW,
             "Norway's ruling party denies Nobel Peace Prize chair Jorgen "
             "Watne Frydnes a second term — a first in 125 years.",
             font(SERIF, 20), leading=26)
    y += 14
    rule(d, RX, y, R, 1)
    y += 14
    y = kicker(d, RX, y, "CLIMATE", font(SANS_B, 20))
    y = para(d, RX, y, RW,
             "Strongest El Niño on record peaks Dec–Jan",
             font(SERIF_B, 31), leading=37)
    y += 4
    y = para(d, RX, y, RW,
             "UN weather agency: strongest since 1950, 'off the charts'. "
             "November was the first month ever 2°C above pre-industrial "
             "levels.",
             font(SERIF, 20), leading=26)
    right_bottom = y

    # ---- Divider above bottom band ----
    band_y = max(lead_bottom, right_bottom) + 16
    rule(d, M, band_y, R, 2)

    # ---- Bottom band: four stories ----
    col_w = (R - M - 3 * 24) // 4
    stories = [
        ("ASIA",
         "India passes women's quota, bigger parliament",
         "Rajya Sabha votes 177–65: a third of seats for women from 2029."),
        ("UKRAINE",
         "US warns Ukraine war risks spreading",
         "Rubio tells NATO the threat of the war 'metastasising' has grown."),
        ("MIDDLE EAST",
         "Eisenkot back on track to oust Netanyahu",
         "Six Bennett MPs break ranks and enter coalition talks with him."),
        ("TURKEY",
         "Magnitude 5.5 quake shakes central Turkey",
         "The quake hits Corum, felt in Ankara; no deaths are reported."),
    ]
    y = band_y + 16
    band_bottom = y
    for i, (kick, head, body) in enumerate(stories):
        x = M + i * (col_w + 24)
        yy = kicker(d, x, y, kick, font(SANS_B, 17))
        yy = para(d, x, yy, col_w, head, font(SERIF_B, 25), leading=30)
        yy += 4
        yy = para(d, x, yy, col_w, body, font(SERIF, 18), leading=24)
        band_bottom = max(band_bottom, yy)
        if i < 3:
            d.line([(x + col_w + 12, y), (x + col_w + 12, band_bottom + 8)],
                   fill=(200, 194, 180), width=1)

    # ---- Footer ticker (placed below the bottom band) ----
    fy = band_bottom + 18
    rule(d, M, fy, R, 2)
    f_foot = font(SANS_B, 18)
    tick = ("ALSO TODAY  •  Gukesh draws game 7 of the World Chess "
            "Championship  •  Clay yet to decide $1m Riemann prize")
    ty = fy + 12
    for line in wrap(d, tick, f_foot, R - M):
        d.text((M, ty), line, font=f_foot, fill=INK)
        ty += 26
    f_small = font(SANS, 16)
    d.text((M, ty + 8), "4 December 2026  •  The World in One Day",
           font=f_small, fill=MUTED)
    assert ty + 8 + 16 <= H, f"layout overflow: {ty}"

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
