#!/usr/bin/env python3
"""Deny Everything: a cat caught on the keyboard, denying it with one paw
while the other paw is still smashing the keys and the gibberish email
has already been sent. One frame, drawn with Pillow at 2x, saved 1024."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor; all coordinates below are in 1024-space
W = 1024
img = Image.new("RGB", (W * S, W * S), (18, 58, 66))
d = ImageDraw.Draw(img, "RGBA")

INK = (38, 32, 40)
ORANGE = (245, 146, 44)
ORANGE_D = (214, 110, 26)
CREAM = (255, 238, 205)
PINK = (244, 130, 150)
TEAL = (18, 58, 66)


def b(box):
    return [v * S for v in box]


def ell(box, fill, outline=INK, width=7):
    d.ellipse(b(box), fill=fill, outline=outline, width=width * S)


def rr(box, rad, fill, outline=INK, width=6):
    d.rounded_rectangle(b(box), radius=rad * S, fill=fill,
                        outline=outline, width=width * S)


def poly(pts, fill, outline=INK, width=7):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    if outline:
        d.line([(x * S, y * S) for x, y in pts] + [(pts[0][0] * S, pts[0][1] * S)],
               fill=outline, width=width * S, joint="curve")


def line(pts, fill, width=8):
    d.line([(x * S, y * S) for x, y in pts], fill=fill,
           width=width * S, joint="curve")


def arc(box, start, end, fill, width=8):
    d.arc(b(box), start, end, fill=fill, width=width * S)


def font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"):
        if os.path.exists(path):
            return ImageFont.truetype(path, size * S)
    return ImageFont.load_default(size=size * S)


def text(xy, s, size, fill, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=font(size), fill=fill, anchor=anchor)


# ---- room: teal wall, warm spotlight behind the culprit ----
for y in range(W):
    t = y / W
    d.line([(0, y * S), (W * S, y * S)],
           fill=(int(16 + 26 * t), int(62 + 30 * t), int(72 + 26 * t)), width=S)
ell((120, 90, 904, 900), (46, 112, 116), outline=None, width=0)
ell((210, 160, 814, 850), (66, 132, 132), outline=None, width=0)

# ---- monitor with glowing gibberish ----
rr((52, 38, 972, 458), 26, (34, 42, 58), width=8)
rr((80, 66, 944, 430), 16, (13, 34, 58), outline=(90, 200, 220), width=4)
for i, c in enumerate([(244, 100, 100), (250, 200, 90), (110, 220, 140)]):
    ell((104 + i * 34, 84, 126 + i * 34, 106), c, outline=None, width=0)
rows = ["asdfghjkl;qwertyuiop[]zxcvbn",
        "qwertyuiop[]asdfghjkl;zxcvbn",
        "zxcvbnm,./asdfghjkl;qwertyui",
        "pppp;;;;aaaaasssssddddffffgg",
        "asdf asdf asdf asdf asdf asd"]
for i, row in enumerate(rows):
    col = (120, 240, 190) if i % 2 == 0 else (110, 210, 250)
    text((100, 124 + i * 58), row, 44, col)
rr((896, 392, 926, 420), 3, (160, 255, 210), outline=None, width=0)

# ---- keyboard the cat is sitting on ----
poly([(64, 996), (960, 996), (892, 786), (132, 786)], (52, 62, 84), width=8)
poly([(132, 786), (892, 786), (880, 820), (144, 820)], (74, 88, 112), outline=None)
key_cols = 13
for r in range(3):
    y0 = 828 + r * 46
    for c in range(key_cols):
        x0 = 108 + c * 63 + r * 10
        shade = (196, 208, 226) if (r + c) % 2 else (168, 184, 208)
        rr((x0, y0, x0 + 52, y0 + 36), 8, shade, width=4)
rr((300, 930, 664, 966), 10, (210, 220, 236), width=4)  # spacebar
rr((812, 918, 944, 964), 10, (226, 62, 62), width=5)    # Enter, front row
text((818, 929), "ENTER", 24, (255, 255, 255), anchor="la")

# ---- tail curling round to press Enter: the accomplice ----
tail = [(736, 806), (846, 792), (926, 838), (924, 904), (920, 934)]
line(tail, INK, width=42)
line(tail, ORANGE, width=30)
for x, y in [(838, 796), (902, 824), (924, 874)]:
    line([(x - 12, y - 14), (x + 12, y + 14)], ORANGE_D, width=9)
ell((892, 912, 948, 954), ORANGE, width=6)

# ---- body sitting squarely on the keys ----
ell((250, 596, 774, 918), ORANGE, width=8)
ell((356, 676, 668, 916), CREAM, width=0, outline=None)
for x, y in [(306, 700), (718, 700)]:
    line([(x, y), (x + (26 if x < 512 else -26), y + 44)], ORANGE_D, width=11)

# ---- ears, flattened a little: caught ----
poly([(318, 330), (286, 168), (448, 238)], ORANGE, width=8)
poly([(706, 330), (738, 168), (576, 238)], ORANGE, width=8)
poly([(330, 300), (314, 206), (416, 250)], PINK, outline=None)
poly([(694, 300), (710, 206), (608, 250)], PINK, outline=None)

# ---- head: the innocent denying face, huge ----
ell((262, 226, 762, 720), ORANGE, width=9)
for dx in (-64, 0, 64):
    line([(512 + dx, 238), (512 + dx, 292)], ORANGE_D, width=13)
ell((368, 520, 656, 706), CREAM, width=0, outline=None)
# wide eyes glancing sideways at the viewer
for cx in (414, 610):
    ell((cx - 62, 386, cx + 62, 540), (255, 255, 255), width=7)
    ell((cx - 52, 424, cx + 8, 516), INK, outline=None, width=0)
    ell((cx - 44, 432, cx - 16, 466), (255, 255, 255), outline=None, width=0)
# raised, tilted innocent brows
arc((340, 330, 486, 430), 195, 335, INK, width=11)
arc((538, 330, 684, 430), 205, 345, INK, width=11)
# nose, small shocked "o" mouth, blush
poly([(484, 566), (540, 566), (512, 596)], PINK, width=5)
ell((492, 612, 532, 656), (120, 52, 52), width=6)
ell((300, 540, 392, 592), (248, 160, 130), outline=None, width=0)
ell((632, 540, 724, 592), (248, 160, 130), outline=None, width=0)
for sgn in (-1, 1):
    for i, dy in enumerate((-16, 6, 28)):
        line([(512 + sgn * 128, 576 + dy),
              (512 + sgn * 238, 560 + dy + i * 10)], (255, 248, 235), width=6)

# ---- raised paw, palm out: "stop, not me" ----
line([(348, 712), (238, 596)], INK, width=92)
line([(348, 712), (238, 596)], ORANGE, width=74)
ell((118, 420, 308, 628), ORANGE, width=8)
ell((168, 516, 258, 600), PINK, width=5)
for cx, cy in [(152, 478), (196, 452), (242, 452), (278, 484)]:
    ell((cx - 24, cy - 30, cx + 24, cy + 30), PINK, width=5)

# ---- other paw still planted on the keys, mashing them flat ----
for kx in (676, 742, 808):
    rr((kx, 866, kx + 58, 898), 8, (120, 134, 158), width=4)
line([(664, 706), (744, 800)], INK, width=96)
line([(664, 706), (744, 800)], ORANGE, width=78)
ell((656, 758, 848, 884), ORANGE, width=8)
for cx, cy in [(690, 856), (744, 868), (798, 868), (836, 848)]:
    ell((cx - 30, cy - 28, cx + 30, cy + 28), ORANGE, width=6)
ell((672, 776, 832, 862), ORANGE, outline=None, width=0)
for cx in (717, 771, 820):
    line([(cx, 838), (cx, 876)], ORANGE_D, width=7)

# ---- denial shake + guilt sweat ----
for r in (118, 152):
    arc((213 - r, 524 - r, 213 + r, 524 + r), 150, 235, (255, 240, 200), width=9)
for cx, cy, s in [(298, 318, 27), (726, 318, 27)]:
    poly([(cx, cy - s), (cx + s * 0.72, cy + s * 0.55),
          (cx - s * 0.72, cy + s * 0.55)], (130, 220, 250), width=5)
    ell((cx - s * 0.72, cy + s * 0.1, cx + s * 0.72, cy + s * 1.05),
        (130, 220, 250), width=5)

# ---- keycaps flying off the mashed keys ----
for cx, cy, ang, ch in [(872, 724, -24, "A"), (930, 646, 18, "S"),
                         (812, 648, 30, "D")]:
    cap = Image.new("RGBA", (96 * S, 96 * S), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cap)
    cd.rounded_rectangle([6 * S, 6 * S, 90 * S, 90 * S], radius=16 * S,
                         fill=(226, 234, 246, 255), outline=INK + (255,),
                         width=6 * S)
    cd.text((48 * S, 46 * S), ch, font=font(52), fill=INK, anchor="mm")
    cap = cap.rotate(ang, resample=Image.BICUBIC, expand=True)
    img.paste(cap, (int((cx - 48) * S), int((cy - 48) * S)), cap)
d = ImageDraw.Draw(img, "RGBA")
for x, y in [(842, 770), (902, 706), (786, 700)]:
    line([(x, y), (x - 26, y + 34)], (255, 240, 200), width=8)

# ---- the twist: the gibberish email already went out ----
stamp = Image.new("RGBA", (296 * S, 130 * S), (0, 0, 0, 0))
sd = ImageDraw.Draw(stamp)
sd.rounded_rectangle([8 * S, 8 * S, 288 * S, 122 * S], radius=16 * S,
                     outline=(255, 74, 74, 255), width=10 * S)
sd.text((148 * S, 64 * S), "SENT!", font=font(72),
        fill=(255, 96, 96, 255), anchor="mm")
stamp = stamp.rotate(10, resample=Image.BICUBIC, expand=True)
img.paste(stamp, (int(634 * S), int(46 * S)), stamp)

out = img.resize((W, W), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
out.save("/output/entry.png", optimize=True)
print("wrote /output/entry.png", out.size)
