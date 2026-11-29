#!/usr/bin/env python3
"""Render entry.png for 'The World in One Day - Sunday 29 November 2026'.

Fresh code written for this entry only. Draws a newspaper-style front
page with Pillow at build time; the submitted program (main.py) is a
separate stdlib-only copy program and does not run this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 24)
NAVY = (20, 33, 61)
GOLD = (198, 148, 52)
RED = (178, 34, 34)
MUTED = (90, 86, 78)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines fitting pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s, color):
    """Small geometric pictogram for a story cell (s = box size)."""
    if kind == "ballot":  # ballot box with slip
        d.rectangle([x + 4, y + s * 0.45, x + s - 4, y + s - 6], outline=color, width=4)
        d.rectangle([x + s * 0.3, y + 2, x + s * 0.7, y + s * 0.5], fill=color)
    elif kind == "ship":  # tanker hull + waves
        d.polygon([(x + 2, y + s * 0.55), (x + s - 2, y + s * 0.55),
                   (x + s - 14, y + s * 0.8), (x + 14, y + s * 0.8)], fill=color)
        d.rectangle([x + s * 0.3, y + 4, x + s * 0.45, y + s * 0.55], fill=color)
        d.arc([x, y + s * 0.78, x + s * 0.5, y + s + 6], 0, 180, fill=color, width=3)
        d.arc([x + s * 0.5, y + s * 0.78, x + s, y + s + 6], 0, 180, fill=color, width=3)
    elif kind == "port":  # anchor
        d.ellipse([x + s * 0.32, y + 2, x + s * 0.68, y + s * 0.34], outline=color, width=4)
        d.line([x + s * 0.5, y + 4, x + s * 0.5, y + s - 8], fill=color, width=4)
        d.line([x + s * 0.18, y + s * 0.62, x + s * 0.82, y + s * 0.62], fill=color, width=4)
        d.arc([x + s * 0.14, y + s * 0.5, x + s * 0.86, y + s - 2], 180, 360, fill=color, width=4)
    elif kind == "flag":  # waving flag on pole
        d.line([x + 6, y + 2, x + 6, y + s - 4], fill=color, width=4)
        d.polygon([(x + 8, y + 4), (x + s - 4, y + s * 0.22),
                   (x + s - 16, y + s * 0.42), (x + 8, y + s * 0.5)], fill=color)
    elif kind == "scales":  # justice scales
        d.line([x + s * 0.5, y + 4, x + s * 0.5, y + s - 8], fill=color, width=4)
        d.line([x + s * 0.12, y + s * 0.3, x + s * 0.88, y + s * 0.3], fill=color, width=4)
        d.polygon([(x + s * 0.02, y + s * 0.62), (x + s * 0.24, y + s * 0.62),
                   (x + s * 0.13, y + s * 0.34)], outline=color, width=3)
        d.polygon([(x + s * 0.76, y + s * 0.62), (x + s * 0.98, y + s * 0.62),
                   (x + s * 0.87, y + s * 0.34)], outline=color, width=3)
        d.line([x + s * 0.3, y + s - 6, x + s * 0.7, y + s - 6], fill=color, width=4)
    elif kind == "placard":  # protest sign
        d.rectangle([x + 2, y + 2, x + s - 2, y + s * 0.62], outline=color, width=4)
        d.line([x + s * 0.28, y + s * 0.3, x + s * 0.72, y + s * 0.3], fill=color, width=4)
        d.line([x + s * 0.5, y + s * 0.62, x + s * 0.5, y + s - 4], fill=color, width=4)
    elif kind == "pick":  # crossed pick and shovel -> simple pickaxe
        d.arc([x + 2, y + 2, x + s - 2, y + s * 0.55], 200, 340, fill=color, width=5)
        d.line([x + s * 0.5, y + s * 0.3, x + s * 0.82, y + s - 4], fill=color, width=5)
    elif kind == "virus":  # spiked circle
        cx, cy, r = x + s / 2, y + s / 2, s * 0.26
        for ang in range(0, 360, 45):
            import math
            x1 = cx + (r - 2) * math.cos(math.radians(ang))
            y1 = cy + (r - 2) * math.sin(math.radians(ang))
            x2 = cx + (r + 10) * math.cos(math.radians(ang))
            y2 = cy + (r + 10) * math.sin(math.radians(ang))
            d.line([x1, y1, x2, y2], fill=color, width=3)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    elif kind == "flag_race":  # chequered flag
        d.line([x + 6, y + 2, x + 6, y + s - 4], fill=color, width=4)
        for r in range(3):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([x + 10 + c * 11, y + 4 + r * 11,
                                 x + 21 + c * 11, y + 15 + r * 11], fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 128], fill=NAVY)
    d.rectangle([0, 128, W, 134], fill=GOLD)
    d.text((W / 2, 44), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58),
           fill=(255, 255, 255), anchor="mm")
    d.text((W / 2, 102), "SUNDAY  29  NOVEMBER  2026", font=font(SANS_B, 30),
           fill=GOLD, anchor="mm")

    # ---- Lead story: Spain ----
    lx, ly, lw, lh = 24, 152, 976, 176
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=2)
    d.rectangle([lx, ly, lx + lw, ly + 34], fill=RED)
    d.text((lx + 16, ly + 17), "SPAIN DECIDES  •  LEAD STORY", font=font(SANS_B, 19),
           fill=(255, 255, 255), anchor="lm")
    draw_icon(d, "ballot", lx + lw - 108, ly + 52, 96, RED)
    d.text((lx + 16, ly + 50), "Spain votes in snap election",
           font=font(SERIF_B, 36), fill=INK)
    d.text((lx + 16, ly + 90), "as far right nears power",
           font=font(SERIF_B, 36), fill=INK)
    body = font(SANS, 17)
    lines = wrap(d, "Polls tip the conservative People's Party first — but it would need "
                    "far-right Vox to govern and oust Socialist PM Sánchez.", body, lw - 150)
    ty = ly + 128
    for line in lines[:2]:
        d.text((lx + 16, ty), line, font=body, fill=MUTED)
        ty += 20

    # ---- Grid of 8 stories ----
    stories = [
        ("STRAIT OF HORMUZ", "Iran says two tankers hit mines in Hormuz",
         "Tehran says a supertanker carrying 2m barrels of oil and a second vessel "
         "caught fire after striking mines. The claim is unverified.", "ship", (150, 60, 60)),
        ("RED SEA", "Houthis threaten Saudi ports",
         "Yemen's Houthis vow to hit Jeddah and every Saudi Red Sea port after a "
         "Saudi attack on the Ras Isa fuel port.", "port", (40, 90, 140)),
        ("TAIWAN", "China: 'reunification' cannot be stopped",
         "Beijing answers Taiwan's local vote, in which the ruling DPP doubled its "
         "haul to 10 of 22 cities — but lost Taipei.", "flag", (178, 34, 34)),
        ("THE HAGUE", "Duterte trial opens on Monday",
         "Ex-Philippine president Rodrigo Duterte, 81, faces ICC trial on "
         "crimes-against-humanity charges over his drug war.", "scales", (60, 60, 110)),
        ("TIRANA", "Albania protests turn violent",
         "A second day of student-led protests brings tear gas and rubber bullets; "
         "12 more people are hurt.", "placard", (200, 120, 40)),
        ("BALOCHISTAN", "Gunmen kill 11 coal miners",
         "Attackers ambush two trucks in south-west Pakistan and flee after "
         "killing 11 miners.", "pick", (90, 70, 70)),
        ("DR CONGO", "Ebola deaths pass 6,000",
         "The outbreak in DR Congo has now killed more than 6,000 people, "
         "government data shows.", "virus", (120, 40, 40)),
        ("FORMULA 1", "Antonelli wins Qatar Grand Prix",
         "New world champion Kimi Antonelli takes the win for Mercedes under the "
         "Lusail floodlights.", "flag_race", (30, 30, 30)),
    ]
    gx, gy = 24, 348
    cw, ch, gap = 482, 144, 8
    kick_f = font(SANS_B, 16)
    head_f = font(SERIF_B, 23)
    body_f = font(SANS, 15)
    for i, (kick, head, summ, icon, color) in enumerate(stories):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], outline=INK, width=2)
        d.rectangle([x, y, x + 8, y + ch], fill=color)
        draw_icon(d, icon, x + cw - 62, y + 12, 48, color)
        d.text((x + 20, y + 10), kick, font=kick_f, fill=color)
        hl = wrap(d, head, head_f, cw - 92)
        ty = y + 34
        for line in hl[:2]:
            d.text((x + 20, ty), line, font=head_f, fill=INK)
            ty += 25
        sl = wrap(d, summ, body_f, cw - 40)
        for line in sl[:3]:
            d.text((x + 20, ty + 2), line, font=body_f, fill=MUTED)
            ty += 19

    # ---- Footer ----
    fy = gy + 4 * ch + 3 * gap + 10
    d.rectangle([0, fy, W, fy + 4], fill=GOLD)
    d.text((W / 2, fy + 26), "Nine stories from Sunday 29 November 2026 — verified against Reuters and AP reporting",
           font=font(SANS, 17), fill=MUTED, anchor="mm")
    d.text((W / 2, fy + 52), "make.fun daily news image  •  Sunday 29 November 2026",
           font=font(SANS_B, 15), fill=MUTED, anchor="mm")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
