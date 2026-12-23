# ppt-studio

**Scene-first presentation skill for AI agents: pick the route before designing.**
**按场景选路线的 PPT 技能：先选对格式，再动手做。**

Most AI presentation tools commit to one output format. ppt-studio is a
routing skill: it teaches an agent to choose between three routes by
scene, then applies the same outline, typography, and verification
discipline whichever route is picked.

多数 AI 做 PPT 的工具只押一种输出格式。ppt-studio 是一个「选路线」的
技能：先按场景在三条路线里选对，再用同一套大纲、排版与验收纪律落地。

## Install / 安装

```bash
npx skills add Javwei666/ppt-studio-skill
```

Claude Code:

```text
/plugin marketplace add Javwei666/ppt-studio-skill
/plugin install ppt-studio@javwei666
```

Or manually copy `skills/ppt-studio/` into your agent's skills
directory (e.g. `~/.claude/skills/` or `~/.codex/skills/`).
也可以手动复制 `skills/ppt-studio/` 到你的 Agent 技能目录。

Companion repo: [agent-skills](https://github.com/Javwei666/agent-skills)
— five audited agent skills (skill safety vetting, curation, ops
review, compliant web data, UI/UX). 姊妹仓库 agent-skills。

## The three routes / 三条路线

| Scene 场景 | Route 路线 | Why 为什么 |
|---|---|---|
| Hand in a file, keep editing, match a template 交文件、反复改、套模板 | **Native editable PPTX** 原生可编辑 PPTX | Real text boxes, shapes, and charts — clickable and editable, never full-slide images 文字图表都是原生对象，能点进去改，不是图片页 |
| Project, screen-record, share a link 投屏讲、录屏、分享链接 | **Single-file HTML slides** 单文件 HTML 幻灯片 | Highest visual ceiling, works offline, no CDN phone-home 视觉上限最高，离线能开，不偷偷联网加载字体 |
| Fastest pretty first draft 赶一份好看的初稿 | **Gamma (confirmed first)** Gamma（先确认） | Minutes to a draft, but spends credits and sends content out — so the skill requires explicit user confirmation every time 出稿快，但耗额度且内容外发，所以每次都要用户先点头 |

## What the skill enforces / 技能强制的纪律

- **Outline first, one point per slide** — if a slide needs two
  points, it is two slides. 大纲先行，一页一个观点。
- **Chinese typography floor** — body ≥ ~18pt, titles ≥ 28pt,
  line height 1.3–1.5, shorten text before shrinking type.
  中文排版下限：正文不小于约 18pt，先删字再缩字号。
- **Data as native objects** — numbers the audience may question
  stay editable, with the source noted on the slide.
  数据用原生对象，注明来源，不把数字烤进图片。
- **Speaker notes on every content slide.** 每页带演讲备注。
- **Verify by rendering before claiming done** — open the file,
  check slide count and extractable text, render pages and eyeball
  overflow/overlap; name anything untested.
  渲染验收后才算完成，没验的要明说。
- **Safety boundaries** — no wholesale installs of third-party
  skills, no sending user documents to third-party generators
  without explicit confirmation, no API keys or paid tiers required.
  安全边界：不整包安装外部技能，文档外发先确认，不需要付费账号。

## Install / 安装使用

This repo is a single skill: `skills/ppt-studio/SKILL.md` (plus
`skills/ppt-studio/skill.yaml` metadata for catalogs that read it). Works with any agent that supports the
SKILL.md convention (Claude Code, Codex, Cursor, and similar).

本仓库就是一个技能：核心是 `skills/ppt-studio/SKILL.md`（另有同目录 `skill.yaml` 元数据）。
适用于支持 SKILL.md 约定的 Agent（Claude Code、Codex、Cursor 等）。

**Option A — clone into your skills directory:**

```bash
git clone https://github.com/Javwei666/ppt-studio-skill.git
# then copy skills/ppt-studio/ into your agent's skills directory, e.g.:
#   Claude Code: ~/.claude/skills/ppt-studio/SKILL.md
#   Codex:       ~/.codex/skills/ppt-studio/SKILL.md
```

**Option B — manual copy:** download `skills/ppt-studio/SKILL.md` and place it wherever
your agent loads skills from. No dependencies, no install scripts,
nothing to run.

**方式 B — 手动复制：** 下载 `skills/ppt-studio/SKILL.md` 放到你的 Agent 加载技能的
目录即可。零依赖、没有安装脚本、不用运行任何东西。

Then just ask, for example: “Make me an 8-slide weekly report deck,
hand-in file.” The skill routes it to editable PPTX; say “screen
talk” instead and it offers HTML style directions first.

之后直接说需求即可，例如「帮我做一份 8 页周报 PPT，交文件」会走
可编辑 PPTX 路线；说「投屏讲」则会先给 HTML 风格方向选。

## Example / 样例

`examples/make_deck.py` is a dependency-free Python script (standard
library only) that builds an 8-slide, 16:9, natively editable PPTX —
“AI 做 PPT，三条路线怎么选” — with cards, a bar chart drawn from
native shapes, a workflow diagram, and speaker notes on every slide.
It demonstrates the PPTX route's quality bar: real objects, no slide
images.

```bash
python3 examples/make_deck.py
# writes examples/ai-ppt-routes.pptx
```

Generated files are not committed to this repo; run the script to
produce the deck. 样例脚本零依赖（仅标准库），运行即生成 8 页可编辑
PPTX；生成物不入库。

## How this was made / 来源与致谢

This skill was written after a read-only audit (2026-12-22) of four
open-source presentation skills, absorbing their methods in our own
words. No third-party code, templates, or text are included. See
[docs/audit-summary.md](docs/audit-summary.md) for scores, licenses,
and what was kept vs. left out.

本技能是在只读审计四个开源 PPT 技能后、吸收其方法改写而成，不含
任何第三方代码、模板或原文。评分、许可证与取舍见
[docs/audit-summary.md](docs/audit-summary.md)。

- [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) (MIT) —
  native-object PPTX quality bar, delivery checks.
- [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides)
  (MIT) — style previews before building, zero-dependency HTML.
- [lewislulu/html-ppt-skill](https://github.com/lewislulu/html-ppt-skill)
  (MIT) — token-driven theming, layout taxonomy.
- [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill)
  (AGPL-3.0) — method inspiration only (editorial/Swiss HTML styles,
  presenter view); no code or templates copied, per its license.

## License / 许可证

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Javwei666.
