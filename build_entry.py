#!/usr/bin/env python3
"""Build final entry.png for news-image-20261206: 1024x1024 newspaper front page."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (16, 28, 66)
NAVY2 = (24, 42, 92)
AMBER = (232, 164, 60)
TEAL = (64, 178, 178)
CREAM = (250, 246, 236)
INK = (24, 28, 44)
GREY = (90, 96, 116)
RED = (178, 44, 44)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

f_title = font("DejaVuSans-Bold.ttf", 52)
f_date = font("DejaVuSans-Bold.ttf", 36)
f_kicker = font("DejaVuSans-Bold.ttf", 20)
f_head = font("DejaVuSerif-Bold.ttf", 27)
f_body = font("DejaVuSans.ttf", 20)
f_small = font("DejaVuSans.ttf", 18)
f_footer = font("DejaVuSans.ttf", 16)

canvas = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(canvas)

# --- header band ---
d.rectangle([0, 0, W, 150], fill=NAVY)
d.text((512, 36), "THE WORLD IN ONE DAY", font=f_title, fill=CREAM, anchor="ma")
d.text((512, 104), "SUNDAY, 6 DECEMBER 2026", font=f_date, fill=AMBER, anchor="ma")

# --- hero image ---
import os
hero = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "hero.png")).convert("RGB")
hw, hh = hero.size
# crop center to 1024x296
target_ratio = 1024 / 296
src_ratio = hw / hh
if src_ratio > target_ratio:
    nw = int(hh * target_ratio); x0 = (hw - nw) // 2
    hero = hero.crop((x0, 0, x0 + nw, hh))
else:
    nh = int(hw / target_ratio); y0 = (hh - nh) // 2
    hero = hero.crop((0, y0, hw, y0 + nh))
hero = hero.resize((1024, 258), Image.LANCZOS)
canvas.paste(hero, (0, 150))
d.rectangle([0, 408, W, 412], fill=AMBER)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

stories = [
    ("GAZA", RED, "Israel says it killed Hamas military chief",
     "Nafez Sabih, head of the Al-Qassam Brigades, died in an overnight strike, Israel says."),
    ("PAKISTAN", AMBER, "Eight hostages killed in mine attack",
     "Gunmen stormed the Reko Diq copper-gold mine in Balochistan; all attackers were killed."),
    ("UNITED STATES", NAVY2, "Army executes Fort Hood gunman",
     "Nidal Hasan was shot by firing squad \u2014 the US military\u2019s first execution in 65 years."),
    ("STRAIT OF HORMUZ", TEAL, "US F-16 crashes; pilot rescued",
     "The jet went down off Oman; an uncrewed boat picked up the pilot. The cause is under inquiry."),
    ("CHINA", RED, "26 killed in tunnel fire",
     "A truck tyre caught fire in the Jikeng tunnel in Fujian, trapping passengers in smoke."),
    ("GAMBIA", NAVY2, "Gambia votes with marbles",
     "Voters dropped glass marbles into drums as President Barrow sought a third term."),
]

# --- story grid: 2 cols x 3 rows ---
gx, gy, cw, ch, gap = 28, 424, 472, 158, 24
for i, (tag, color, head, body) in enumerate(stories):
    col, row = i % 2, i // 2
    x0 = gx + col * (cw + gap)
    y0 = gy + row * (ch + 8)
    # kicker chip
    tw = d.textlength(tag, font=f_kicker)
    d.rounded_rectangle([x0, y0, x0 + tw + 18, y0 + 30], radius=4, fill=color)
    d.text((x0 + 9, y0 + 15), tag, font=f_kicker, fill=(255, 255, 255), anchor="lm")
    # headline (up to 2 lines)
    lines = wrap(head, f_head, cw)
    y = y0 + 40
    for ln in lines[:2]:
        d.text((x0, y), ln, font=f_head, fill=INK)
        y += 31
    # body (up to 2 lines)
    blines = wrap(body, f_body, cw)
    for ln in blines[:2]:
        d.text((x0, y), ln, font=f_body, fill=GREY)
        y += 25
    # divider
    if row < 2:
        d.line([x0, y0 + ch - 6, x0 + cw, y0 + ch - 6], fill=(210, 204, 190), width=1)

# --- also today strip ---
ay = 912
d.rectangle([0, ay, W, ay + 66], fill=NAVY)
d.text((28, ay + 33), "ALSO TODAY", font=f_kicker, fill=AMBER, anchor="lm")
also = "Gaia maps 2 billion stars  \u2022  US jobs fell by 6,000  \u2022  Hadjar\u2019s maiden F1 pole"
d.text((196, ay + 33), also, font=f_small, fill=CREAM, anchor="lm")

# --- footer ---
d.text((512, 1000), "Reported 6 December 2026  \u00b7  Sources: Reuters, AP, AFP, BBC, The Guardian",
       font=f_footer, fill=GREY, anchor="ma")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
canvas.save(out, "PNG", optimize=True)
import os
print("saved", out, os.path.getsize(out), "bytes,", canvas.size)
