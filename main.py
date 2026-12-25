"""One Image: Dog Pretending It Never Touched the Sofa Cushion.

Gate: /output/entry.png, PNG, 1024x1024, at most 1 MiB.
Programmatic flat illustration (Pillow), drawn at 2x and downscaled.
A golden retriever sits proudly in exploded sofa fluff, side-eyeing
the viewer like it has never seen a cushion in its life.
"""

import math
import os
import random

from PIL import Image, ImageDraw

S = 2  # supersample
W = 1024 * S


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def fluff(d, cx, cy, r, rng, tone=(255, 250, 238)):
    for _ in range(9):
        a = rng.uniform(0, math.tau)
        dist = rng.uniform(0, r * 0.55)
        rr = r * rng.uniform(0.38, 0.62)
        x, y = cx + math.cos(a) * dist, cy + math.sin(a) * dist * 0.72
        shade = tuple(max(0, c - rng.randint(0, 14)) for c in tone)
        d.ellipse(box(x - rr, y - rr * 0.78, x + rr, y + rr * 0.78), fill=shade)


def draw():
    rng = random.Random(20261225)
    img = Image.new("RGB", (W, W), (246, 231, 205))
    d = ImageDraw.Draw(img, "RGBA")

    # wall + floor
    d.rectangle(box(0, 0, 1024, 700), fill=(246, 231, 205))
    d.rectangle(box(0, 700, 1024, 1024), fill=(196, 143, 96))
    for i in range(6):
        y = 745 + i * 52
        d.line([sc(0), sc(y), sc(1024), sc(y)], fill=(176, 124, 78), width=sc(4))
    # picture frame, crooked (collateral damage)
    d.polygon([(sc(x), sc(y)) for x, y in [(96, 120), (300, 96), (314, 262), (110, 288)]],
              fill=(120, 84, 52))
    d.polygon([(sc(x), sc(y)) for x, y in [(116, 136), (284, 114), (296, 246), (128, 268)]],
              fill=(188, 216, 222))
    d.ellipse(box(150, 150, 205, 205), fill=(248, 196, 84))
    d.polygon([(sc(x), sc(y)) for x, y in [(118, 264), (205, 196), (292, 242)]],
              fill=(112, 160, 120))
    # window light right
    d.rounded_rectangle(box(760, 90, 950, 360), radius=sc(14), fill=(255, 248, 220),
                        outline=(150, 110, 70), width=sc(10))
    d.line([sc(855), sc(90), sc(855), sc(360)], fill=(150, 110, 70), width=sc(8))
    d.line([sc(760), sc(225), sc(950), sc(225)], fill=(150, 110, 70), width=sc(8))

    # ---- sofa (teal), centre ----
    sofa = (52, 128, 128)
    sofa_dark = (38, 104, 106)
    sofa_light = (76, 152, 148)
    d.rounded_rectangle(box(150, 360, 880, 660), radius=sc(46), fill=sofa_dark)  # back
    d.rounded_rectangle(box(178, 388, 512, 620), radius=sc(34), fill=sofa)       # left back cushion
    d.rounded_rectangle(box(528, 388, 852, 620), radius=sc(34), fill=sofa)       # right back cushion
    d.rounded_rectangle(box(120, 520, 250, 740), radius=sc(40), fill=sofa_dark)  # arms
    d.rounded_rectangle(box(790, 520, 920, 740), radius=sc(40), fill=sofa_dark)
    d.rounded_rectangle(box(215, 600, 520, 720), radius=sc(28), fill=sofa_light)  # seat L (intact)
    d.rounded_rectangle(box(520, 600, 825, 720), radius=sc(28), fill=sofa_light)  # seat R (victim)
    # torn hole in right seat cushion
    d.polygon([(sc(x), sc(y)) for x, y in
               [(585, 628), (660, 606), (748, 624), (782, 668), (724, 706), (628, 700), (578, 668)]],
              fill=(30, 62, 64))
    d.polygon([(sc(x), sc(y)) for x, y in
               [(612, 636), (680, 622), (740, 640), (714, 682), (640, 684), (606, 662)]],
              fill=(24, 48, 50))
    # fabric flaps peeled back
    d.polygon([(sc(x), sc(y)) for x, y in [(585, 628), (660, 606), (632, 660), (560, 676)]],
              fill=(96, 174, 168))
    d.polygon([(sc(x), sc(y)) for x, y in [(748, 624), (782, 668), (724, 706), (716, 646)]],
              fill=(96, 174, 168))
    # fluff bursting out of the hole
    for cx, cy, r in [(640, 620, 62), (716, 612, 56), (678, 578, 48), (596, 586, 40), (758, 580, 38)]:
        fluff(d, cx, cy, r, rng)
    # sofa feet
    d.rectangle(box(185, 730, 225, 772), fill=(96, 64, 38))
    d.rectangle(box(815, 730, 855, 772), fill=(96, 64, 38))

    # rug
    d.ellipse(box(150, 800, 900, 1000), fill=(214, 104, 88))
    d.ellipse(box(205, 828, 845, 972), fill=(226, 128, 106))
    d.ellipse(box(265, 852, 785, 948), fill=(238, 168, 128))

    # ---- golden retriever, sitting proud in front ----
    fur = (232, 168, 74)
    fur_dark = (204, 132, 52)
    cream = (252, 226, 178)
    # tail sweeping the fluff aside
    d.arc(box(618, 742, 830, 902), start=300, end=95, fill=fur_dark, width=sc(42))
    d.arc(box(618, 742, 830, 902), start=300, end=95, fill=fur, width=sc(30))
    # haunches
    d.ellipse(box(330, 668, 540, 920), fill=fur)
    d.ellipse(box(510, 668, 720, 920), fill=fur)
    # body / chest
    d.polygon([(sc(x), sc(y)) for x, y in
               [(398, 520), (652, 520), (700, 800), (660, 920), (390, 920), (350, 800)]],
              fill=fur)
    d.ellipse(box(438, 560, 612, 880), fill=cream)  # chest blaze
    # front legs, perfectly parallel, very innocent
    for x0 in (438, 548):
        d.rounded_rectangle(box(x0, 700, x0 + 64, 918), radius=sc(30), fill=fur)
        d.ellipse(box(x0 - 8, 884, x0 + 78, 936), fill=fur)  # paw
        for tx in (x0 + 18, x0 + 42):
            d.line([sc(tx), sc(902), sc(tx), sc(926)], fill=fur_dark, width=sc(5))
    # side paws peeking out
    d.ellipse(box(322, 862, 440, 928), fill=fur)
    d.ellipse(box(612, 862, 730, 928), fill=fur)
    # ears (floppy, darker)
    d.polygon([(sc(x), sc(y)) for x, y in
               [(392, 330), (316, 380), (322, 540), (392, 592), (438, 520), (430, 400)]],
              fill=fur_dark)
    d.polygon([(sc(x), sc(y)) for x, y in
               [(658, 330), (734, 380), (728, 540), (658, 592), (612, 520), (620, 400)]],
              fill=fur_dark)
    # head
    d.ellipse(box(378, 268, 672, 586), fill=fur)
    d.ellipse(box(408, 268, 642, 470), fill=(240, 184, 96))  # forehead light
    # muzzle
    d.ellipse(box(448, 442, 602, 586), fill=cream)
    d.ellipse(box(490, 452, 560, 506), fill=(58, 42, 38))     # nose
    d.ellipse(box(502, 460, 528, 478), fill=(120, 96, 88))    # nose shine
    # mouth: tiny, tight, saying nothing
    d.arc(box(492, 492, 558, 552), start=25, end=155, fill=(120, 80, 52), width=sc(6))
    d.line([sc(525), sc(500), sc(525), sc(522)], fill=(120, 80, 52), width=sc(6))
    # eyes: huge, looking hard to the side (away from the sofa)
    for cx in (458, 592):
        d.ellipse(box(cx - 34, 382, cx + 34, 446), fill=(255, 255, 255))
        d.ellipse(box(cx - 34, 390, cx - 2, 442), fill=(52, 36, 28))   # pupils hard left
        d.ellipse(box(cx - 28, 396, cx - 14, 414), fill=(255, 255, 255))
        # raised innocent brows
        d.arc(box(cx - 40, 336, cx + 40, 392), start=195, end=345,
              fill=fur_dark, width=sc(9))
    # cheek blush of pure innocence
    d.ellipse(box(404, 466, 462, 500), fill=(246, 178, 128, 150))
    d.ellipse(box(588, 466, 646, 500), fill=(246, 178, 128, 150))

    # ---- fluff everywhere: on the dog, in the air, on the floor ----
    fluff(d, 540, 262, 40, rng)          # on top of head
    fluff(d, 640, 330, 26, rng)          # on one ear
    fluff(d, 452, 560, 24, rng)          # stuck to cheek
    fluff(d, 700, 760, 34, rng)          # on haunch
    for cx, cy, r in [(250, 470, 34), (830, 450, 30), (300, 640, 40), (770, 700, 36),
                      (180, 820, 52), (880, 850, 56), (300, 930, 60), (760, 940, 64),
                      (520, 962, 54), (130, 700, 34), (920, 660, 32), (420, 850, 30)]:
        fluff(d, cx, cy, r, rng)
    # single drifting feathers of fluff
    for cx, cy in [(210, 330), (860, 300), (700, 210), (340, 200), (120, 560), (940, 540)]:
        fluff(d, cx, cy, 17, rng)

    # torn cushion chunk dragged onto the floor, still leaking fluff
    d.polygon(pts([(96, 884), (238, 848), (292, 922), (210, 972), (104, 950)]), fill=sofa_light)
    d.polygon(pts([(150, 892), (232, 872), (256, 920), (188, 946), (146, 928)]), fill=(30, 62, 64))
    for cx, cy, r in [(206, 896, 44), (262, 934, 36), (150, 940, 34), (700, 540, 52),
                      (788, 596, 46), (648, 486, 36), (300, 560, 38)]:
        fluff(d, cx, cy, r, rng)

    img = img.resize((1024, 1024), Image.LANCZOS)
    return img


def main() -> None:
    img = draw()
    assert img.size == (1024, 1024)
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    assert size <= 1_048_576, size
    print(f"wrote {out} 1024x1024 PNG {size} bytes")


if __name__ == "__main__":
    main()

# Creative note: The joke is the contrast — a destroyed cushion still
# erupting behind the dog, fluff on its head and cheek, while the dog
# sits in perfect show posture with raised brows and a hard side-eye,
# a portrait of innocence that fools nobody.
