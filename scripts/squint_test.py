#!/usr/bin/env python3
"""Squint test (眯眼 3 秒): blur a diagram so text dissolves and only structure remains.

Usage:
  python3 squint_test.py figure.png [--compare redrawn.png] [--strength 1.0] [-o out.png]

Input: PNG / JPG (SVG works if `cairosvg` is installed; otherwise export to PNG first).
Output: <name>_squint.png — original | blurred side by side; with --compare, a second row for
the redrawn figure. Look at the output and judge: can you still trace input -> output along one
main path, or are there only colored blobs?

Also prints a rough "structure contrast" (luminance std-dev after blur). It is only a hint —
higher usually means stronger dark/light hierarchy — the visual judgement is what counts.
"""
import argparse
import io
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageStat
except ImportError:
    sys.exit("Pillow is required: pip install pillow")

MAX_W = 1400


def load(path):
    if path.lower().endswith(".svg"):
        try:
            import cairosvg
        except ImportError:
            sys.exit("SVG input needs `pip install cairosvg`, or export the SVG to PNG first.")
        png = cairosvg.svg2png(url=path, output_width=MAX_W, background_color="white")
        img = Image.open(io.BytesIO(png))
    else:
        img = Image.open(path)
    if img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGBA")
        bg = Image.new("RGBA", img.size, "white")
        bg.alpha_composite(img)
        img = bg
    img = img.convert("RGB")
    if img.width > MAX_W:
        img = img.resize((MAX_W, int(img.height * MAX_W / img.width)), Image.LANCZOS)
    return img


def squint(img, strength):
    # Radius scales with width so typical label text (~1% of width tall) fully dissolves.
    radius = max(2.0, img.width / 90.0 * strength)
    small = img.resize((max(1, img.width // 4), max(1, img.height // 4)), Image.BILINEAR)
    blurred = small.filter(ImageFilter.GaussianBlur(radius / 4))
    return blurred.resize(img.size, Image.BILINEAR)


def contrast_score(blurred):
    return ImageStat.Stat(blurred.convert("L")).stddev[0]


def labeled(img, text):
    pad = 28
    out = Image.new("RGB", (img.width, img.height + pad), "white")
    out.paste(img, (0, pad))
    ImageDraw.Draw(out).text((8, 6), text, fill=(196, 50, 30))
    return out


def stack(images, horizontal):
    gap = 20
    if horizontal:
        size = (sum(i.width for i in images) + gap * (len(images) - 1), max(i.height for i in images))
    else:
        size = (max(i.width for i in images), sum(i.height for i in images) + gap * (len(images) - 1))
    out = Image.new("RGB", size, "white")
    off = 0
    for i in images:
        out.paste(i, (off, 0) if horizontal else (0, off))
        off += (i.width if horizontal else i.height) + gap
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image")
    ap.add_argument("--compare", help="redrawn version to compare against")
    ap.add_argument("--strength", type=float, default=1.0, help="blur multiplier (default 1.0)")
    ap.add_argument("-o", "--output")
    a = ap.parse_args()

    rows = []
    for label, path in (("original", a.image), ("redrawn", a.compare)):
        if not path:
            continue
        img = load(path)
        b = squint(img, a.strength)
        score = contrast_score(b)
        print("%-9s %s  structure-contrast=%.1f" % (label, path, score))
        rows.append(stack([labeled(img, label),
                           labeled(b, "%s - squint 3s (contrast %.1f)" % (label, score))], True))

    out = stack(rows, False) if len(rows) > 1 else rows[0]
    dest = a.output or os.path.splitext(a.image)[0] + "_squint.png"
    out.save(dest)
    print("saved:", dest)
    print("Now LOOK at the image: is one main path still traceable? "
          "If only colored blobs remain, the figure has no hierarchy.")


if __name__ == "__main__":
    main()
