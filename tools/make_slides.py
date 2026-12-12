"""Renders Rasa slideshows (1080x1920 PNGs) from a JSON spec.

usage: python3 make_slides.py spec.json out_dir
spec.json = {"set-name": {"slides": [ {kind, kicker?, big?, title?, body?, foot?, big_color?}, ... ]}, ...}
kind is "hook" (dark), "card" (cream), "photo" (full-bleed photo with the title over it: needs
"image") or "shot" (title above a phone screenshot of the app: needs "image"). "image" is a path
relative to the repo root, e.g. assets/app/kopi.png or assets/photos/2026-12-13/laksa.jpg. big_color "green" marks a saving. Add {"cta": true} to
append the standard Rasa call-to-action slide; its "foot" must list the sources.

Every number on a slide comes from a checked source (listed on each set's last slide).
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
import os
ROOT = Path(__file__).resolve().parent.parent

W, H = 1080, 1920
F = "/usr/share/fonts/opentype/inter/"
DARK, CREAM, INK, QUIET, RED, GREEN = "#151110", "#FFF9F2", "#1F1A17", "#7A6F66", "#E4572E", "#2E9E6B"


def font(name, size):
    return ImageFont.truetype(F + name, size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(" "), ""
        for w in words:
            test = (cur + " " + w).strip()
            if draw.textlength(test, font=fnt) <= width:
                cur = test
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def block(draw, text, fnt, fill, y, gap=1.18, x=96, width=W - 192):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * gap)
    return y


def footer(d, sub):
    d.text((96, H - 150), "rasa", font=font("InterDisplay-ExtraBold.otf", 46), fill=RED)
    d.text((96 + d.textlength("rasa ", font=font("InterDisplay-ExtraBold.otf", 46)), H - 140),
           "· calories for the food you actually eat", font=font("Inter-Medium.otf", 30), fill=sub)


def photo_slide(image, title, kicker=None, body=None, **_):
    """Full-bleed photo, dark fade at the top, big white title over it. Slide 1 of most sets."""
    img = ImageOps.fit(Image.open(ROOT / image).convert("RGB"), (W, H))
    fade = Image.new("L", (1, H))
    for yy in range(H):
        t = max(0.0, 1 - yy / 1100)
        fade.putpixel((0, yy), int(215 * t))
    img = Image.composite(Image.new("RGB", (W, H), "#000000"), img, fade.resize((W, H)))
    d = ImageDraw.Draw(img)
    y = 230
    if kicker:
        y = block(d, kicker.upper(), font("Inter-Bold.otf", 40), "#FFB59E", y) + 24
    y = block(d, title, font("InterDisplay-Black.otf", 118), "#FFFFFF", y, gap=1.08) + 30
    if body:
        block(d, body, font("Inter-SemiBold.otf", 52), "#F2ECE6", y, gap=1.3)
    return img


def shot_slide(image, title, kicker=None, foot=None, **_):
    """Title on dark, then a phone screenshot of the app with rounded corners and a soft shadow."""
    img = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(img)
    y = 150
    if kicker:
        y = block(d, kicker.upper(), font("Inter-Bold.otf", 40), RED, y) + 20
    y = block(d, title, font("InterDisplay-ExtraBold.otf", 84), "#FFFFFF", y, gap=1.1) + 40
    sh = Image.open(ROOT / image).convert("RGB")
    bottom = H - 230
    pw = 760
    ph = int(sh.height * pw / sh.width)
    sh = sh.resize((pw, ph), Image.LANCZOS)
    avail = bottom - y
    if ph > avail:  # crop the bottom of the phone screen, keep the top (dish + calories + chips)
        sh = sh.crop((0, 0, pw, avail)); ph = avail
    x = (W - pw) // 2
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw - 1, ph - 1), 44, fill=255)
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).rounded_rectangle((x, y + 14, x + pw, y + ph + 14), 44, fill=160)
    shadow = shadow.filter(ImageFilter.GaussianBlur(24))
    img = Image.composite(Image.new("RGB", (W, H), "#000000"), img, shadow)
    img.paste(sh, (x, y), mask)
    d = ImageDraw.Draw(img)
    if foot:
        d.text((96, H - 200), foot, font=font("Inter-Regular.otf", 28), fill="#CFC6BD")
    footer(d, "#CFC6BD")
    return img


def slide(kind, kicker=None, big=None, title=None, body=None, foot=None, big_color=None, cta=None, image=None):
    """kind: 'hook' (dark), 'card' (cream), 'photo' or 'shot'."""
    if kind == "photo":
        return photo_slide(image, title, kicker, body)
    if kind == "shot":
        return shot_slide(image, title, kicker, foot)
    bg = DARK if kind == "hook" else CREAM
    fg = "#FFFFFF" if kind == "hook" else INK
    sub = "#CFC6BD" if kind == "hook" else QUIET
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    y = 420 if kind == "hook" else 360
    if kicker:
        y = block(d, kicker.upper(), font("Inter-Bold.otf", 40), RED, y) + 24
    if big:
        y = block(d, big, font("InterDisplay-Black.otf", 230), big_color or RED, y, gap=1.0) + 30
    if title:
        size = 104 if kind == "hook" else 84
        y = block(d, title, font("InterDisplay-ExtraBold.otf", size), fg, y, gap=1.12) + 36
    if body:
        y = block(d, body, font("Inter-Medium.otf", 50), sub, y, gap=1.35)
    if foot:
        ff = font("Inter-Regular.otf", 30)
        n = len(wrap(d, foot, ff, W - 192))
        block(d, foot, ff, sub, H - 190 - n * int(30 * 1.35), gap=1.35)
    footer(d, sub)
    return img



CTA = dict(kind="hook", kicker="Rasa", title="Log it the way you ordered it.",
           body="Less rice. Kopi-O kosong. Super Greens instead of chow mein.\nEvery change counts.\n\nJoin the waitlist: link in bio")

if __name__ == "__main__":
    import json, sys
    spec = json.load(open(sys.argv[1]))
    out = Path(sys.argv[2])
    for name, s in spec.items():
        folder = out / name
        folder.mkdir(parents=True, exist_ok=True)
        for i, sl in enumerate(s["slides"], 1):
            if sl.get("cta"):
                sl = {**CTA, "foot": sl["foot"]}
            if sl.get("big_color") == "green":
                sl = {**sl, "big_color": GREEN}
            slide(**sl).save(folder / f"{i}.png")
    print("done", out)
