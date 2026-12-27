---
name: paper-diagram-de-ai
description: >-
  Critiques and redraws research-paper figures (flowcharts, model architecture and
  framework diagrams, method overviews, pipeline figures) so they stop looking
  AI-generated ("AI 味"). Applies a red-pen review method: a 3-second squint test,
  replacing text boxes with drawings, drawing the verbs in formulas, one color per
  meaning, and properly typeset math, then verifies with a 5-item checklist. Use when
  the user asks to draw, review, polish, simplify, or de-AI a scientific diagram
  (科研绘图, 论文流程图, 框架图, 模型结构图, 方法示意图, 去 AI 味), or says an advisor or
  reviewer finds a figure AI-looking, cluttered, or lacking focus.
license: MIT
---

# Paper Diagram De-AI · 红笔改图

Turn a box-heavy, "AI-flavored" paper figure into one with a single visible main path,
in any field and with any drawing tool.

> **Before touching anything, answer one question:** what is the ONE thing this figure must make
> the reader understand? 「这张图，最想让别人看懂哪一件事？」
> Guiding principle: *high information density, low information quantity* — the parts serve the whole.

All paths below are relative to this skill's directory. Reply in the user's language
(the Chinese mnemonics 「…」 are for Chinese-speaking users; translate them otherwise).

## What "AI flavor" actually is

| # | Symptom | Typical example |
|---|---|---|
| 1 | Things that could be **drawn** are **written in boxes** | A 12-layer network shown as `B1 → … → B12` labels |
| 2 | Formulas **stacked in a column**, reader must imagine the operation | Six equations piled in one panel |
| 3 | **Every block colored**, no color means anything | Six pastel fills used at random |
| 4 | **Code leaking** into math | Raw `Σ_{j∈V}`, `w_r`, `\alpha`, `$` in labels |

Other common tells: every element wrapped in a rounded box, boxes nested in boxes, gradients and drop
shadows, all boxes the same size, many crossing arrows, emoji / stock icons, full sentences inside the
figure, no left-to-right (or top-to-bottom) main path.

## Choose the mode from the input

- **Image only** (PNG / JPG / PDF page) → *Review mode*: steps 0–2 + checklist, output with
  [references/review-template.md](references/review-template.md). Offer a redraw plan.
- **Editable source** (SVG / PPTX / draw.io SVG export / TikZ / plotting code) → run the audit, then edit.
- **Only a description or paper text** → *Draw mode*: steps 0, 2, 3, 4 to build the figure from scratch.

## Workflow

### Step 0 — One sentence, one main path
1. Write the core message in one sentence (e.g. "freeze the early layers, fine-tune the last four,
   and pool tokens with learned attention").
2. Identify the **main path** (input → key transformations → output) as 3–6 stages. Everything else is a
   side branch: smaller, lighter, below or beside the main path.
3. Inventory the current figure: boxes, formulas, colors. For SVG/PPTX run
   `python3 scripts/diagram_audit.py <file>`.

### Step 1 — Squint for 3 seconds 「眯眼看 3 秒」 (diagnose)
Run `python3 scripts/squint_test.py <figure.png>` and **look at the generated `*_squint.png`**.
- Only colored blobs remain 「只剩一堆色块」 → no hierarchy; needs a redraw.
- You can still trace where things flow 「主线还看得见」 → structure is fine; fix locally.

### Step 2 — The four rules (go one by one; if the user wants a light touch, fix the most obvious one first)

**Rule 1 · Draw it, don't box it 「能画的，别写进框」**
Ask of every box: *what does it actually look like?* 「它长什么样？」
- Layers → a stack of actual slabs (frozen = gray, trained = accent color).
- Tensors / feature maps → cuboids labeled with symbol and shape; vectors / tokens → strips of cells.
- Inputs → real thumbnails (image, text tokens, signal, molecule, table rows).
- Keep text only for truly abstract concepts — **without a box**, grouped by position and whitespace
  (a faint dashed group outline at most).
- Lookup table: [references/visual-vocabulary.md](references/visual-vocabulary.md) (deep learning,
  systems, data pipelines, experiments, biology/medicine).

**Rule 2 · Find the verbs in each formula 「公式，先找动词」**
Circle the operations (project, subtract, weight, aggregate, normalize, mask, concatenate, gate…) and
draw the *action*, not the algebra.
- e.g. $r_\perp = r - (r^\top\hat g)\hat g,\ b=\hat g+\alpha\hat r_\perp$ is just two actions —
  "remove the projection" and "add back" → a vector diagram on a unit arc. *Two actions, read at a glance.*
- Keep at most one or two key equations, small, next to the drawing they annotate.
- Verb → drawing table: [references/visual-vocabulary.md](references/visual-vocabulary.md#verbs--drawings).

**Rule 3 · One color, one meaning 「一种颜色，一件事」**
Write a reason for every color; if you can't, delete it 「写不出就删」.
- At most **two semantic hue families + neutral gray** (e.g. cool = global / trained,
  warm = local / attention, gray = frozen / auxiliary).
- Same meaning → same color across the whole paper; lightness may encode order or magnitude.
- Palette and typography: [references/style-guide.md](references/style-guide.md).

**Rule 4 · No code in the math 「别让公式露代码」**
All math typeset (LaTeX, PowerPoint equation editor / IguanaTex, MathJax-rendered SVG, matplotlib
mathtext). Never show raw `_` `{}` `^` `\` `$`; italic variables, real subscripts, $\mathcal L$ for losses.
No screenshots of equations. Pure-text fallback: Unicode (`X₁₂`, `ℒ`), never `X_12`.

### Step 3 — Produce an editable figure
- Prefer **editable output** in the user's tool: PowerPoint/Keynote shapes (python-pptx if scripting),
  grouped SVG (`<g id="encoder">`…), TikZ, draw.io, Figma, matplotlib. Every element individually
  adjustable; never deliver a single flattened bitmap as the source.
- Layout: white background; main path on one horizontal line; side branches smaller and below; few,
  straight arrows; labels beside shapes, not boxed; tiny legend for colors and dashed (training-only) paths.
- Export a PNG for verification.

### Step 4 — Verify with the checklist 「去 AI 味自查表」

```
☐ Squint 3 s, the main path is still visible   眯眼 3 秒，主线还看得见   → scripts/squint_test.py, then look
☐ Every drawable box became a drawing         能画的框，都换成了图     → diagram_audit.py "text-in-box" ≈ 0
☐ The verbs in the formulas are drawn          公式里的动词，画出来了   → manual
☐ Every color has a stated reason              每种颜色，都说得出理由   → list "color = meaning" in reply/legend
☐ Math is typeset, no code showing             公式排过版，没露代码     → diagram_audit.py leakage = none
```

Any unchecked item → back to Step 2. Report the score (N/5) and the single highest-impact next fix.

## Scripts

Requires Python ≥ 3.8 and Pillow; python-pptx for `.pptx`; cairosvg (optional) to squint SVGs directly.
Install: `pip install -r scripts/requirements.txt`.

```bash
python3 scripts/squint_test.py figure.png [--compare redrawn.png] [-o out.png]   # blurred side-by-side
python3 scripts/diagram_audit.py figure.svg | deck.pptx [--slide N]               # boxes, colors, LaTeX leaks
```

If scripts cannot run, do the same checks by eye: shrink/blur the image mentally, count text-filled
boxes, count hue families, scan labels for `_ { } ^ \ $`.

## Pitfalls
- Letting the model "freestyle" the figure keeps the AI flavor even when layout improves. Decide the
  main path, the look of every element, and the meaning of every color **first**, in writing.
- De-boxing must not delete information — move it into shape, position, and color.
- Don't over-decorate the redraw (3D shading everywhere, icons for everything); restraint is the style.
- Original before/after samples: [examples/](examples/) (`before.svg`, `after.svg`, squint comparison).
