"""Render the wordless hamster-vs-croissant picture with plain PIL shapes.

Scene (no text anywhere): a tiny hamster leans back, hauling a giant
croissant by a taut rope across a cozy kitchen counter toward a cardboard
hideout where a second tiny hamster waits. Drawn at 2x, downscaled.
"""
from PIL import Image, ImageChops, ImageDraw, ImageFilter
import math
import random

S = 2
W = H = 1024 * S


def sc(v):
    return int(round(v * S))


def pt(p):
    return (sc(p[0]), sc(p[1]))


def box(b):
    return [sc(b[0]), sc(b[1]), sc(b[2]), sc(b[3])]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


img = Image.new("RGB", (W, H), (250, 238, 214))
d = ImageDraw.Draw(img, "RGBA")


def vgrad(y0, y1, top, bottom):
    for y in range(sc(y0), sc(y1)):
        t = (y - sc(y0)) / max(1, sc(y1) - sc(y0))
        d.line([(0, y), (W, y)], fill=lerp(top, bottom, t))


def ellipse(b, fill, outline=None, width=1, dr=None):
    (dr or d).ellipse(box(b), fill=fill, outline=outline, width=sc(width))


def rrect(b, r, fill, outline=None, width=1):
    d.rounded_rectangle(box(b), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width))


def line(points, fill, width=4, dr=None):
    dr = dr or d
    pts = [pt(p) for p in points]
    dr.line(pts, fill=fill, width=sc(width), joint="curve")
    for p in pts:
        r = sc(width) / 2
        dr.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=fill)


def poly(points, fill, outline=None):
    d.polygon([pt(p) for p in points], fill=fill, outline=outline)


def shadow(cx, cy, rx, ry, alpha=70):
    global img, d
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(
        box([cx - rx, cy - ry, cx + rx, cy + ry]), fill=(90, 55, 25, alpha))
    img = Image.alpha_composite(
        img.convert("RGBA"), layer.filter(ImageFilter.GaussianBlur(sc(14)))).convert("RGB")
    d = ImageDraw.Draw(img, "RGBA")


def rot_ellipse(cx, cy, rx, ry, angle, fill, outline=None, width=2):
    pad = int(max(rx, ry)) + 8
    layer = Image.new("RGBA", (sc(pad * 2), sc(pad * 2)), (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(
        box([pad - rx, pad - ry, pad + rx, pad + ry]), fill=fill,
        outline=outline, width=sc(width))
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=False)
    img.paste(layer, (sc(cx - pad), sc(cy - pad)), layer)


# ---------------- room ----------------
vgrad(0, 688, (253, 243, 219), (246, 222, 182))
for tx in range(0, 1024, 128):
    line([(tx, 470), (tx, 688)], (238, 210, 168, 90), 3)
line([(0, 580), (1024, 580)], (238, 210, 168, 90), 3)
line([(0, 470), (1024, 470)], (238, 210, 168, 90), 3)

# window with morning light
rrect([344, 48, 656, 348], 26, (255, 252, 240))
win = Image.new("RGB", (sc(268), sc(256)))
wd = ImageDraw.Draw(win)
for y in range(sc(256)):
    wd.line([(0, y), (sc(268), y)],
            fill=lerp((166, 212, 234), (255, 240, 196), y / sc(256)))
mask = Image.new("L", (sc(268), sc(256)), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, sc(268), sc(256)], radius=sc(18), fill=255)
img.paste(win, (sc(366), sc(70)), mask)
d = ImageDraw.Draw(img, "RGBA")
ellipse([534, 100, 612, 178], (255, 214, 110))
ellipse([398, 124, 500, 162], (255, 255, 255, 225))
ellipse([438, 106, 530, 146], (255, 255, 255, 225))
line([(500, 70), (500, 326)], (255, 252, 240), 14)
line([(366, 198), (634, 198)], (255, 252, 240), 14)
rrect([332, 340, 668, 364], 10, (226, 188, 140))
rrect([572, 292, 626, 344], 8, (196, 110, 74))
for ang, ln in [(-50, 56), (-25, 72), (0, 80), (25, 68), (50, 52)]:
    ex = 599 + ln * math.sin(math.radians(ang))
    ey = 294 - ln * math.cos(math.radians(ang))
    line([(599, 296), ((599 + ex) / 2, (296 + ey) / 2 - 8), (ex, ey)],
         (96, 160, 92), 9)
    ellipse([ex - 13, ey - 13, ex + 13, ey + 13], (110, 178, 100))

# two quiet utensils right of the window
for hx, kind in [(742, "spoon"), (812, "spatula")]:
    line([(hx, 56), (hx, 146)], (170, 130, 92), 5)
    if kind == "spoon":
        ellipse([hx - 27, 146, hx + 27, 224], (206, 170, 128))
        ellipse([hx - 16, 160, hx + 16, 210], (228, 196, 154))
    else:
        rrect([hx - 31, 146, hx + 31, 226], 12, (206, 170, 128))
        line([(hx - 14, 164), (hx - 14, 208)], (228, 196, 154), 6)
        line([(hx + 14, 164), (hx + 14, 208)], (228, 196, 154), 6)

# shelf with jam jars, top-left
rrect([52, 238, 292, 258], 8, (206, 164, 116))
for jx, jw, jh, col in [(72, 52, 78, (214, 110, 96)), (140, 60, 96, (232, 166, 84)),
                        (216, 52, 70, (150, 190, 120))]:
    rrect([jx, 238 - jh, jx + jw, 238], 12, col)
    rrect([jx + 6, 238 - jh - 16, jx + jw - 6, 238 - jh + 4], 6, (170, 124, 84))
    ellipse([jx + 10, 238 - jh + 16, jx + 24, 238 - 22], (255, 255, 255, 90))
line([(76, 258), (76, 292)], (170, 130, 92), 6)
line([(268, 258), (268, 292)], (170, 130, 92), 6)

# counter
vgrad(688, 1024, (198, 140, 90), (152, 98, 58))
d = ImageDraw.Draw(img, "RGBA")
line([(0, 688), (1024, 688)], (234, 188, 132), 8)
for gy, alpha in [(786, 46), (884, 40), (966, 36)]:
    pts = [(x, gy + 6 * math.sin(x / 140.0 + gy)) for x in range(0, 1025, 64)]
    line(pts, (122, 76, 42, alpha), 4)
shadow(540, 850, 440, 120, 22)

# ---------------- hideout (destination, far left) ----------------
shadow(116, 902, 132, 24, 80)
poly([(18, 902), (18, 676), (116, 622), (214, 676), (214, 902)], (205, 158, 104))
poly([(18, 676), (116, 622), (214, 676), (116, 726)], (224, 180, 124))
line([(18, 676), (116, 726), (214, 676)], (172, 124, 74), 5)
line([(116, 622), (116, 726)], (172, 124, 74), 4)
# doorway with warm glow
ellipse([62, 730, 172, 902], (120, 76, 42))
ellipse([71, 739, 163, 902], (255, 196, 110))
ellipse([82, 752, 152, 902], (255, 218, 146))
# second hamster peeking out, paws on the rim
ellipse([92, 768, 120, 796], (244, 196, 148))
ellipse([120, 768, 148, 796], (244, 196, 148))
ellipse([99, 775, 113, 789], (248, 170, 160))
ellipse([127, 775, 141, 789], (248, 170, 160))
ellipse([86, 784, 154, 850], (250, 226, 196))
ellipse([101, 804, 114, 817], (70, 48, 36))
ellipse([126, 804, 139, 817], (70, 48, 36))
ellipse([110, 822, 131, 837], (244, 140, 148))
ellipse([76, 856, 104, 882], (250, 226, 196))
ellipse([136, 856, 164, 882], (250, 226, 196))
# blanket spilling from the door
poly([(48, 902), (78, 868), (156, 868), (188, 902)], (196, 96, 96))
line([(62, 890), (174, 890)], (228, 142, 142), 5)

# ---------------- plate it came from + crumb trail ----------------
shadow(930, 884, 104, 20, 70)
rot_ellipse(928, 858, 104, 30, -7, (250, 248, 242), (204, 194, 180), 3)
rot_ellipse(928, 856, 72, 19, -7, (237, 231, 221))
d = ImageDraw.Draw(img, "RGBA")
for cx, cy, r in [(862, 896, 9), (806, 912, 7), (748, 898, 10), (692, 916, 6),
                  (640, 902, 8), (590, 918, 6), (884, 920, 6), (716, 876, 5)]:
    ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], (216, 152, 80))
    ellipse([cx - r * 0.5, cy - r * 0.5, cx + r * 0.2, cy], (240, 192, 120))

# ---------------- the giant croissant ----------------
# Side view resting on the counter: near-flat base, domed top, fat middle,
# tapered tips. Height profile follows a sine along the length.
def croissant_x(t):
    return 470 + 520 * t


def croissant_bottom(t):
    return 864 - 14 * math.sin(math.pi * t)


def croissant_height(t):
    return (30 + 208 * (math.sin(math.pi * t) ** 0.9)) * (1 + 0.018 * math.sin(14 * math.pi * t - 1.57))


def croissant_top(t):
    return croissant_bottom(t) - croissant_height(t)


top_pts = [(croissant_x(i / 60), croissant_top(i / 60)) for i in range(61)]
bot_pts = [(croissant_x(i / 60), croissant_bottom(i / 60)) for i in range(61)]
silhouette = top_pts + bot_pts[::-1]

shadow(728, 892, 292, 34, 90)
poly([(x, y + 12) for x, y in silhouette], (150, 84, 36))
poly(silhouette, (232, 162, 82))

# segment bands clipped to the silhouette
clip = Image.new("L", (W, H), 0)
ImageDraw.Draw(clip).polygon([pt(p) for p in silhouette], fill=255)
bands = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(bands)
seg_cols = [(206, 126, 56), (232, 162, 80), (218, 142, 64), (240, 174, 92),
            (218, 142, 64), (232, 162, 80), (206, 126, 56)]
bounds = [0.0, 0.13, 0.28, 0.42, 0.58, 0.72, 0.87, 1.0]
for k in range(7):
    t0, t1 = bounds[k], bounds[k + 1]
    pts = [(croissant_x(t0 + (t1 - t0) * i / 12),
            croissant_top(t0 + (t1 - t0) * i / 12) - 4) for i in range(13)]
    pts += [(croissant_x(t0 + (t1 - t0) * i / 12),
             croissant_bottom(t0 + (t1 - t0) * i / 12) + 4)
            for i in range(12, -1, -1)]
    bd.polygon([pt(p) for p in pts], fill=seg_cols[k] + (255,))
# one soft highlight along the dome and a thin toasted base
bd.ellipse(box([560, 640, 900, 742]), fill=(255, 230, 164, 60))
base_pts = [(croissant_x(i / 40), croissant_bottom(i / 40) - 34) for i in range(41)]
base_pts += [(croissant_x(i / 40), croissant_bottom(i / 40) + 4)
             for i in range(40, -1, -1)]
bd.polygon([pt(p) for p in base_pts], fill=(158, 88, 38, 66))
bands.putalpha(ImageChops.darker(bands.split()[3], clip))
img.paste(bands, (0, 0), bands)
d = ImageDraw.Draw(img, "RGBA")
# ridge curves between segments, bowing toward the nearer tip
for t in bounds[1:-1]:
    x = croissant_x(t)
    top, bot = croissant_top(t), croissant_bottom(t)
    bow = 26 if t < 0.5 else -26
    pts = []
    for i in range(21):
        f = i / 20
        pts.append((x + bow * math.sin(math.pi * f), top + (bot - top) * f))
    line(pts, (166, 96, 42, 220), 6)
    line([(px + 8, py) for px, py in pts], (255, 224, 152, 160), 4)
# flaky speckles
random.seed(7)
for _ in range(110):
    t = random.uniform(0.03, 0.97)
    x = croissant_x(t) + random.uniform(-30, 30)
    top, bot = croissant_top(t), croissant_bottom(t)
    py = top + random.uniform(0.08, 0.92) * (bot - top)
    s = random.uniform(2.5, 5.5)
    ellipse([x - s, py - s * 0.6, x + s, py + s * 0.6], (170, 100, 44, 150))
line(silhouette + [silhouette[0]], (150, 84, 36, 200), 4)

# ---------------- rope loop round the near tip ----------------
loop = Image.new("RGBA", (sc(120), sc(84)), (0, 0, 0, 0))
ld = ImageDraw.Draw(loop)
ld.ellipse(box([14, 10, 106, 74]), outline=(146, 104, 62), width=sc(11))
ld.ellipse(box([14, 10, 106, 74]), outline=(198, 154, 102), width=sc(5))
loop = loop.rotate(16, resample=Image.BICUBIC, expand=True)
img.paste(loop, (sc(452), sc(782)), loop)
d = ImageDraw.Draw(img, "RGBA")

# ---------------- the tiny hamster, drawn then leaned back ----------------
shadow(318, 904, 112, 22, 85)
for i, yy in enumerate((896, 912, 928)):
    line([(252 + i * 16, yy), (398 - i * 12, yy - 5)], (122, 78, 44, 150), 4)

ham = Image.new("RGBA", (sc(340), sc(380)), (0, 0, 0, 0))
hd = ImageDraw.Draw(ham)


def hellipse(b, fill, outline=None, width=1):
    hd.ellipse(box(b), fill=fill, outline=outline, width=sc(width))


def hline(points, fill, width=4):
    line(points, fill, width, dr=hd)


hellipse([38, 252, 76, 290], (250, 232, 206))                    # tail nub
hellipse([52, 168, 212, 352], (244, 186, 128), (196, 140, 88), 3)  # body
hellipse([78, 216, 188, 352], (252, 232, 204))                   # belly
hellipse([120, 168, 212, 240], (232, 156, 92))                   # back patch
hellipse([40, 330, 116, 362], (250, 226, 196), (206, 164, 116), 3)  # foot
hellipse([150, 336, 228, 368], (250, 226, 196), (206, 164, 116), 3)  # foot
for tx in (56, 74, 92):
    hline([(tx, 336), (tx - 7, 352)], (206, 164, 116), 4)
hline([(168, 222), (226, 196)], (244, 186, 128), 27)             # arm
hline([(156, 252), (214, 218)], (238, 172, 112), 25)             # arm
hellipse([214, 182, 246, 214], (250, 226, 196), (206, 164, 116), 3)  # paw
hellipse([200, 204, 232, 236], (250, 226, 196), (206, 164, 116), 3)  # paw
hellipse([62, 52, 182, 176], (248, 202, 146), (196, 140, 88), 3)   # head
hellipse([66, 34, 110, 78], (244, 186, 128), (196, 140, 88), 3)    # ear
hellipse([77, 45, 99, 67], (248, 170, 160))
hellipse([128, 30, 172, 74], (244, 186, 128), (196, 140, 88), 3)   # ear
hellipse([139, 41, 161, 63], (248, 170, 160))
hellipse([88, 112, 182, 178], (252, 236, 212))                   # cheek pouch
hline([(104, 104), (128, 117), (104, 130)], (80, 54, 36), 7)      # squeezed eye
hline([(96, 84), (132, 92)], (150, 100, 60), 6)                  # straining brow
hellipse([158, 124, 184, 146], (240, 128, 140))                  # nose
hline([(130, 152), (140, 144), (150, 152), (160, 144), (168, 150)],
      (150, 90, 70), 5)                                          # grimace
for dy in (-8, 2, 12):
    hline([(162, 136 + dy), (112, 126 + dy * 2)], (212, 182, 152), 3)
hellipse([92, 128, 126, 152], (248, 168, 150, 165))              # effort blush
ham = ham.rotate(21, resample=Image.BICUBIC, expand=True)
img.paste(ham, (sc(196), sc(512)), ham)
d = ImageDraw.Draw(img, "RGBA")
# taut rope from the paws down to the loop round the croissant tip
line([(474, 730), (502, 806)], (146, 104, 62), 12)
line([(474, 730), (502, 806)], (198, 154, 102), 5)
for t in (0.28, 0.52, 0.76):
    x = 474 + (502 - 474) * t
    y = 730 + (806 - 730) * t
    line([(x - 8, y - 4), (x + 8, y + 4)], (146, 104, 62), 4)
for off in (-20, 20):
    d.arc(box([424 + off, 712, 500 + off, 788]), start=115, end=245,
          fill=(170, 128, 84, 190), width=sc(4))
# paws gripping over the rope
ellipse([460, 712, 490, 742], (250, 226, 196), (206, 164, 116), 3)
ellipse([452, 738, 482, 768], (250, 226, 196), (206, 164, 116), 3)

# sweat drops flying off the effort
for cx, cy, s, ang in [(258, 612, 14, -30), (234, 668, 12, -50),
                       (292, 566, 11, -15), (372, 592, 10, 25)]:
    rot_ellipse(cx, cy, s * 0.62, s, ang, (140, 204, 238, 235))
    ellipse([cx - 3, cy - 5, cx + 2, cy + 1], (230, 248, 255, 235))
img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("wrote entry.png")
