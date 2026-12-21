"""Icon, banner (850 px wide) and gallery images for the pack's CurseForge page.

    python tools/media.py <work> <base_icon>

<work> holds maps_deDE (WoWMapExtract output), up_out / un_out (upscaled full and
unexplored German maps) and en_out (upscaled English 1429 and 1453).
<base_icon> is the icon.png of AzerothHDMap_HD_frFR: its flag and plaque text are replaced.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, BASE = sys.argv[1], sys.argv[2]
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(R, "screenshots")
os.makedirs(OUT, exist_ok=True)
FB, FR = "C:/Windows/Fonts/BOOKOSB.TTF", "C:/Windows/Fonts/BOOKOS.TTF"
GOLD, WHITE, GREY = (250, 226, 160), (255, 255, 255), (215, 208, 195)
GAP = (24, 30, 48)


def art(i, folder="up_out"):
    return Image.open(f"{W}/{folder}/{i}.png").convert("RGB").crop((0, 0, 4008, 2672))


def text(im, xy, s, size, fill, font=FB, anchor="la", off=2):
    d, f = ImageDraw.Draw(im), ImageFont.truetype(font, size)
    if off:
        d.text((xy[0] + off, xy[1] + off), s, font=f, fill=(30, 18, 8), anchor=anchor, stroke_width=off)
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def tag(im, s, size=30, at=14, bottom=False):
    f = ImageFont.truetype(FB, size)
    w = f.getlength(s)
    y = im.height - at - size * 1.8 if bottom else at
    ImageDraw.Draw(im).rectangle((at, y, at + w + size, y + size * 1.8), fill=(30, 34, 44))
    text(im, (at + size / 2, y + size * 0.9), s, size, GOLD, anchor="lm", off=1)
    return im


def side_by_side(a, b, name):
    o = Image.new("RGB", (a.width + b.width + 12, a.height), GAP)
    o.paste(a, (0, 0))
    o.paste(b, (a.width + 12, 0))
    o.save(os.path.join(OUT, name + ".jpg"), quality=90)


def make_icon():
    im = Image.open(BASE).convert("RGB")
    cx, cy, r, k = 889, 144, 85, 4                # the flag's disc, drawn 4x and scaled down
    n = 2 * r * k
    flag = Image.new("RGB", (n, n), (24, 22, 22))
    d = ImageDraw.Draw(flag)
    d.rectangle((0, n / 3, n, 2 * n / 3), fill=(214, 30, 34))
    d.rectangle((0, 2 * n / 3, n, n), fill=(250, 202, 40))
    m = Image.new("L", (n, n), 0)
    ImageDraw.Draw(m).ellipse((0, 0, n - 1, n - 1), fill=255)
    size = (2 * r, 2 * r)
    im.paste(flag.resize(size, Image.LANCZOS), (cx - r, cy - r), m.resize(size, Image.LANCZOS))
    d = ImageDraw.Draw(im)
    for y in range(872, 980):                     # clean plaque
        t = (y - 872) / 108
        d.line((206, y, 821, y), fill=(int(33 - 6 * t), int(67 - 9 * t), int(127 - 13 * t)))
    text(im, (514, 924), "HD DEUTSCH", 78, (247, 226, 160), anchor="mm", off=4)
    im.save(os.path.join(R, "icon.png"))
    return im


def make_banner(icon):
    bg = art(947).resize((1200, 800), Image.LANCZOS).crop((100, 200, 950, 480)).filter(ImageFilter.GaussianBlur(1.5))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (14, 14, 20)), 0.72)
    text(bg, (32, 50), "Azeroth HD Map", 42, GOLD)
    text(bg, (32, 110), "HD-Karten auf Deutsch", 31, WHITE)
    text(bg, (34, 163), "58 deutsche Karten des Spiels, 4x vergrößert.", 20, GREY, FR, off=0)
    text(bg, (34, 188), "Alle Teilgebiete, Kriegsnebel wie im Spiel.", 20, GREY, FR, off=0)
    ic = icon.resize((240, 240), Image.LANCZOS)
    m = Image.new("L", ic.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, 239, 239), 18, fill=255)
    bg.paste(ic, (590, 20), m)
    bg.save(os.path.join(OUT, "0_banner.jpg"), quality=92)


def versus(a, b, box, tags, name):
    size = (920, round(920 * (box[3] - box[1]) / (box[2] - box[0])))
    side_by_side(tag(a.crop(box).resize(size, Image.LANCZOS), tags[0]),
                 tag(b.crop(box).resize(size, Image.LANCZOS), tags[1]), name)


def original(i):
    im = Image.open(f"{W}/maps_deDE/{i}/layer1_full.png").convert("RGB").crop((0, 0, 1002, 668))
    return im.resize((4008, 2672), Image.BILINEAR)


make_banner(make_icon())
versus(original(1429), art(1429), (1240, 1480, 2160, 2000), ("Original", "HD"), "1_original_vs_hd_goldhain")
versus(original(1453), art(1453), (1620, 1000, 3120, 1870), ("Original", "HD"), "2_original_vs_hd_stormwind")
versus(art(1429, "en_out"), art(1429), (1380, 860, 3560, 2180), ("English", "Deutsch"), "3_englisch_vs_deutsch_wald-von-elwynn")
versus(art(1453, "en_out"), art(1453), (1500, 800, 3500, 2200), ("English", "Deutsch"), "4_englisch_vs_deutsch_stormwind")
versus(art(1429, "un_out"), art(1429), (0, 0, 4008, 2672), ("Kriegsnebel: unerforscht", "Erforscht"), "5_kriegsnebel")
MAPS = [(1429, "Wald von Elwynn", "wald-von-elwynn"), (1453, "Stormwind", "stormwind"),
        (1438, "Teldrassil", "teldrassil"), (1434, "Schlingendorntal", "schlingendorntal"),
        (1432, "Loch Modan", "loch-modan"), (1431, "Dämmerwald", "daemmerwald"),
        (2548, "Flusslande", "flusslande"), (2521, "Insel Zephras", "insel-zephras"),
        (1414, "Kalimdor", "kalimdor"), (947, "Azeroth", "azeroth")]
for n, (i, title, name) in enumerate(MAPS, 6):
    tag(art(i).resize((1920, 1280), Image.LANCZOS), title, 48, 28, bottom=i == 1431).save(os.path.join(OUT, f"{n}_{name}.jpg"), quality=88)
