"""Preview a post the way the feeds will crop it, before it is scheduled.

usage: python3 studio/tools/feed_preview.py out.png slide1.jpg slide2.jpg ...

Draws, side by side:
  - Facebook multi-photo post (desktop feed): 2 photos side by side, 3 photos = 1 big left + 2 right,
    4+ photos = 1 big left + 3 right (Facebook shows the first 4, with "+N" on the last).
    Every tile is a centre crop of the 1080x1350 slide (2:3 tiles crop ~90 px off each side,
    the small square tiles in the 4-photo layout crop ~135 px off the top and bottom).
  - Instagram profile grid (3:4 tile, crops ~34 px off each side of the cover).
Red lines on the slides mark the safe zone (100 px in from the left and right edges).
Anything cut in the mockup will be cut in people's feeds. Open the PNG and look before scheduling.
"""
import sys
from PIL import Image, ImageDraw

SAFE_X = 100
W = 1000  # mockup width of the Facebook post area


def crop_to(im, ratio):
    """Centre crop im to width/height = ratio."""
    w, h = im.size
    if w / h > ratio:
        nw = round(h * ratio)
        x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    nh = round(w / ratio)
    y = (h - nh) // 2
    return im.crop((0, y, w, y + nh))


def tile(im, w, h):
    return crop_to(im, w / h).resize((w, h), Image.LANCZOS)


def facebook(ims):
    g = 6
    n = len(ims)
    if n == 1:
        h = round(W * ims[0].height / ims[0].width)
        out = Image.new("RGB", (W, h), "white")
        out.paste(ims[0].resize((W, h), Image.LANCZOS), (0, 0))
        return out
    if n == 2:
        tw = (W - g) // 2
        th = round(tw * 1.5)
        out = Image.new("RGB", (W, th), "white")
        out.paste(tile(ims[0], tw, th), (0, 0))
        out.paste(tile(ims[1], tw, th), (tw + g, 0))
        return out
    if n == 3:
        lw = round((W - g) * 2 / 3)
        H = round(lw * 1.5)
        rw, rh = W - lw - g, (H - g) // 2
        out = Image.new("RGB", (W, H), "white")
        out.paste(tile(ims[0], lw, H), (0, 0))
        out.paste(tile(ims[1], rw, rh), (lw + g, 0))
        out.paste(tile(ims[2], rw, rh), (lw + g, rh + g))
        return out
    lw = round((W - g) * 2 / 3)
    H = round(lw * 1.5)
    rw, rh = W - lw - g, (H - 2 * g) // 3
    out = Image.new("RGB", (W, H), "white")
    out.paste(tile(ims[0], lw, H), (0, 0))
    for i in range(3):
        out.paste(tile(ims[i + 1], rw, rh), (lw + g, i * (rh + g)))
    if n > 4:
        d = ImageDraw.Draw(out, "RGBA")
        d.rectangle((lw + g, 2 * (rh + g), W, H), fill=(0, 0, 0, 120))
        d.text((lw + g + rw // 2 - 20, 2 * (rh + g) + rh // 2 - 10), f"+{n - 4}", fill="white")
    return out


def instagram_grid(cover):
    t = tile(cover, 300, 400)
    out = Image.new("RGB", (300, 400), "white")
    out.paste(t, (0, 0))
    return out


def safe_lines(im):
    im = im.copy()
    d = ImageDraw.Draw(im)
    for x in (SAFE_X, im.width - SAFE_X):
        d.line((x, 0, x, im.height), fill=(255, 0, 0), width=3)
    return im


def main():
    out, *files = sys.argv[1:]
    ims = [Image.open(f).convert("RGB") for f in files]
    fb = facebook(ims)
    ig = instagram_grid(ims[0])
    strip_h = 300
    strip = [safe_lines(i).resize((round(strip_h * i.width / i.height), strip_h), Image.LANCZOS) for i in ims]
    sw = sum(s.width for s in strip) + 10 * (len(strip) - 1)
    Wt = max(fb.width + 40 + ig.width, sw)
    sheet = Image.new("RGB", (Wt + 40, 40 + max(fb.height, ig.height) + 40 + strip_h + 40), (235, 235, 235))
    d = ImageDraw.Draw(sheet)
    d.text((20, 10), "Facebook feed (multi-photo)", fill="black")
    sheet.paste(fb, (20, 30))
    d.text((fb.width + 60, 10), "Instagram profile grid", fill="black")
    sheet.paste(ig, (fb.width + 60, 30))
    y = 40 + max(fb.height, ig.height) + 20
    d.text((20, y - 15), "Full slides (red = 100 px safe zone)", fill="black")
    x = 20
    for s in strip:
        sheet.paste(s, (x, y))
        x += s.width + 10
    sheet.save(out)
    print(out)


if __name__ == "__main__":
    main()
