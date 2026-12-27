# Style guide · 风格规范

A restrained publication style. Treat values as defaults — adapt to the venue or the user's existing figures,
but keep the *rules*.

## Color: two semantic hue families + neutral gray

| Role | Suggested values | Use for |
|---|---|---|
| Cool accent | `#3D5A80` slate blue, light `#98AFC7` | e.g. global branch / trained parameters / main path |
| Warm accent | `#B5523B` terracotta → `#D9A441` amber (ordered ramp) | e.g. local parts / attention / the paper's novelty |
| Neutral gray | `#BFBFBF`, `#8C8C8C`, text `#333333` | frozen modules, axes, guides, secondary labels |
| Background | `#FFFFFF` | no fill panels; group with faint dashed `#E5E5E5` if needed |

Rules
- Every color has a sentence: "blue = parameters that are trained". No sentence → delete the color.
- No gradient panels, drop shadows, glows, or colored stroke + colored fill combos.
- Lightness within one hue may encode order or magnitude; hue encodes *category* only.
- Keep the mapping consistent across every figure in the paper.
- Check color-blind safety: blue vs orange/terracotta is safe; avoid red vs green as the only distinction.
- Red-pen color (`#C4321E`) is for **review annotations only**, never in the delivered figure.

## Typography
- Serif for math and labels (Times / STIX Two / Latin Modern), matching the paper body font.
- Variables italic, vectors per paper convention (bold or hat), losses $\mathcal L$.
- At most three text levels: module title (small bold) > symbol labels > gray notes.
- Font size in the final figure ≥ the paper's caption size after scaling to column width.

## Layout
- One main path on a single horizontal (or vertical) line, read left → right.
- Side branches (auxiliary inputs, losses, training-only paths) smaller, below or beside; training-only dashed.
- No nested boxes; separate modules with whitespace; module titles sit above their drawing.
- Thin arrows, small heads, straight or orthogonal routing, no crossings.
- Labels beside shapes, unboxed. One tiny legend line for colors and dashed paths.
- Leave whitespace; align elements on a grid; equal spacing between main-path stages.

## Editability
- PowerPoint/Keynote: each slab, cuboid, strip, arrow is its own shape; group per module.
- SVG: `<g id="encoder">`, `<g id="pooling">`…; keep text as `<text>`; math as rendered paths.
- TikZ / matplotlib: parameterize sizes and colors at the top so the whole figure restyles at once.
- Math via LaTeX rendering (IguanaTex, equation editor, MathJax SVG), never screenshots.
