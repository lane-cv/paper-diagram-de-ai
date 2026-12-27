# Visual vocabulary · 图形词汇表

Two lookup tables: **box → drawing** (Rule 1, 「它长什么样？」) and **verb → drawing**
(Rule 2, 「先圈出公式里的动词」). Pick the closest row; invent by analogy when nothing fits.
Principle: draw the *thing* or the *action*, keep labels short and outside shapes.

## Boxes → drawings

### Deep learning / ML

| Written in a box | Draw instead | Notes |
|---|---|---|
| `Encoder (12 blocks)`, `B1…B12` | Stack of N thin skewed slabs, numbered | Frozen = gray, trained = accent; brace above: `Layers 1–8 frozen` |
| Feature map `C×H×W` | Cuboid with three shaded faces | Volume roughly ∝ size; italic symbol + small shape text beside |
| Vector / embedding / token `∈ ℝᵈ` | Thin strip of cells | Length ∝ dimension; concat = strips joined; add = strips stacked |
| Sequence of tokens | Row of small cells with the actual words / sub-words under them | Real example tokens beat `x₁ … x_N` |
| `Input image`, `Patch embedding` | Real thumbnail, optionally with patch grid overlaid | Grid matches the real patch grid |
| Segmentation / masks / parts | Real mask thumbnails or per-part crops | Order parts; shade within one hue family |
| Attention / weights | Heatmap, or connections whose width/opacity ∝ weight | |
| `Pooling`, `GAP` | Cuboid shrinking into a vector (trapezoid transition) | |
| `MLP`, `FC` | Narrow trapezoid or 2–3 columns of dots with connections | |
| `BN`, `LN`, `ReLU`, `Dropout` | Small label on the arrow | Operations on an edge, not nodes |
| `Loss` | Italic $\mathcal L_\ast$ at the end + dashed arrow back | Mark training-only paths dashed |
| `Frozen`, `stop-gradient` | Gray + dashed outline or small lock / snowflake | One legend entry |
| Retrieval / matching | Query thumbnail + ranked gallery thumbnails | Correct match outlined in accent |
| Graph / GNN | Actual nodes and edges, message arrows on a few edges | |
| Diffusion / iterative refinement | Strip of the same sample at several noise levels | |
| RL agent–environment | Agent glyph, environment thumbnail, arrows for action / state / reward | |

### Systems / software architecture

| Written in a box | Draw instead |
|---|---|
| `Database` | Cylinder |
| `Queue`, `Buffer` | Row of slots, some filled |
| `Cache` | Small cylinder or table next to the consumer |
| `Cluster`, `Workers ×8` | Several small identical server glyphs (stacked cards) |
| `Client`, `User` | Device glyph (phone / laptop) |
| `API`, `RPC` | Labeled arrow, not a box |
| `Shard`, `Partition` | One shape cut into slices |

### Data pipelines / analysis

| Written in a box | Draw instead |
|---|---|
| `Raw data` | Tiny table with real-looking rows / columns |
| `Filter`, `Clean` | Rows dropping out (grayed / struck through) between two tables |
| `Join`, `Merge` | Two tables converging into one wider table |
| `Aggregate`, `Group by` | Many rows collapsing into a few bars |
| `Split train/val/test` | One bar divided into proportional segments |
| `Statistical test` | Two small distributions with the compared statistic marked |

### Experiments / biology / medicine

| Written in a box | Draw instead |
|---|---|
| `Sample collection` | Simple tube / organism / patient silhouette |
| `Sequencing` | Read fragments aligned under a reference strip |
| `Cell culture`, `Treatment` | Dish glyph, color change for treated |
| `Imaging` | Real micrograph / scan thumbnail |
| `Cohort selection` | Funnel or flow with counts (n = …) on the edges |
| `Time course` | Horizontal timeline with marked sampling points |

## Verbs → drawings

| Verb (operation) | Typical formula | Drawing |
|---|---|---|
| Project / orthogonalize | $r_\perp=r-(r^\top\hat g)\hat g$ | Vectors on a unit arc: original, dashed projection, perpendicular part, right-angle mark |
| Add / residual | $b=\hat g+\alpha\hat r_\perp$ | Head-to-tail vectors (parallelogram), or stacked strips |
| Weighted sum / aggregate | $z=\sum_i a_i h_i$ | Many strips converging into one; line width ∝ $a_i$ |
| Softmax / normalized weights | $a_i=\exp(s_i)/\sum_j\exp(s_j)$ | Small bar chart whose bars sum to 1 |
| Mask / select | $\mathbb 1[\cdot]$ | Kept cells colored, dropped cells gray / crossed |
| Concatenate | $[a;b]$ | Two strips joined end to end, each keeping its color |
| Gate / modulate | $z\odot(1+m)$ | A side "valve" branch rejoining via a small ⊙ |
| Normalize (L2 / LN) | $x/\lVert x\rVert$ | Vector scaled onto the unit circle; LN as edge label |
| Similarity / distance | $\cos(q,k)$ | Angle arc between two vectors, or points + distance line in embedding space |
| Contrastive / triplet | $\mathcal L_{tri}$ | Positive pulled in (solid), negative pushed out (dashed) |
| Down / up-sample | stride, interpolate | Cuboid shrinking / growing with trapezoid transition |
| Iterate / recur | $h_{t+1}=f(h_t)$ | Same block repeated 3× with "…", or a loop arrow with $t$ |
| Sample / noise | $x_t=\sqrt{\bar\alpha_t}x_0+\dots$ | Sample thumbnails at increasing noise |
| Integrate / accumulate | $\int$, cumulative sum | Shaded area under a curve, or growing bar |

Rule of thumb: **draw the action, not the algebra**. Keep at most one or two formulas, small,
next to the drawing they explain.
