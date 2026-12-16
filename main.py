#!/usr/bin/env python3
"""Never Touched It — a proud golden retriever denies destroying the sofa.

Procedural PIL illustration, drawn from scratch in code: a cozy living room,
a sofa with one exploded cushion, stuffing everywhere, and the culprit sitting
in front of it with one paw raised in innocent denial.
"""
import os
import random

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
random.seed(48346)

# Palette
WALL = (238, 226, 205)
WALL_SHADE = (222, 205, 180)
FLOOR = (176, 132, 92)
FLOOR_DARK = (150, 108, 72)
RUG = (168, 74, 66)
RUG_EDGE = (128, 52, 48)
SOFA = (88, 122, 140)
SOFA_DARK = (64, 94, 112)
SOFA_LIGHT = (112, 148, 166)
CUSHION_TORN = (196, 120, 84)
FLUFF = (250, 248, 240)
FLUFF_SHADE = (226, 220, 205)
DOG = (226, 168, 84)
DOG_LIGHT = (244, 198, 122)
DOG_DARK = (196, 132, 58)
CREAM = (252, 240, 214)
NOSE = (52, 38, 34)
EYE = (40, 30, 26)
WOOD = (120, 82, 52)


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rounded(d, box, radius, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def fluff_cloud(d, cx, cy, scale, rng):
    """A puffy clump of cushion stuffing."""
    for _ in range(9):
        ox = rng.uniform(-1, 1) * scale
        oy = rng.uniform(-0.55, 0.55) * scale
        r = rng.uniform(0.35, 0.75) * scale
        ellipse(d, [cx + ox - r, cy + oy - r * 0.8, cx + ox + r, cy + oy + r * 0.8],
                FLUFF_SHADE)
    for _ in range(7):
        ox = rng.uniform(-0.9, 0.9) * scale
        oy = rng.uniform(-0.5, 0.4) * scale
        r = rng.uniform(0.3, 0.6) * scale
        ellipse(d, [cx + ox - r, cy + oy - r * 0.8, cx + ox + r, cy + oy + r * 0.8],
                FLUFF)


def draw_room(d, rng):
    # Wall and floor
    d.rectangle([0, 0, W, 700], fill=WALL)
    d.rectangle([0, 700, W, H], fill=FLOOR)
    for i in range(9):  # floor planks
        y = 700 + i * 38
        d.line([0, y, W, y], fill=FLOOR_DARK, width=3)
    for x in range(-200, W, 190):  # plank seams, slight perspective
        d.line([x, 700, x - 90, H], fill=FLOOR_DARK, width=2)
    d.rectangle([0, 688, W, 706], fill=WALL_SHADE)  # skirting

    # Window with daylight, left
    rounded(d, [70, 90, 320, 430], 14, (196, 224, 238), WOOD, 10)
    d.line([195, 90, 195, 430], fill=WOOD, width=8)
    d.line([70, 260, 320, 260], fill=WOOD, width=8)
    ellipse(d, [105, 120, 175, 190], (250, 226, 140))  # sun
    for cx, cy in [(250, 150), (140, 330), (265, 350)]:
        fluff_cloud(d, cx, cy, 34, rng)
    d.rectangle([58, 430, 332, 452], fill=WOOD)  # sill

    # Crooked picture frame, right — knocked askew in the incident
    frame = Image.new("RGBA", (300, 240), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle([4, 4, 296, 236], radius=8, fill=WOOD)
    fd.rectangle([24, 24, 276, 216], fill=(214, 232, 226))
    fd.ellipse([110, 55, 190, 135], fill=DOG)          # portrait of the dog
    fd.polygon([(95, 80), (70, 150), (112, 140)], fill=DOG_DARK)
    fd.polygon([(205, 80), (230, 150), (188, 140)], fill=DOG_DARK)
    fd.ellipse([128, 105, 172, 140], fill=CREAM)
    fd.ellipse([140, 108, 160, 124], fill=NOSE)
    fd.ellipse([118, 82, 134, 98], fill=EYE)
    fd.ellipse([166, 82, 182, 98], fill=EYE)
    fd.rectangle([95, 150, 205, 216], fill=DOG_LIGHT)
    frame = frame.rotate(9, expand=True, resample=Image.BICUBIC)
    return frame


def draw_sofa(d, rng):
    # Shadow
    ellipse(d, [210, 760, 850, 835], (140, 100, 66))
    # Backrest
    rounded(d, [250, 400, 790, 640], 46, SOFA, SOFA_DARK, 5)
    rounded(d, [275, 425, 505, 610], 34, SOFA_LIGHT)
    rounded(d, [535, 425, 765, 610], 34, SOFA_LIGHT)
    # Seat base
    rounded(d, [240, 600, 800, 720], 30, SOFA, SOFA_DARK, 5)
    # Intact left seat cushion
    rounded(d, [275, 585, 510, 680], 26, SOFA_LIGHT, SOFA_DARK, 4)
    # Exploded right cushion: torn shell + stuffing bursting out
    rounded(d, [525, 585, 770, 680], 26, CUSHION_TORN, (150, 84, 56), 4)
    d.polygon([(560, 600), (640, 640), (585, 665), (700, 620), (760, 660),
               (735, 600), (650, 585)], fill=(120, 66, 44))
    fluff_cloud(d, 645, 575, 95, rng)
    fluff_cloud(d, 560, 610, 60, rng)
    fluff_cloud(d, 730, 605, 65, rng)
    fluff_cloud(d, 650, 505, 55, rng)
    # Armrests
    rounded(d, [205, 520, 295, 740], 38, SOFA, SOFA_DARK, 5)
    rounded(d, [745, 520, 835, 740], 38, SOFA, SOFA_DARK, 5)
    rounded(d, [222, 535, 280, 610], 26, SOFA_LIGHT)
    rounded(d, [762, 535, 820, 610], 26, SOFA_LIGHT)
    # A throw pillow, also mauled, on the left seat
    pillow = [(330, 540), (440, 520), (465, 610), (350, 635)]
    d.polygon(pillow, fill=(214, 164, 92), outline=(170, 124, 62))
    d.line([345, 555, 430, 600], fill=(120, 84, 48), width=5)
    fluff_cloud(d, 415, 585, 34, rng)
    # Legs
    for x in (285, 735):
        d.rectangle([x, 715, x + 26, 775], fill=WOOD)


def draw_dog(d, rng):
    cx = 512
    # Tail sweeping the floor, wagging despite everything
    d.line([(cx + 120, 905), (cx + 235, 880), (cx + 300, 915)],
           fill=DOG_DARK, width=34)
    ellipse(d, [cx + 272, 888, cx + 332, 940], DOG_LIGHT)
    # Haunches and body, sitting upright and proud
    ellipse(d, [cx - 175, 760, cx - 55, 955], DOG)
    ellipse(d, [cx + 55, 760, cx + 175, 955], DOG)
    ellipse(d, [cx - 140, 585, cx + 140, 950], DOG)
    ellipse(d, [cx - 88, 650, cx + 88, 945], CREAM)  # chest
    # Front leg planted firmly
    rounded(d, [cx - 105, 790, cx - 45, 950], 28, DOG)
    ellipse(d, [cx - 118, 925, cx - 32, 968], DOG_LIGHT)  # paw
    for i in range(3):
        x = cx - 96 + i * 26
        d.line([x, 938, x, 958], fill=DOG_DARK, width=4)
    # Raised paw of denial
    d.line([(cx + 95, 720), (cx + 185, 610)], fill=DOG, width=52)
    ellipse(d, [cx + 150, 545, cx + 228, 632], DOG_LIGHT, DOG_DARK, 3)
    for i in range(4):  # toe beans, presented to the court
        x = cx + 163 + i * 19
        ellipse(d, [x, 552, x + 15, 574], (216, 140, 128))
    ellipse(d, [cx + 172, 582, cx + 208, 612], (216, 140, 128))
    # Ears, floppy and unbothered
    d.polygon([(cx - 118, 430), (cx - 185, 600), (cx - 92, 625), (cx - 70, 480)],
              fill=DOG_DARK)
    d.polygon([(cx + 118, 430), (cx + 185, 600), (cx + 92, 625), (cx + 70, 480)],
              fill=DOG_DARK)
    # Head held high
    ellipse(d, [cx - 138, 395, cx + 138, 650], DOG)
    ellipse(d, [cx - 100, 420, cx + 100, 560], DOG_LIGHT)
    # Muzzle
    ellipse(d, [cx - 78, 525, cx + 78, 645], CREAM)
    ellipse(d, [cx - 34, 532, cx + 34, 578], NOSE)
    ellipse(d, [cx - 20, 538, cx + 2, 554], (120, 100, 96))
    # Smug closed-mouth smile: the face of total innocence
    d.arc([cx - 55, 565, cx + 5, 625], start=15, end=95, fill=NOSE, width=6)
    d.arc([cx - 5, 565, cx + 55, 625], start=85, end=165, fill=NOSE, width=6)
    # Eyes glancing sideways, away from the evidence
    for ex in (cx - 68, cx + 68):
        ellipse(d, [ex - 24, 462, ex + 24, 510], (255, 255, 255))
        ellipse(d, [ex - 4, 468, ex + 22, 504], EYE)  # pupils shifted right
        ellipse(d, [ex + 8, 472, ex + 17, 483], (255, 255, 255))
    # Raised innocent eyebrows
    d.arc([cx - 100, 425, cx - 38, 465], start=200, end=330, fill=DOG_DARK, width=8)
    d.arc([cx + 38, 425, cx + 100, 465], start=210, end=340, fill=DOG_DARK, width=8)
    # One incriminating tuft of fluff stuck on his head
    fluff_cloud(d, cx - 55, 402, 30, rng)
    fluff_cloud(d, cx + 120, 660, 24, rng)  # and on his shoulder


def main():
    rng = random.Random(20261216)
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)

    frame = draw_room(d, rng)
    img.paste(frame, (655, 95), frame)
    d = ImageDraw.Draw(img)

    # Rug under the crime scene
    ellipse(d, [130, 770, 900, 990], RUG_EDGE)
    ellipse(d, [160, 788, 870, 972], RUG)
    ellipse(d, [230, 820, 800, 945], (188, 96, 84))

    draw_sofa(d, rng)
    draw_dog(d, rng)

    # Stuffing scattered across the whole room
    spots = [(180, 850, 46), (300, 930, 55), (760, 880, 52), (870, 790, 40),
             (150, 730, 34), (880, 700, 36), (420, 965, 42), (655, 950, 48),
             (250, 660, 30), (815, 620, 30), (520, 715, 36), (360, 760, 28)]
    for cx, cy, s in spots:
        fluff_cloud(d, cx, cy, s, rng)
    # Fluff still drifting in the air, settling slowly over the scene
    for _ in range(52):
        x = rng.uniform(120, 920)
        y = rng.uniform(300, 760)
        r = rng.uniform(4, 13)
        ellipse(d, [x - r, y - r * 0.75, x + r, y + r * 0.75], FLUFF)
    # A chewed cushion corner by his planted paw
    d.polygon([(330, 940), (405, 918), (420, 962), (348, 978)],
              fill=CUSHION_TORN, outline=(150, 84, 56))
    fluff_cloud(d, 378, 940, 26, rng)

    img = img.filter(ImageFilter.GaussianBlur(0.6))
    out = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, "JPEG", quality=90)
    size = os.path.getsize(out)
    assert size <= 1024 * 1024, f"entry too large: {size} bytes"
    print(f"wrote {out} ({size} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
