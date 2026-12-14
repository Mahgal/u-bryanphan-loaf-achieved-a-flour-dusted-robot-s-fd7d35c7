"""Draw 'Loaf Achieved': a flour-dusted kitchen robot hoisting a
hilariously lopsided sourdough. Deterministic PIL rendering at
1024x1024; writes assets/entry.png. Charm first, comedy second,
clarity always: big hopeful face, sagging loaf, warm kitchen.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1024
random.seed(20261214)

img = Image.new("RGB", (W, H), (250, 231, 199))
d = ImageDraw.Draw(img, "RGBA")

# Warm kitchen wall: soft vertical gradient.
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(252 - 30 * t), int(236 - 44 * t),
                                   int(205 - 55 * t)))
# Floor boards.
d.rectangle([0, 820, W, H], fill=(196, 138, 92))
for x in range(0, W, 128):
    d.line([(x, 820), (x - 40, H)], fill=(172, 116, 74), width=4)
d.line([(0, 820), (W, 820)], fill=(160, 104, 64), width=6)

# Window with morning light, upper left.
d.rounded_rectangle([70, 80, 330, 380], 18, fill=(255, 248, 220),
                    outline=(150, 100, 62), width=10)
d.line([(200, 80), (200, 380)], fill=(150, 100, 62), width=8)
d.line([(70, 230), (330, 230)], fill=(150, 100, 62), width=8)
d.ellipse([105, 115, 175, 185], fill=(255, 205, 84))
for cx, cy in [(245, 150), (285, 300), (140, 320)]:
    d.ellipse([cx - 42, cy - 18, cx + 42, cy + 18], fill=(255, 255, 255, 200))

# Shelf with jars, upper right.
d.rectangle([660, 250, 980, 272], fill=(150, 100, 62))
for i, (jx, col) in enumerate([(690, (232, 160, 90)), (775, (190, 120, 80)),
                               (860, (240, 200, 120))]):
    d.rounded_rectangle([jx, 165, jx + 62, 250], 10, fill=col,
                        outline=(120, 78, 46), width=4)
    d.rectangle([jx + 8, 148, jx + 54, 168], fill=(120, 78, 46))
    d.ellipse([jx + 14, 195, jx + 48, 228], fill=(255, 244, 214))

# Bunting across the top for celebration.
cols = [(226, 110, 92), (240, 184, 92), (120, 178, 150), (110, 150, 200)]
for i in range(9):
    x = 360 + i * 72
    y = 60 + int(26 * math.sin(i / 8 * math.pi))
    d.polygon([(x, y), (x + 56, y), (x + 28, y + 52)], fill=cols[i % 4])

# Sign: the joke in two words.
font_sign = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 42)
pass  # sign moved to the counter front, below

# Counter the robot stands behind.
d.rounded_rectangle([120, 760, 904, 850], 16, fill=(214, 156, 104),
                    outline=(150, 100, 62), width=6)

# --- The robot -------------------------------------------------
cx, cy = 512, 560  # body centre
# Arms raised, hoisting the board (drawn first, behind body edges).
d.line([(cx - 150, cy + 60), (cx - 235, cy - 150)], fill=(96, 128, 140),
       width=46)
d.line([(cx + 150, cy + 60), (cx + 235, cy - 150)], fill=(96, 128, 140),
       width=46)
d.ellipse([cx - 268, cy - 185, cx - 202, cy - 119], fill=(120, 152, 164))
d.ellipse([cx + 202, cy - 185, cx + 268, cy - 119], fill=(120, 152, 164))

# Round body, cream enamel with teal trim.
d.ellipse([cx - 195, cy - 215, cx + 195, cy + 245], fill=(246, 240, 226),
          outline=(96, 128, 140), width=10)
# Apron.
d.polygon([(cx - 120, cy + 30), (cx + 120, cy + 30), (cx + 150, cy + 235),
           (cx - 150, cy + 235)], fill=(126, 178, 158),
          outline=(84, 130, 112))
d.line([(cx - 120, cy + 30), (cx - 60, cy - 60)], fill=(84, 130, 112), width=10)
d.line([(cx + 120, cy + 30), (cx + 60, cy - 60)], fill=(84, 130, 112), width=10)
d.rounded_rectangle([cx - 62, cy + 130, cx + 62, cy + 205], 12,
                    outline=(255, 250, 236), width=6)
# Heart on the apron pocket.
hx, hy = cx, cy + 158
d.ellipse([hx - 26, hy - 14, hx - 2, hy + 12], fill=(226, 110, 92))
d.ellipse([hx + 2, hy - 14, hx + 26, hy + 12], fill=(226, 110, 92))
d.polygon([(hx - 24, hy + 4), (hx + 24, hy + 4), (hx, hy + 34)],
          fill=(226, 110, 92))

# Face: one glowing eye squinting with pride, one wide with hope.
d.ellipse([cx - 118, cy - 168, cx - 28, cy - 78], fill=(255, 255, 255),
          outline=(70, 90, 100), width=6)
d.ellipse([cx - 96, cy - 146, cx - 50, cy - 100], fill=(52, 64, 74))
d.ellipse([cx - 84, cy - 140, cx - 64, cy - 120], fill=(255, 255, 255))
# Squinting proud eye: happy arc with a glow.
d.arc([cx + 34, cy - 150, cx + 124, cy - 84], start=200, end=340,
      fill=(52, 64, 74), width=14)
d.ellipse([cx + 58, cy - 168, cx + 100, cy - 126], fill=(255, 214, 110, 160))
# Rosy cheeks and a wobbly proud smile.
d.ellipse([cx - 160, cy - 78, cx - 96, cy - 38], fill=(244, 160, 140, 170))
d.ellipse([cx + 96, cy - 78, cx + 160, cy - 38], fill=(244, 160, 140, 170))
d.arc([cx - 58, cy - 92, cx + 58, cy - 6], start=25, end=155,
      fill=(120, 72, 40), width=11)
# Antenna with a tiny wheat sprig.
d.line([(cx, cy - 215), (cx + 8, cy - 285)], fill=(96, 128, 140), width=10)
for i in range(5):
    ay = cy - 285 - i * 16
    d.ellipse([cx - 22, ay - 12, cx + 6, ay + 10], fill=(232, 184, 92))
    d.ellipse([cx + 10, ay - 12, cx + 38, ay + 10], fill=(240, 200, 110))

# Flour dusting: white patches on face, apron and shoulders.
for _ in range(110):
    ang = random.uniform(0, 2 * math.pi)
    rad = random.uniform(0, 1) ** 0.6
    x = cx + int(185 * rad * math.cos(ang))
    y = cy + 10 + int(225 * rad * math.sin(ang))
    r = random.randint(3, 13)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 70))
# A flour handprint on the apron.
for dx, dy in [(0, 0), (-22, -26), (-8, -34), (8, -34), (22, -24)]:
    d.ellipse([cx - 95 + dx - 9, cy + 95 + dy - 9,
               cx - 95 + dx + 9, cy + 95 + dy + 9], fill=(255, 255, 255, 200))

# --- The board and the lopsided loaf ---------------------------
board_y = cy - 205
d.rounded_rectangle([cx - 300, board_y, cx + 300, board_y + 34], 14,
                    fill=(186, 128, 80), outline=(140, 92, 54), width=6)
# Loaf leaning hard to the right, sagging over the board edge.
loaf = Image.new("RGBA", (560, 330), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
ld.ellipse([30, 60, 530, 320], fill=(222, 158, 86), outline=(168, 106, 52),
           width=8)
ld.ellipse([70, 40, 470, 250], fill=(236, 182, 106))
# One side slumps: a drooping lobe.
ld.ellipse([400, 150, 555, 330], fill=(222, 158, 86), outline=(168, 106, 52),
           width=8)
# Scoring slashes, drunkenly uneven.
for i, (sx, sy) in enumerate([(150, 105), (245, 88), (340, 118)]):
    ld.arc([sx - 55, sy - 30, sx + 55, sy + 46], start=200, end=330,
           fill=(250, 226, 180), width=16)
# Flour dust on the crust.
for _ in range(70):
    x = random.randint(70, 500)
    y = random.randint(55, 210)
    r = random.randint(3, 10)
    ld.ellipse([x - r, y - r, x + r, y + r], fill=(255, 252, 244, 150))
loaf = loaf.rotate(-9, resample=Image.BICUBIC, expand=False)
loaf = loaf.resize((500, 295), Image.LANCZOS)
img.paste(loaf, (cx - 250, board_y - 272), loaf)
d = ImageDraw.Draw(img, "RGBA")

# Flour puffs drifting in the light.
for _ in range(90):
    x = random.randint(60, 964)
    y = random.randint(120, 760)
    r = random.randint(2, 7)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 110))

# Sparkles of triumph around the loaf.
for sx, sy in [(215, 250), (800, 215), (860, 360), (165, 420)]:
    d.polygon([(sx, sy - 26), (sx + 8, sy - 8), (sx + 26, sy), (sx + 8, sy + 8),
               (sx, sy + 26), (sx - 8, sy + 8), (sx - 26, sy),
               (sx - 8, sy - 8)], fill=(255, 205, 84))

# Sign on the counter front, clear of the loaf.
d.rounded_rectangle([342, 788, 682, 856], 12, fill=(255, 250, 236),
                    outline=(150, 100, 62), width=6)
d.text((512, 822), "LOAF ACHIEVED", font=font_sign, anchor="mm",
       fill=(120, 72, 40))

# Soft vignette.
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-220, -220, W + 220, H + 220], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(160))
dark = Image.new("RGB", (W, H), (120, 74, 44))
img = Image.composite(img, dark, vig)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "assets", "entry.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, "PNG", optimize=True)
print(f"wrote {out}: {img.size[0]}x{img.size[1]}, {os.path.getsize(out)} bytes")
