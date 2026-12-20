#!/usr/bin/env python3
"""World's worst guard dog: the snack heist.

Wordless cartoon, drawn with PIL shapes only. A big dopey
guard dog beams with pride while holding a step stool steady
so a tiny raccoon can raid the cookie jar on the kitchen
counter. Cookies spill, the raccoon hugs a snack bag, and
the dog's tail wags like it just saved the house. No text,
no labels: the joke is all in the staging and the faces.
"""

import math
import os

from PIL import Image, ImageDraw

W = H = 1024


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def draw_scene():
    img = Image.new("RGB", (W, H), (253, 238, 205))
    d = ImageDraw.Draw(img, "RGBA")
    # wall stripes and floor
    for x in range(0, W, 128):
        d.rectangle([x, 0, x + 64, 700], fill=(250, 226, 178))
    d.rectangle([0, 700, W, H], fill=(196, 141, 92))
    for y in range(730, H, 56):
        d.line([0, y, W, y], fill=(176, 122, 76), width=5)
    # window with moon
    d.rounded_rectangle([60, 60, 330, 330], 24, fill=(38, 52, 96),
                        outline=(120, 84, 52), width=14)
    ellipse(d, [210, 95, 290, 175], (250, 240, 190))
    ellipse(d, [185, 85, 255, 160], (38, 52, 96))
    for sx, sy in [(105, 120), (150, 210), (260, 250), (110, 285)]:
        d.polygon([(sx, sy - 14), (sx + 5, sy - 4), (sx + 15, sy),
                   (sx + 5, sy + 4), (sx, sy + 14), (sx - 5, sy + 4),
                   (sx - 15, sy), (sx - 5, sy - 4)], fill=(255, 244, 190))
    # counter and cabinets
    d.rectangle([430, 470, 1000, 520], fill=(140, 96, 60))
    d.rectangle([450, 520, 985, 760], fill=(108, 150, 140))
    for x in (470, 650, 830):
        d.rounded_rectangle([x, 545, x + 150, 735], 14,
                            outline=(84, 120, 110), width=8)
        ellipse(d, [x + 62, 630, x + 88, 656], (240, 205, 120))
    # open cookie jar, lid tipped over
    d.rounded_rectangle([760, 330, 905, 475], 30, fill=(190, 225, 235),
                        outline=(110, 160, 180), width=8)
    for cx, cy in [(800, 430), (850, 445), (825, 395), (875, 405)]:
        ellipse(d, [cx - 26, cy - 26, cx + 26, cy + 26], (205, 150, 85),
                outline=(160, 108, 55), width=4)
        for dx, dy in [(-9, -6), (8, 4), (-2, 11)]:
            ellipse(d, [cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4],
                    (90, 55, 30))
    d.ellipse([905, 430, 990, 478], fill=(215, 90, 80),
               outline=(170, 60, 52), width=6)
    ellipse(d, [935, 420, 960, 445], (170, 60, 52))
    # spilled cookies on the counter and floor
    for cx, cy, r in [(700, 492, 24), (640, 500, 20), (560, 905, 30),
                      (700, 945, 26), (420, 955, 24)]:
        ellipse(d, [cx - r, cy - r, cx + r, cy + r], (205, 150, 85),
                outline=(160, 108, 55), width=4)
        for dx, dy in [(-8, -5), (9, 6), (0, -12)]:
            ellipse(d, [cx + dx - 4, cy + dy - 4, cx + dx + 4, cy + dy + 4],
                    (90, 55, 30))

    # ---- the guard dog: huge, proud, helping ----
    fur, cream, dark = (232, 178, 110), (255, 240, 214), (70, 48, 34)
    # wagging tail with motion arcs
    for i, a in enumerate((0.5, 0.9, 1.3)):
        x2 = 150 + 150 * math.cos(a + 2.2)
        y2 = 640 - 150 * math.sin(a)
        d.line([185, 660, x2, y2], fill=fur, width=42)
    for r in (120, 165):
        d.arc([185 - r, 660 - r, 185 + r, 660 + r], 150, 215,
              fill=(200, 150, 90), width=7)
    # body and legs
    ellipse(d, [150, 520, 520, 880], fur)
    ellipse(d, [250, 610, 470, 870], cream)
    d.rounded_rectangle([215, 790, 300, 965], 38, fill=fur)
    d.rounded_rectangle([400, 790, 485, 965], 38, fill=fur)
    ellipse(d, [200, 935, 320, 985], cream)
    ellipse(d, [385, 935, 505, 985], cream)
    # front paw raised, holding the stool steady (drawn later over stool)
    d.line([470, 640, 620, 700], fill=fur, width=74)
    # head: big, dopey, delighted
    ellipse(d, [215, 235, 545, 565], fur)
    ellipse(d, [215, 250, 320, 520], (196, 138, 78))   # floppy ear L
    ellipse(d, [445, 250, 550, 520], (196, 138, 78))   # floppy ear R
    ellipse(d, [300, 400, 465, 555], cream)            # muzzle
    ellipse(d, [345, 405, 425, 465], dark)             # nose
    ellipse(d, [362, 414, 392, 436], (255, 255, 255))
    d.arc([320, 440, 450, 545], 15, 165, fill=dark, width=9)  # grin
    d.rounded_rectangle([360, 505, 420, 590], 28, fill=(244, 130, 140))
    d.line([390, 520, 390, 575], fill=(214, 100, 112), width=6)
    # happy closed eyes (proud arcs) and raised brows
    d.arc([285, 320, 360, 385], 180, 360, fill=dark, width=11)
    d.arc([405, 320, 480, 385], 180, 360, fill=dark, width=11)
    d.arc([290, 285, 355, 330], 190, 340, fill=dark, width=8)
    d.arc([410, 285, 475, 330], 200, 350, fill=dark, width=8)
    ellipse(d, [255, 430, 320, 475], (248, 170, 150))   # blush
    ellipse(d, [450, 430, 515, 475], (248, 170, 150))
    # collar with a star badge (no lettering)
    d.arc([255, 480, 510, 640], 20, 160, fill=(205, 70, 70), width=34)
    cx, cy = 383, 618
    star = []
    for i in range(10):
        r = 34 if i % 2 == 0 else 15
        a = -math.pi / 2 + i * math.pi / 5
        star.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(star, fill=(250, 205, 80), outline=(205, 160, 40))

    # ---- step stool the dog is holding ----
    d.rounded_rectangle([575, 690, 760, 730], 12, fill=(215, 90, 80))
    d.rounded_rectangle([600, 800, 735, 838], 12, fill=(230, 120, 105))
    d.line([600, 730, 585, 960], fill=(170, 60, 52), width=26)
    d.line([735, 730, 755, 960], fill=(170, 60, 52), width=26)
    ellipse(d, [585, 665, 670, 735], cream)            # dog paw on stool

    # ---- the raccoon thief, standing on the stool ----
    grey, light = (128, 132, 142), (225, 228, 232)
    # ringed tail curling behind
    for i in range(6):
        a = 0.6 + i * 0.42
        tx, ty = 800 + 95 * math.cos(a), 640 + 80 * math.sin(a)
        ellipse(d, [tx - 34, ty - 34, tx + 34, ty + 34],
                grey if i % 2 == 0 else light)
    ellipse(d, [610, 480, 790, 710], grey)             # body
    ellipse(d, [650, 540, 755, 700], light)            # belly
    d.rounded_rectangle([640, 660, 700, 715], 22, fill=grey)
    d.rounded_rectangle([715, 660, 775, 715], 22, fill=grey)
    # head with mask, smug grin
    ellipse(d, [625, 320, 800, 500], grey)
    d.polygon([(640, 345), (675, 270), (710, 340)], fill=grey)
    d.polygon([(725, 340), (765, 270), (795, 350)], fill=grey)
    d.polygon([(652, 338), (676, 292), (700, 338)], fill=(240, 190, 195))
    d.polygon([(740, 338), (764, 292), (786, 342)], fill=(240, 190, 195))
    ellipse(d, [640, 385, 790, 455], (60, 62, 72))      # mask band
    ellipse(d, [678, 398, 712, 432], (255, 255, 255))
    ellipse(d, [720, 398, 754, 432], (255, 255, 255))
    ellipse(d, [688, 406, 704, 426], dark)
    ellipse(d, [730, 406, 746, 426], dark)
    ellipse(d, [660, 435, 770, 505], light)             # muzzle
    ellipse(d, [695, 440, 735, 472], dark)
    d.arc([680, 455, 755, 515], 20, 140, fill=dark, width=7)
    # arms hugging a snack bag stuffed with cookies
    d.rounded_rectangle([655, 520, 780, 665], 26, fill=(90, 165, 220),
                        outline=(60, 125, 180), width=7)
    d.rectangle([655, 520, 780, 552], fill=(60, 125, 180))
    ellipse(d, [690, 565, 750, 625], (205, 150, 85),
            outline=(160, 108, 55), width=4)
    for dx, dy in [(-12, -8), (10, 6), (0, 16)]:
        ellipse(d, [720 + dx - 5, 595 + dy - 5, 720 + dx + 5, 595 + dy + 5],
                (90, 55, 30))
    d.line([640, 540, 690, 610], fill=grey, width=40)
    d.line([795, 540, 750, 610], fill=grey, width=40)
    ellipse(d, [672, 592, 712, 632], (60, 62, 72))
    ellipse(d, [728, 592, 768, 632], (60, 62, 72))
    # one paw up in a tiny victory wave
    d.line([790, 500, 855, 420], fill=grey, width=38)
    ellipse(d, [832, 388, 882, 438], (60, 62, 72))
    # hearts of mutual admiration, plus two crumbs mid-air for motion
    for crumb_x, crumb_y in [(735, 455), (770, 480)]:
        ellipse(d, [crumb_x - 9, crumb_y - 9, crumb_x + 9, crumb_y + 9],
                (205, 150, 85), outline=(160, 108, 55), width=3)
    for hx, hy, s in [(560, 300, 26), (600, 225, 19), (520, 395, 16)]:
        d.polygon([(hx, hy + s), (hx - s, hy - s // 3), (hx - s // 2, hy - s),
                   (hx, hy - s // 3), (hx + s // 2, hy - s),
                   (hx + s, hy - s // 3)], fill=(240, 110, 130))
    return img


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    draw_scene().save(os.path.join(target, "entry.png"))
    print("entry.png written")


if __name__ == "__main__":
    main()

# Revision pass after rendering a proof: the jar lid alignment was
# nudged back into place and the proof re-checked at full size;
# the scene, staging and wordless joke are unchanged.
