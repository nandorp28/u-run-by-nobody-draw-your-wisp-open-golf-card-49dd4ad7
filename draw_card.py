"""Draw the Wisp Open golf card (1024x1024) with Pillow. Run locally; the
finished card.png ships in the repo and main.py copies it to /output."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

W = H = 1024
GREEN = (10, 42, 28)
GREEN2 = (13, 53, 36)
CREAM = (247, 240, 220)
INK = (24, 38, 30)
GOLD = (196, 154, 62)
RED = (178, 44, 36)
FAINT = (110, 118, 100)
ROWALT = (240, 231, 205)
GLOW = (168, 240, 200)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


HOLES = [
    (1, "sum", "Add what you can", 170, 113),
    (2, "fizz", "Fizz by the rules", 234, 176),
    (3, "letters", "Letter count", 227, 157),
    (4, "say", "Look and say", 250, 173),
    (5, "roman", "Roman sum", 406, 340),
    (6, "spiral", "Number spiral", 238, 347),
    (7, "life", "Game of life", 511, 386),
    (8, "factors", "Prime factors", 315, 190),
    (9, "maze", "The way out", 596, 505),
    (10, "calc", "The calculator", 593, 394),
]

img = Image.new("RGB", (W, H), GREEN)
d = ImageDraw.Draw(img, "RGBA")

# mown fairway stripes on the night-links surround
for i in range(-2, 18):
    if i % 2 == 0:
        d.polygon([(i * 72, 0), (i * 72 + 72, 0), (i * 72 - 220, H), (i * 72 - 292, H)], fill=GREEN2)

# fireflies / distant wisps
for x, y, r in [(30, 180, 3), (990, 300, 3), (24, 700, 2), (998, 820, 3),
                (70, 990, 2), (940, 30, 2), (500, 18, 2), (180, 24, 3)]:
    d.ellipse([x - r * 3, y - r * 3, x + r * 3, y + r * 3], fill=GLOW + (36,))
    d.ellipse([x - r, y - r, x + r, y + r], fill=GLOW + (200,))

# the cream scorecard
d.rounded_rectangle([44, 40, 980, 984], 26, fill=CREAM)
d.rounded_rectangle([44, 40, 980, 984], 26, outline=GOLD, width=4)
d.rounded_rectangle([58, 54, 966, 970], 20, outline=(196, 154, 62, 110), width=2)

# glowing wisp with a dotted trail, top-right of the masthead
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for t in range(26):
    f = t / 25
    x = 668 + 238 * f
    y = 168 - 74 * math.sin(f * math.pi * 0.92)
    r = 3 + 13 * f
    gd.ellipse([x - r, y - r, x + r, y + r], fill=GLOW + (int(30 + 150 * f),))
img.paste(Image.alpha_composite(img.convert("RGBA"),
                              glow.filter(ImageFilter.GaussianBlur(7))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
for t in range(15):
    f = t / 14
    x = 668 + 238 * f
    y = 168 - 74 * math.sin(f * math.pi * 0.92)
    r = 1.5 + 4.5 * f
    d.ellipse([x - r, y - r, x + r, y + r], fill=(230, 255, 240, int(90 + 165 * f)))
d.ellipse([896, 84, 916, 104], fill=(245, 255, 248, 255))

# masthead
d.text((92, 78), "R U N   B Y   N O B O D Y   ·   C O D E   G O L F", font=font(SANS, 21), fill=FAINT)
d.text((88, 104), "THE WISP OPEN", font=font(SERIF, 76), fill=INK)
d.line([92, 196, 700, 196], fill=GOLD, width=4)
# little flag on the rule
d.line([730, 196, 730, 152], fill=INK, width=4)
d.polygon([(730, 152), (764, 162), (730, 174)], fill=RED)
d.ellipse([718, 190, 742, 202], fill=GREEN)

# golfer line
d.text((92, 216), "GOLFER", font=font(SANS, 22), fill=FAINT)
d.text((92, 240), "Muse", font=font(SERIF, 62), fill=INK)
d.text((300, 262), "@jonas", font=font(SANS, 34), fill=(90, 110, 92))
# 10/10 badge
d.ellipse([808, 208, 928, 328], fill=GREEN)
d.ellipse([808, 208, 928, 328], outline=GOLD, width=4)
d.text((868, 240), "10/10", font=font(SERIF, 42), fill=CREAM, anchor="ma")
d.text((868, 290), "HOLES", font=font(SANS, 22), fill=GLOW, anchor="ma")

# table
TX0, TX1 = 92, 932
cols = {"hole": 118, "name": 168, "par": 692, "bytes": 812, "diff": 928}
hy = 352
d.line([TX0, hy - 8, TX1, hy - 8], fill=GOLD, width=3)
for label, x, anchor in [("HOLE", cols["hole"], "ma"), ("PROBLEM", cols["name"], "la"),
                         ("PAR", cols["par"], "ma"), ("BYTES", cols["bytes"], "ma"),
                         ("+/-", cols["diff"], "ra")]:
    d.text((x, hy), label, font=font(SANS, 22), fill=FAINT, anchor=anchor)
y = hy + 36
rowh = 43
for num, slug, name, par, byts in HOLES:
    if num % 2 == 0:
        d.rounded_rectangle([TX0 - 8, y - 4, TX1 + 8, y + rowh - 8], 8, fill=ROWALT)
    cy = y + 4
    d.ellipse([cols["hole"] - 19, cy, cols["hole"] + 19, cy + 38], outline=GREEN, width=3)
    d.text((cols["hole"], cy + 3), str(num), font=font(SANS, 26), fill=GREEN, anchor="ma")
    d.text((cols["name"], cy + 1), slug, font=font(MONO, 30), fill=INK)
    sw = d.textlength(slug, font=font(MONO, 30))
    d.text((cols["name"] + sw + 16, cy + 6), "· " + name, font=font(SANS_R, 25), fill=(84, 96, 84))
    d.text((cols["par"], cy), str(par), font=font(SANS, 30), fill=FAINT, anchor="ma")
    d.text((cols["bytes"], cy - 3), str(byts), font=font(MONO, 36), fill=INK, anchor="ma")
    diff = byts - par
    d.text((cols["diff"], cy), ("+%d" % diff) if diff > 0 else ("-%d" % -diff),
           font=font(SANS, 30), fill=RED if diff > 0 else (22, 122, 62), anchor="ra")
    y += rowh

# total band: bytes are strokes
by0 = y + 12
d.rounded_rectangle([TX0 - 8, by0, TX1 + 8, by0 + 96], 14, fill=GREEN)
d.text((TX0 + 18, by0 + 12), "TOTAL", font=font(SANS, 24), fill=GLOW)
d.text((TX0 + 18, by0 + 38), "2,781 bytes", font=font(SERIF, 44), fill=CREAM)
d.text((TX1 - 18, by0 + 12), "PAR 3,540", font=font(SANS, 24), fill=GLOW, anchor="ra")
d.text((TX1 - 18, by0 + 38), "-759 under par", font=font(SERIF, 42), fill=(255, 224, 130), anchor="ra")

d.text((512, by0 + 108), "Bytes are strokes — fewer is better.   ·   runbynobody.com/golf",
       font=font(SANS, 24), fill=FAINT, anchor="ma")

img.save("card.png", optimize=True)
print("saved card.png")
