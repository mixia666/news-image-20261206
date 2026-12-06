#!/usr/bin/env python3
"""Render 'The World in One Day' front page for Sunday 6 December 2026 (1024x1024) with PIL.

Stories are real headlines reported on 6 December 2026 (UTC), each naming its
source and the date. Output: entry.png beside this file (<=1024x1024, <=1 MiB).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = 1024
PAPER = (246, 241, 230)
INK = (22, 24, 29)
WHITE = (255, 253, 246)
RED = (193, 39, 45)
GOLD = (224, 165, 31)
TEAL = (14, 90, 77)
LEAD_BG = (226, 238, 232)
PANEL_BG = (255, 253, 246)
GRAY = (44, 48, 56)
RUST = (179, 84, 30)
BLUE = (32, 80, 158)
NAVY = (30, 60, 110)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, path, start, max_w):
    size = start
    while size > 10 and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 2
    return font(path, size)


def burst_points(cx, cy, r_out, r_in, n=12):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


img = Image.new("RGB", (W, W), PAPER)
d = ImageDraw.Draw(img)

# frame
d.rectangle([5, 5, W - 6, W - 6], outline=INK, width=6)
d.rectangle([17, 17, W - 18, W - 18], outline=INK, width=1)

X0, X1 = 36, W - 36
CW = X1 - X0

# kicker
kf = font(SANS_B, 19)
d.text((X0, 30), "ALL THE NEWS OF ONE DAY — ON ONE PAGE", font=kf, fill=(68, 64, 58))
right = "FRONT PAGE · SUNDAY EDITION"
d.text((X1 - d.textlength(right, font=kf), 30), right, font=kf, fill=(68, 64, 58))

# masthead
mf = fit_font(d, "THE WORLD IN ONE DAY", SERIF_B, 92, CW)
tw = d.textlength("THE WORLD IN ONE DAY", font=mf)
d.text(((W - tw) / 2, 56), "THE WORLD IN ONE DAY", font=mf, fill=INK)

# rules
d.line([X0, 158, X1, 158], fill=INK, width=2)
d.line([X0, 164, X1, 164], fill=INK, width=7)

# date band
d.rectangle([X0, 182, X1, 248], fill=INK)
df = fit_font(d, "SUNDAY · 6 DECEMBER 2026", SANS_B, 46, CW - 60)
dt = "SUNDAY · 6 DECEMBER 2026"
tw = d.textlength(dt, font=df)
d.text(((W - tw) / 2, 192), dt, font=df, fill=(253, 252, 248))

# ---------------- lead: Reko Diq ----------------
LY0, LY1 = 264, 508
d.rectangle([X0, LY0, X1, LY1], fill=LEAD_BG, outline=TEAL, width=3)
art_cx, art_cy, art_r = 852, (LY0 + LY1) // 2, 100
tx = X0 + 22
tmax = art_cx - art_r - 26 - tx

tag = "LEAD STORY — PAKISTAN · BALOCHISTAN"
tf = font(SANS_B, 19)
tag_w = d.textlength(tag, font=tf) + 24
d.rectangle([tx, LY0 + 18, tx + tag_w, LY0 + 46], fill=RED)
d.text((tx + 12, LY0 + 23), tag, font=tf, fill=WHITE)

hf = font(SANS_B, 44)
y = LY0 + 56
for line in wrap(d, "EIGHT HOSTAGES KILLED IN ATTACK ON PAKISTAN MINE", hf, tmax):
    d.text((tx, y), line, font=hf, fill=INK)
    y += 50
sf = font(SANS, 21)
y = LY0 + 164
for line in wrap(d, "Gunmen storm the Reko Diq copper-gold mine; troops evacuate 1,000 staff.", sf, tmax):
    d.text((tx, y), line, font=sf, fill=(35, 39, 46))
    y += 27
srf = font(SANS_B, 16)
d.text((tx, LY0 + 218), "Source: Pakistan government · 6 December 2026", font=srf, fill=(90, 30, 30))

# lead art: mountain ridge in a teal disc with a gold burst
g = Image.new("RGBA", (232, 232), (0, 0, 0, 0))
gd = ImageDraw.Draw(g)
c, r = 116, 100
gd.ellipse([c - r, c - r, c + r, c + r], fill=TEAL + (255,))
gd.ellipse([c - r + 10, c - r + 10, c + r - 10, c + r - 10], outline=(246, 241, 230, 255), width=4)
# mountains
gd.polygon([(c - 78, c + 62), (c - 30, c - 18), (c + 8, c + 62)], fill=(246, 241, 230, 255))
gd.polygon([(c - 12, c + 62), (c + 38, c - 34), (c + 82, c + 62)], fill=(226, 238, 232, 255))
gd.line([c - 78, c + 62, c + 82, c + 62], fill=(246, 241, 230, 255), width=4)
# burst above the ridge
gd.polygon(burst_points(c + 38, c - 48, 26, 12, 10), fill=GOLD + (255,))
img.paste(g, (art_cx - 116, art_cy - 116), g)
d = ImageDraw.Draw(img)

# ---------------- panels ----------------
panels = [
    (NAVY, "UNITED STATES — TEXAS",
     "First US Military Execution Since 1961",
     "Nidal Hasan, convicted of the 2009 Fort Hood shooting, is executed by firing squad.",
     "Source: The New York Times · 6 Dec 2026"),
    (RUST, "MIDDLE EAST — THE GULF",
     "Five Tankers Ablaze in the Strait of Hormuz",
     "Iran's Revolutionary Guard says the tankers caught fire in blasts during a ship-to-ship transfer.",
     "Source: Iranian Navy (IRGC) · 6 Dec 2026"),
    (BLUE, "UKRAINE WAR",
     "12 Killed as Russian Strikes Hit Kaniv Dam",
     "Missiles target Kyiv and the Dnipro dam; the Zaporizhzhia nuclear plant is back on the grid.",
     "Source: IAEA · 6 Dec 2026"),
    (TEAL, "CHINA — FUJIAN",
     "26 Killed in Fujian Tunnel Fire",
     "A truck catches fire in the Jikeng Tunnel in Ningde; most of the victims were bus passengers.",
     "Source: CCTV · 6 Dec 2026"),
]
GY0, ROW_H, GAP = 522, 178, 12
COL_W = (CW - GAP) // 2
ptf = font(SANS_B, 16)
phf = font(SANS_B, 26)
pcf = font(SANS, 18)
psf = font(SANS_B, 14)

for i, (color, tag, head, cap, src) in enumerate(panels):
    col, row = i % 2, i // 2
    px = X0 + col * (COL_W + GAP)
    py = GY0 + row * (ROW_H + GAP)
    d.rectangle([px, py, px + COL_W, py + ROW_H], fill=PANEL_BG, outline=INK, width=3)
    ix = px + 14
    tag_w = d.textlength(tag, font=ptf) + 20
    d.rectangle([ix, py + 10, ix + tag_w, py + 36], fill=color)
    d.text((ix + 10, py + 14), tag, font=ptf, fill=WHITE)
    y = py + 44
    for line in wrap(d, head, phf, COL_W - 28):
        d.text((ix, y), line, font=phf, fill=INK)
        y += 30
    y += 4
    for line in wrap(d, cap, pcf, COL_W - 28):
        d.text((ix, y), line, font=pcf, fill=GRAY)
        y += 23
    d.text((ix, py + ROW_H - 24), src, font=psf, fill=(90, 30, 30))

# ---------------- bottom strip ----------------
SY0, SY1 = 902, 992
d.rectangle([X0, SY0, X1, SY1], fill=INK)
atf = font(SANS_B, 17)
d.text((X0 + 20, SY0 + 8), "ALSO TODAY", font=atf, fill=GOLD)
cols = [
    ("US POLITICS", "Schumer to retire in 2028 after nearly 50 years in Congress."),
    ("AUSTRALIA", "Under-16 social media ban hits 1.5m accounts; 40°C heatwave."),
    ("ISRAEL", "Israel says it killed Hamas's military chief in Gaza."),
]
col_w = (CW - 40 - 2 * 22) // 3
bf = font(SANS_B, 16)
btf = font(SANS, 16)
for j, (beat, text) in enumerate(cols):
    cx = X0 + 20 + j * (col_w + 22)
    d.text((cx, SY0 + 30), beat, font=bf, fill=GOLD)
    y = SY0 + 50
    for line in wrap(d, text, btf, col_w):
        d.text((cx, y), line, font=btf, fill=(243, 239, 227))
        y += 20

img.save("/home/hatch/workspace/makefun-setup/20261206-todaynews/entry.png", optimize=True)
print("saved")
