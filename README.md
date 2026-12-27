# paper-diagram-de-ai · 论文流程图「去 AI 味」Skill

[English](README_EN.md) | 中文

> 导师说「这图 AI 味太重」，但又说不清哪里重？

一个通用的 **Agent Skill**：让 AI 助手用「红笔改图」法点评、重画论文里的流程图、框架图、模型结构图和方法示意图，
把「55 个框找不到重点」改成「一条主线看得清楚」。基于标准 `SKILL.md` 格式，
**Claude Code、Codex CLI、Gemini CLI、Antigravity** 等支持 Agent Skills 的工具都能直接用。

![before / after](examples/before.png)
![redrawn](examples/after.png)

*同一个方法，换了讲法（示例为本仓库原创，用 [build_examples.py](examples/build_examples.py) 生成）*

## 方法：眯眼 3 秒 + 四条改法

**先回答一个问题：这张图，最想让别人看懂哪一件事？**

| 步骤 | 口诀 | 照着做 |
|---|---|---|
| 诊断 | 眯眼看 3 秒 | 字都糊掉以后，只剩一堆色块，说明没有主次；还能看出从哪走到哪，图就立住了 |
| 1 | 能画的，别写进框 | 逐个框问一句：它长什么样？ |
| 2 | 公式，先找动词 | 先圈出公式里的动词，再动笔 |
| 3 | 一种颜色，一件事 | 每种颜色写个理由，写不出就删 |
| 4 | 别让公式露代码 | 公式一律用 LaTeX 排版，不用截图 |

**去 AI 味自查表**（交稿前对一遍）

- [ ] 眯眼 3 秒，主线还看得见
- [ ] 能画的框，都换成了图
- [ ] 公式里的动词，画出来了
- [ ] 每种颜色，都说得出理由
- [ ] 公式排过版，没露代码

![squint test](examples/squint-compare.png)
*眯眼测试：上面的原图只剩色块，下面重画后的图主线还在*

## 安装

把仓库克隆到你所用工具的 skills 目录，目录名保持 `paper-diagram-de-ai`：

```bash
# Claude Code（个人级；项目级用 .claude/skills/）
git clone https://github.com/lane-cv/paper-diagram-de-ai.git ~/.claude/skills/paper-diagram-de-ai

# Codex CLI
git clone https://github.com/lane-cv/paper-diagram-de-ai.git ~/.codex/skills/paper-diagram-de-ai

# Gemini CLI（个人级；项目级用 .gemini/skills/ 或 .agents/skills/）
git clone https://github.com/lane-cv/paper-diagram-de-ai.git ~/.gemini/skills/paper-diagram-de-ai

# Antigravity（全局；项目级用 .agents/skills/）
git clone https://github.com/lane-cv/paper-diagram-de-ai.git ~/.gemini/config/skills/paper-diagram-de-ai
```

其他支持 Agent Skills 标准的工具：放进它的 skills 目录即可。不支持 skill 的聊天工具（网页版 ChatGPT / Gemini 等）：
把 [SKILL.md](SKILL.md) 的正文当作提示词粘贴进去，同样有效（脚本部分需要自己在本地运行）。

辅助脚本依赖（可选）：

```bash
pip install -r scripts/requirements.txt   # Pillow；python-pptx 用于审计 .pptx
```

## 使用

装好后直接说需求，Agent 会根据描述自动调用；也可以点名（Claude Code `/paper-diagram-de-ai`，Codex `$paper-diagram-de-ai`）。

- 「帮我红笔阅卷这张框架图」+ 图片 → 逐条点评，给出自查表得分和最该先改的一条
- 「这张 PPT 里的模型图 AI 味太重，帮我改」+ `.pptx` / `.svg` → 先审计，再按四条修改
- 「根据我论文的方法部分，画一张不像 AI 画的方法框架图」→ 从零按规范绘制，产出可编辑的 PPT / SVG / TikZ

## 仓库结构

```
paper-diagram-de-ai/
├── SKILL.md                       # 主文件：流程、四条规则、自查表
├── references/
│   ├── visual-vocabulary.md       # 框 → 图、动词 → 图形 对照表（ML / 系统 / 数据 / 生物医学）
│   ├── style-guide.md             # 配色、字体、版式、可编辑性
│   └── review-template.md         # 红笔阅卷点评模板（中英）
├── scripts/
│   ├── squint_test.py             # 眯眼测试：模糊对比图
│   ├── diagram_audit.py           # 审计 SVG / PPTX：框内文字、颜色数、LaTeX 泄漏、长句
│   └── requirements.txt
└── examples/                      # 原创 before / after 示例与生成脚本
```

## 脚本

```bash
python3 scripts/squint_test.py figure.png --compare redrawn.png   # 生成 *_squint.png 并排对比
python3 scripts/diagram_audit.py figure.svg                       # 也支持 deck.pptx --slide 3
```

## License

[MIT](LICENSE)
