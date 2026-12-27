#!/usr/bin/env python3
"""Diagram audit for "AI-flavor" tells. Supports .svg (incl. draw.io / PowerPoint SVG exports) and .pptx.

Usage:
  python3 diagram_audit.py figure.svg | deck.pptx [--slide N]

Reports (mapped to the checklist):
  rule 1  text-in-box: rectangles that have a text label inside them (target ~0)
  rule 3  chromatic hue families among fills/strokes (target <= 2, plus gray)
  rule 4  raw LaTeX / code leaking into labels: _{ ^{ \\cmd $ x_y x^y
  extra   long sentence-like labels
The squint test and "formula verbs drawn" still need a human/visual check.
"""
import argparse
import colorsys
import re
import sys
import xml.etree.ElementTree as ET

LEAK_PATTERNS = [
    (re.compile(r"_\{"), "_{"),
    (re.compile(r"\^\{"), "^{"),
    (re.compile(r"\\[A-Za-z]+"), "\\command"),
    (re.compile(r"\$"), "$"),
    (re.compile(r"(?<![A-Za-z0-9])[A-Za-z]_[A-Za-z0-9]+"), "x_y underscore subscript"),
    (re.compile(r"(?<![A-Za-z0-9])[A-Za-z]\^[A-Za-z0-9]"), "x^y caret superscript"),
]
LONG_LABEL_WORDS = 8   # latin words of length >= 2
LONG_LABEL_CJK = 14    # CJK characters

NAMED = {"white": "#ffffff", "black": "#000000", "red": "#ff0000", "blue": "#0000ff",
         "green": "#008000", "gray": "#808080", "grey": "#808080", "yellow": "#ffff00",
         "orange": "#ffa500", "purple": "#800080", "pink": "#ffc0cb"}


# ---------------------------------------------------------------- colors
def parse_color(s):
    if not s:
        return None
    s = NAMED.get(s.strip().lower(), s.strip().lower())
    m = re.match(r"#([0-9a-f]{3}|[0-9a-f]{6})$", s)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.match(r"rgba?\(([^)]+)\)", s)
    if m:
        try:
            parts = [p.strip() for p in m.group(1).split(",")[:3]]
            return tuple(int(float(p.rstrip("%")) * (2.55 if p.endswith("%") else 1)) for p in parts)
        except ValueError:
            return None
    return None


def hue_family(rgb):
    """None for neutrals (gray/white/black), else a coarse hue bucket."""
    r, g, b = [c / 255.0 for c in rgb]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if s < 0.18 or l > 0.95 or l < 0.08:
        return None
    deg = h * 360
    for limit, name in [(15, "red"), (45, "orange"), (70, "yellow"), (160, "green"),
                        (200, "cyan"), (255, "blue"), (290, "purple"), (335, "pink"), (361, "red")]:
        if deg < limit:
            return name
    return "red"


def style_get(el, key):
    v = el.get(key)
    st = el.get("style")
    if st:
        for part in st.split(";"):
            if ":" in part:
                k, val = part.split(":", 1)
                if k.strip() == key:
                    v = val.strip()
    return v


# ---------------------------------------------------------------- text checks
def check_text(texts):
    leaks, longs = [], []
    for t in texts:
        t = " ".join(t.split())
        if not t:
            continue
        hits = [name for rx, name in LEAK_PATTERNS if rx.search(t)]
        if hits:
            leaks.append((t, hits))
        cjk = len(re.findall(r"[\u4e00-\u9fff]", t))
        words = len(re.findall(r"[A-Za-z]{2,}", t))
        if words >= LONG_LABEL_WORDS or cjk >= LONG_LABEL_CJK:
            longs.append(t)
    return leaks, longs


def report(stats):
    leaks, longs = check_text(stats["texts"])
    fam = {}
    for rgb in stats["colors"]:
        f = hue_family(rgb)
        if f:
            fam.setdefault(f, set()).add("#%02x%02x%02x" % rgb)
    tib = stats["text_in_box"]

    print("== Diagram audit ==")
    for line in stats.get("info", []):
        print(line)
    print("text labels: %d" % len([t for t in stats["texts"] if t.strip()]))
    print("text-in-box shapes: %d" % tib)
    print("chromatic hue families: %d -> %s" % (len(fam), "; ".join(
        "%s(%s)" % (k, " ".join(sorted(v)[:6])) for k, v in sorted(fam.items())) or "none"))

    print("\n-- Checklist hints --")
    if tib > 5:
        print("WARN [rule 1 能画的别写进框] %d labels sit inside boxes. Ask of each: what does it look like?" % tib)
    else:
        print("ok   [rule 1] text-in-box = %d" % tib)
    if len(fam) > 2:
        print("WARN [rule 3 一种颜色一件事] %d hue families; keep <= 2 semantic families + gray, "
              "state a reason for each." % len(fam))
    else:
        print("ok   [rule 3] %d hue families (state the meaning of each)" % len(fam))
    if leaks:
        print("WARN [rule 4 别让公式露代码] %d labels show raw code/LaTeX:" % len(leaks))
        for t, h in leaks[:20]:
            print("       %r  <- %s" % (t[:80], ", ".join(h)))
    else:
        print("ok   [rule 4] no raw LaTeX/code found in text labels")
    if longs:
        print("WARN [信息量 too much text] %d sentence-like labels (draw it or move to caption):" % len(longs))
        for t in longs[:10]:
            print("       %r" % t[:80])
    print("\nStill check manually: squint test (squint_test.py) and 'formula verbs are drawn'.")


# ---------------------------------------------------------------- SVG
def _num(v, default=0.0):
    if v is None:
        return default
    m = re.match(r"\s*(-?[\d.]+(?:e-?\d+)?)", str(v))
    return float(m.group(1)) if m else default


def _translate(el):
    """Return (dx, dy, ok). Only translate() is understood; other transforms -> ok=False."""
    t = el.get("transform")
    if not t:
        return 0.0, 0.0, True
    m = re.fullmatch(r"\s*translate\(\s*(-?[\d.]+)[ ,]*(-?[\d.]+)?\s*\)\s*", t)
    if m:
        return float(m.group(1)), float(m.group(2) or 0), True
    return 0.0, 0.0, False


def audit_svg(path):
    root = ET.parse(path).getroot()
    vb = root.get("viewBox")
    if vb:
        _, _, cw, ch = [float(x) for x in re.split(r"[ ,]+", vb.strip())]
    else:
        cw, ch = _num(root.get("width"), 1000), _num(root.get("height"), 1000)
    canvas = cw * ch

    rects, text_pts, texts, colors = [], [], [], []
    skipped = [0]

    def walk(el, ox, oy, ok):
        dx, dy, tok = _translate(el)
        ox, oy, ok = ox + dx, oy + dy, ok and tok
        tag = el.tag.split("}")[-1]
        for key in ("fill", "stroke"):
            c = parse_color(style_get(el, key))
            if c and tag in ("rect", "path", "circle", "ellipse", "polygon", "line", "polyline"):
                colors.append(c)
        if tag == "rect":
            x, y = _num(el.get("x")) + ox, _num(el.get("y")) + oy
            w, h = _num(el.get("width")), _num(el.get("height"))
            fill = style_get(el, "fill")
            filled_or_stroked = (fill not in ("none",)) or style_get(el, "stroke") not in (None, "none")
            if w > 6 and h > 6 and w * h < 0.5 * canvas and filled_or_stroked:
                if ok:
                    rects.append((x, y, w, h))
                else:
                    skipped[0] += 1
        if tag in ("text", "foreignObject"):
            s = "".join(el.itertext())
            texts.append(s)
            if s.strip() and ok:
                if tag == "text":
                    x = _num((el.get("x") or "0").split()[0]) + ox
                    y = _num((el.get("y") or "0").split()[0]) + oy
                    if el.get("text-anchor") is None and (style_get(el, "text-anchor") or "") == "":
                        x += 3  # point is the left edge; nudge inside
                    text_pts.append((x, y - 3))
                else:
                    text_pts.append((_num(el.get("x")) + ox + _num(el.get("width")) / 2,
                                     _num(el.get("y")) + oy + _num(el.get("height")) / 2))
            return  # don't descend into text children
        for child in el:
            walk(child, ox, oy, ok)

    walk(root, 0.0, 0.0, True)
    boxed = set()
    for (tx, ty) in text_pts:
        for i, (x, y, w, h) in enumerate(rects):
            if x <= tx <= x + w and y <= ty <= y + h:
                boxed.add(i)
    info = ["rect shapes (excl. background, tiny cells): %d" % len(rects)]
    if skipped[0]:
        info.append("note: %d rects under non-translate transforms were not position-checked" % skipped[0])
    report({"texts": texts, "colors": colors, "text_in_box": len(boxed), "info": info})


# ---------------------------------------------------------------- PPTX
def audit_pptx(path, slide_no):
    try:
        from pptx import Presentation
        from pptx.enum.shapes import MSO_SHAPE_TYPE, MSO_AUTO_SHAPE_TYPE
    except ImportError:
        sys.exit("python-pptx is required for .pptx: pip install python-pptx")
    prs = Presentation(path)
    slides = list(prs.slides)
    if slide_no:
        slides = [slides[slide_no - 1]]
    box_types = set()
    for name in ("RECTANGLE", "ROUNDED_RECTANGLE", "SNIP_1_RECTANGLE", "ROUND_1_RECTANGLE",
                 "FLOWCHART_PROCESS", "FLOWCHART_ALTERNATE_PROCESS"):
        if hasattr(MSO_AUTO_SHAPE_TYPE, name):
            box_types.add(getattr(MSO_AUTO_SHAPE_TYPE, name))
    st = {"texts": [], "colors": [], "text_in_box": 0, "total": 0}

    def walk(shapes):
        for sh in shapes:
            if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
                walk(sh.shapes)
                continue
            st["total"] += 1
            try:
                if sh.fill.type == 1:  # solid fill with explicit RGB
                    rgb = sh.fill.fore_color.rgb
                    st["colors"].append((rgb[0], rgb[1], rgb[2]))
            except Exception:
                pass
            has_text = getattr(sh, "has_text_frame", False) and sh.has_text_frame and sh.text_frame.text.strip()
            if has_text:
                st["texts"].append(sh.text_frame.text)
            try:
                if has_text and sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and sh.auto_shape_type in box_types:
                    st["text_in_box"] += 1
            except Exception:
                pass

    for s in slides:
        walk(s.shapes)
    st["info"] = ["editable components (ungrouped shapes): %d" % st["total"],
                  "note: theme colors are not resolved; OMML equations are not scanned (typeset = good)."]
    report(st)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--slide", type=int, help="pptx: 1-based slide number (default: all)")
    a = ap.parse_args()
    f = a.file.lower()
    if f.endswith(".svg"):
        audit_svg(a.file)
    elif f.endswith(".pptx"):
        audit_pptx(a.file, a.slide)
    else:
        sys.exit("Unsupported file type (use .svg or .pptx). For PNG/JPG use squint_test.py and review by eye.")


if __name__ == "__main__":
    main()
