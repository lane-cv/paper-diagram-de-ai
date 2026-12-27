#!/usr/bin/env python3
"""Generate the original before/after example figures (examples/before.svg, examples/after.svg).

Toy method used for both: a text classifier with a frozen 12-layer Transformer encoder
(last 4 layers fine-tuned), attention pooling over token states, and an MLP classifier.

  before.svg  — deliberately "AI-flavored": boxes everywhere, 8 pastel colors, raw LaTeX.
  after.svg   — the same content redrawn with the four rules.

Run:  python3 examples/build_examples.py
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1200, 440
SERIF = "'Times New Roman', 'STIX Two Text', 'Latin Modern Roman', Times, serif"
SANS = "'Helvetica Neue', Arial, sans-serif"

BLUE, BLUE_D, BLUE_L = "#3D5A80", "#2C4361", "#98AFC7"
AMBER, AMBER_D, AMBER_L = "#D9A441", "#A8772A", "#F3DDB0"
GRAY_L, GRAY, GRAY_D, INK = "#D9D9D9", "#9A9A9A", "#6E6E6E", "#333333"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg_doc(body, defs=""):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">\n'
            '<defs>%s</defs>\n<rect x="0" y="0" width="%d" height="%d" fill="#FFFFFF"/>\n%s\n</svg>\n'
            % (W, H, W, H, defs, W, H, body))


def marker(mid, color, size=7):
    return ('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="%d" markerHeight="%d" '
            'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>'
            % (mid, size, size, color))


def arrow(x1, y1, x2, y2, color=INK, mid="arr", width=1.4, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g"%s marker-end="url(#%s)"/>'
            % (x1, y1, x2, y2, color, width, d, mid))


def text(x, y, s, size=13, color=INK, anchor="start", family=SERIF, weight="normal", italic=False):
    return ('<text x="%g" y="%g" font-family="%s" font-size="%g" fill="%s" text-anchor="%s" '
            'font-weight="%s"%s>%s</text>'
            % (x, y, family, size, color, anchor, weight, ' font-style="italic"' if italic else "", esc(s)))


def math(x, y, segs, size=15, color=INK, anchor="start"):
    """Typeset simple math with tspans. segs: list of (text, kind), kind in i, r, si, sr
    (italic, roman, italic subscript, roman subscript)."""
    out, shift = [], 0
    for s, kind in segs:
        sub = kind.startswith("s")
        target = 4 if sub else 0
        dy = target - shift
        shift = target
        attrs = ' dy="%g"' % dy if dy else ""
        if kind in ("i", "si"):
            attrs += ' font-style="italic"'
        if sub:
            attrs += ' font-size="%g"' % (size * 0.68)
        out.append("<tspan%s>%s</tspan>" % (attrs, esc(s)))
    return ('<text x="%g" y="%g" font-family="%s" font-size="%g" fill="%s" text-anchor="%s">%s</text>'
            % (x, y, SERIF, size, color, anchor, "".join(out)))


# ------------------------------------------------------------------ BEFORE
def build_before():
    b = []

    def box(x, y, w, h, fill, lines, stroke="#7A8BA6", size=12):
        b.append('<rect x="%g" y="%g" width="%g" height="%g" rx="9" fill="%s" stroke="%s" stroke-width="1.2"/>'
                 % (x, y, w, h, fill, stroke))
        n = len(lines)
        for k, ln in enumerate(lines):
            ty = y + h / 2 + (k - (n - 1) / 2) * (size + 4) + size * 0.35
            b.append(text(x + w / 2, ty, ln, size=size, anchor="middle", family=SANS,
                          weight="bold" if k == 0 else "normal"))

    b.append('<rect x="8" y="8" width="1184" height="424" rx="16" fill="#F4F6FB" stroke="#C9D3E6"/>')
    b.append(text(600, 34, "Proposed Framework: Attention-Pooled Frozen Transformer Classifier",
                  size=15, anchor="middle", family=SANS, weight="bold"))
    box(28, 160, 130, 84, "#DBE8FF", ["Input Text", "x = (x_1, ..., x_N)"])
    box(182, 160, 128, 84, "#DFF5E1", ["Tokenizer", "WordPiece", "|V| = 30522"])
    box(334, 160, 136, 84, "#FFF4CC", ["Embedding Layer", "E \\in R^{N x 768}"])
    # encoder container
    b.append('<rect x="494" y="60" width="330" height="300" rx="12" fill="#EFE6FF" stroke="#9B87C9"/>')
    b.append(text(659, 84, "Transformer Encoder (12 layers)", size=13, anchor="middle", family=SANS, weight="bold"))
    b.append(text(512, 108, "Layers 1-8 (frozen)", size=11, family=SANS))
    for k, lab in enumerate(["L1", "L2", "...", "L7", "L8"]):
        if lab == "...":
            b.append(text(512 + k * 60 + 22, 140, "...", size=12, anchor="middle", family=SANS))
        else:
            box(512 + k * 60, 118, 46, 34, "#E2D9F7", [lab])
    b.append(text(512, 182, "Layers 9-12 (trainable)", size=11, family=SANS))
    for k, lab in enumerate(["L9", "L10", "L11", "L12"]):
        box(512 + k * 75, 192, 56, 34, "#D4C6F5", [lab])
    box(540, 268, 240, 62, "#E9E1FA", ["Hidden States", "H = {h_1, ..., h_N} \\in R^{N x 768}"], size=11)
    # pooling container
    b.append('<rect x="848" y="60" width="190" height="320" rx="12" fill="#FFE3EC" stroke="#D68AA6"/>')
    b.append(text(943, 84, "Attention Pooling", size=13, anchor="middle", family=SANS, weight="bold"))
    for k, ln in enumerate(["s_i = w^T h_i + b", "a_i = softmax(s_i)", "z = \\sum_{i=1}^{N} a_i h_i",
                            "z \\in R^{768}"]):
        box(864, 100 + k * 66, 158, 48, "#FFD0DE", [ln], size=12)
    box(1060, 100, 116, 74, "#FFE8D6", ["Classifier", "MLP + Softmax"])
    box(1060, 196, 116, 60, "#DDF5F5", ["Output", "y_hat = p(y|x)"])
    box(1060, 278, 116, 64, "#FDE2E2", ["Loss", "L_{CE}(y, \\hat{y})"])
    for x1, x2, y in [(158, 182, 202), (310, 334, 202), (470, 494, 202), (824, 848, 202)]:
        b.append(arrow(x1, y, x2, y, color="#5A6B88"))
    b.append(arrow(1038, 137, 1060, 137, color="#5A6B88"))
    b.append(arrow(1118, 174, 1118, 196, color="#5A6B88"))
    b.append(arrow(1118, 256, 1118, 278, color="#5A6B88"))
    b.append(text(600, 404, "The encoder extracts contextual token representations, and the attention pooling "
                  "module aggregates them into a sentence embedding for classification.",
                  size=11, anchor="middle", family=SANS, color="#55607A"))
    return svg_doc("\n".join(b), marker("arr", "#5A6B88"))


# ------------------------------------------------------------------ AFTER
def build_after():
    b = []
    rows = [120, 150, 180, 210, 240]           # token / hidden-state rows (top y)
    words = ["the", "movie", "was", "surprisingly", "good"]
    attn = [0.04, 0.14, 0.05, 0.47, 0.30]       # attention weights (sum = 1)
    mid_y = 188

    # module titles
    for x, s in [(30, "Input tokens"), (180, "Encoder"), (488, "Token states  &  weights"),
                 (690, "Pooled"), (780, "Classifier"), (900, "Prediction")]:
        b.append(text(x, 44, s, size=14, weight="bold"))

    # 1) tokens: real words + cells
    for y, wd in zip(rows, words):
        b.append(text(96, y + 12, wd, size=13, anchor="end", italic=True, color=INK))
        b.append('<rect x="102" y="%d" width="16" height="16" fill="#EDEDED" stroke="%s"/>' % (y, GRAY))
    b.append(arrow(128, mid_y, 168, mid_y))

    # 2) encoder: 12 slabs, gray frozen / blue fine-tuned
    for i in range(12):
        x = 180 + i * 22
        trained = i >= 8
        fill, stroke = (BLUE, BLUE_D) if trained else (GRAY_L, GRAY)
        b.append('<polygon points="%g,120 %g,105 %g,265 %g,280" fill="%s" stroke="%s" stroke-width="1"/>'
                 % (x, x + 12, x + 12, x, fill, stroke))
        b.append(text(x + 6, 298, str(i + 1), size=10, anchor="middle", color=BLUE if trained else GRAY_D))
    b.append('<path d="M180,92 v-5 h166 v5" fill="none" stroke="%s"/>' % GRAY)
    b.append(text(263, 80, "layers 1–8 · frozen", size=12, anchor="middle", color=GRAY_D))
    b.append('<path d="M356,92 v-5 h78 v5" fill="none" stroke="%s"/>' % BLUE)
    b.append(text(395, 80, "9–12 · tuned", size=12, anchor="middle", color=BLUE))
    b.append(arrow(446, mid_y, 482, mid_y))

    # 3) token states h_i (strips) + attention weights a_i (amber bars)
    b.append(math(490, 108, [("h", "i"), ("i", "si")], size=15))
    b.append(math(572, 108, [("a", "i"), ("i", "si")], size=15, color=AMBER_D))
    for y, a in zip(rows, attn):
        for c in range(6):
            b.append('<rect x="%d" y="%d" width="11" height="16" fill="#EDEDED" stroke="%s" stroke-width="0.8"/>'
                     % (490 + c * 11, y, GRAY))
        b.append('<rect x="572" y="%d" width="%g" height="9" fill="%s"/>' % (y + 4, max(2, a * 100), AMBER))
        # weighted connection to the pooled vector; width ∝ a_i
        b.append('<path d="M630,%g C660,%g 670,%g 700,%g" fill="none" stroke="%s" stroke-width="%g" '
                 'stroke-opacity="0.9"/>' % (y + 8, y + 8, mid_y, mid_y, AMBER, 0.8 + 9 * a))

    # 4) pooled vector z
    for c in range(6):
        b.append('<rect x="702" y="%d" width="16" height="16" fill="%s" stroke="%s" stroke-width="0.8"/>'
                 % (140 + c * 16, AMBER_L, AMBER_D))
    b.append(math(710, 258, [("z", "i")], size=16, anchor="middle"))
    b.append(math(640, 300, [("z", "i"), (" = Σ", "r"), ("i", "si"), (" a", "i"), ("i", "si"),
                             (" h", "i"), ("i", "si")], size=15))
    b.append(arrow(726, mid_y, 772, mid_y))

    # 5) classifier: MLP as trapezoid (trained -> blue)
    b.append('<polygon points="782,146 836,168 836,208 782,230" fill="%s" stroke="%s"/>' % (BLUE, BLUE_D))
    b.append(text(809, 252, "MLP", size=12, anchor="middle", color=BLUE))
    b.append(arrow(842, mid_y, 892, mid_y))

    # 6) prediction as probability bars
    for k, (lab, p) in enumerate([("positive", 0.91), ("negative", 0.09)]):
        y = 162 + k * 34
        b.append('<rect x="902" y="%d" width="%g" height="16" fill="%s"/>' % (y, p * 150, GRAY_D))
        b.append(text(902 + p * 150 + 8, y + 13, "%s  %.2f" % (lab, p), size=13, color=INK))

    # 7) loss + training-only gradient path (dashed)
    b.append(math(1100, 300, [("ℒ", "r"), ("CE", "sr")], size=20, anchor="middle"))
    b.append(arrow(980, 222, 1088, 284, color=GRAY_D, mid="arrg", width=1.1, dash="4 3"))
    b.append('<path d="M1100,312 V352 H395 V314" fill="none" stroke="%s" stroke-width="1.1" '
             'stroke-dasharray="4 3" marker-end="url(#arrg)"/>' % GRAY_D)
    b.append('<path d="M809,352 V266" fill="none" stroke="%s" stroke-width="1.1" stroke-dasharray="4 3" '
             'marker-end="url(#arrg)"/>' % GRAY_D)
    b.append('<path d="M572,352 V262" fill="none" stroke="%s" stroke-width="1.1" stroke-dasharray="4 3" '
             'marker-end="url(#arrg)"/>' % GRAY_D)
    b.append(text(748, 370, "gradient flow: tuned layers, attention scorer, MLP", size=12,
                  anchor="middle", color=GRAY_D))

    # 8) legend
    lx, ly = 30, 412
    items = [(GRAY_L, GRAY, "frozen"), (BLUE, BLUE_D, "fine-tuned"), (AMBER, AMBER_D, "attention weight")]
    for fill, stroke, lab in items:
        b.append('<rect x="%d" y="%d" width="12" height="12" fill="%s" stroke="%s"/>' % (lx, ly - 10, fill, stroke))
        b.append(text(lx + 18, ly, lab, size=12, color=GRAY_D))
        lx += 30 + len(lab) * 7
    b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-dasharray="4 3"/>'
             % (lx, ly - 4, lx + 24, ly - 4, GRAY_D))
    b.append(text(lx + 30, ly, "training only", size=12, color=GRAY_D))

    defs = marker("arr", INK) + marker("arrg", GRAY_D)
    return svg_doc("\n".join(b), defs)


if __name__ == "__main__":
    for name, fn in (("before.svg", build_before), ("after.svg", build_after)):
        path = os.path.join(HERE, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(fn())
        print("wrote", path)
