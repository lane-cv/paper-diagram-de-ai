# Review template · 红笔阅卷模板

Use this structure for review-only requests. Write in the user's language — Chinese version first,
English labels in brackets for other languages. Every point must name a concrete element in the figure.

```markdown
## 红笔阅卷 · 流程图篇 (Red-pen review)

**这张图最想让人看懂的一件事 (The one thing):** <one sentence; if it can't be read from the figure, say so — that is problem #1>

**眯眼 3 秒 (Squint test):** <只剩一堆色块 only blobs / 主线还看得见 main path visible> (blurred image: <path>)

### 1 能画的，别写进框 (Draw it, don't box it)
- × <concrete box, e.g. "12-layer encoder written as B1…B12">
- ✓ <fix, e.g. "draw 12 slabs: gray frozen, blue trained">
- 照着做 (Do this): 逐个框问一句「它长什么样？」 Ask of every box: what does it look like?

### 2 公式，先找动词 (Find the verbs)
- × <e.g. "six equations stacked in a column">
- ✓ <e.g. "only two actions — remove projection, add back — draw as vectors on a unit arc">
- 照着做: 先圈出公式里的动词，再动笔 Circle the verbs before drawing.

### 3 一种颜色，一件事 (One color, one meaning)
- × <e.g. "six fill colors, no meaning">
- ✓ <e.g. "cool = global, warm = parts, gray = frozen">
- 照着做: 每种颜色写个理由，写不出就删 Write a reason per color; no reason, delete it.

### 4 别让公式露代码 (No code in the math)
- × <e.g. "labels show Σ_{j∈V}, w_r">
- ✓ <e.g. "re-typeset the same formula in LaTeX">
- 照着做: 公式一律 LaTeX 排版，不用截图 Typeset all math; no screenshots.

### 去 AI 味自查表 (Checklist): N/5
- [ ] 眯眼 3 秒，主线还看得见 Squint 3 s, main path visible
- [ ] 能画的框，都换成了图 Drawable boxes became drawings
- [ ] 公式里的动词，画出来了 Formula verbs are drawn
- [ ] 每种颜色，都说得出理由 Every color has a reason
- [ ] 公式排过版，没露代码 Math typeset, no code

**最该先改的一条 (Fix first):** <the single highest-impact item and why>
```

Tone: direct and specific. Never write vague lines like "the overall layout is a bit messy".
Don't rewrite everything at once — the first fix should be the most visible one.
