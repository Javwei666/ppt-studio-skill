#!/usr/bin/env python3
"""《AI 做 PPT，三条路线怎么选》8 页演示稿。
Stdlib only: native editable OOXML shapes/text, no slide images.
Design: dark-tech + Swiss grid. Palette roles below."""
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent
W, H = 12192000, 6858000          # 16:9 EMU
IN = 914400
def e(v): return int(v * IN)

# palette
BG     = "0B1020"   # deep navy background
SURF   = "161E36"   # card surface
SURF2  = "1E2947"   # raised surface
LINE   = "2C3A5E"   # hairlines
INK    = "F2F4FA"   # primary text
MUTED  = "A7B2CC"   # secondary text
CYAN   = "38D6C4"   # accent 1 (route PPTX)
VIOLET = "8B7CFF"   # accent 2 (route HTML)
AMBER  = "FFB454"   # accent 3 (route Gamma / warnings)
RED    = "E4572E"   # swiss panel
PAPER  = "F4EFE6"   # magazine panel
DARKTX = "1A1A2E"
SANS   = "Noto Sans CJK SC"
SERIF  = "Noto Serif CJK SC"

class Slide:
    def __init__(self, notes):
        self.shapes = []
        self.notes = notes
        self._id = 1
    def _nid(self):
        self._id += 1
        return self._id
    def shape(self, x, y, w, h, fill=None, line=None, line_w=12700,
              geom="rect", adj=None):
        fill_xml = (f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>'
                    if fill else '<a:noFill/>')
        line_xml = (f'<a:ln w="{line_w}"><a:solidFill><a:srgbClr val="{line}"/>'
                    f'</a:solidFill></a:ln>' if line else '<a:ln><a:noFill/></a:ln>')
        av = f'<a:avLst><a:gd name="adj" fmla="val {adj}"/></a:avLst>' if adj else '<a:avLst/>'
        self.shapes.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{self._nid()}" name="s{self._id}"/>'
            f'<p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm>'
            f'<a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{geom}">{av}</a:prstGeom>{fill_xml}{line_xml}'
            f'</p:spPr></p:sp>')
        return self
    def text(self, x, y, w, h, paras, align="l", anchor="t",
             wrap="square", autofit=True):
        """paras: list of dicts {t,size,bold,color,font,align,space_before,line}"""
        ps = ""
        for p in paras:
            a = p.get("align", align)
            sb = p.get("space_before", 0)
            ln = p.get("line", 130)
            runs = p["runs"] if "runs" in p else [p]
            rxml = ""
            for r in runs:
                font = r.get("font", SANS)
                rxml += (
                    f'<a:r><a:rPr lang="zh-CN" sz="{int(r.get("size",18)*100)}" '
                    f'b="{1 if r.get("bold") else 0}">'
                    f'<a:solidFill><a:srgbClr val="{r.get("color",INK)}"/></a:solidFill>'
                    f'<a:latin typeface="{font}"/><a:ea typeface="{font}"/></a:rPr>'
                    f'<a:t>{escape(r["t"])}</a:t></a:r>')
            ps += (f'<a:p><a:pPr algn="{a}">'
                   f'<a:lnSpc><a:spcPct val="{ln*1000}"/></a:lnSpc>'
                   f'<a:spcBef><a:spcPts val="{int(sb*100)}"/></a:spcBef></a:pPr>'
                   f'{rxml}</a:p>')
        fit = '<a:normAutofit/>' if autofit else ''
        self.shapes.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{self._nid()}" name="t{self._id}"/>'
            f'<p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm>'
            f'<a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/>'
            f'<a:ln><a:noFill/></a:ln></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="{wrap}" anchor="{anchor}" '
            f'lIns="0" rIns="0" tIns="0" bIns="0">{fit}</a:bodyPr>'
            f'<a:lstStyle/>{ps}</p:txBody></p:sp>')
        return self
    def xml(self):
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
                'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
                '<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/>'
                '<p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/>'
                '<a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/>'
                '</a:xfrm></p:grpSpPr>' + "".join(self.shapes) +
                '</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>')

def P(t, size=18, bold=False, color=INK, **kw):
    d = {"t": t, "size": size, "bold": bold, "color": color}
    d.update(kw)
    return d

def base(idx, total, kicker, title, accent=CYAN):
    s = Slide("")
    s.shape(0, 0, 13.333, 7.5, fill=BG)
    # faint grid dots top-right
    for r in range(3):
        for c in range(8):
            s.shape(11.15 + c*0.24, 0.42 + r*0.24, 0.045, 0.045,
                    fill=LINE, geom="ellipse")
    s.shape(0.75, 0.62, 0.55, 0.07, fill=accent)
    s.text(0.75, 0.82, 10.5, 0.4, [P(kicker, 14, True, accent)])
    s.text(0.75, 1.18, 11.8, 1.05, [P(title, 36, True, INK, line=115)])
    s.shape(0.75, 7.02, 11.83, 0.016, fill=LINE)
    s.text(0.75, 7.12, 6.5, 0.3, [P("AI 做 PPT · 三条路线怎么选", 14, False, MUTED)])
    s.text(11.35, 7.12, 1.23, 0.3,
           [P(f"{idx} / {total}", 14, False, MUTED, align="r")])
    return s

def card(s, x, y, w, h, accent):
    s.shape(x, y, w, h, fill=SURF, line=LINE, geom="roundRect", adj=4500)
    s.shape(x, y, w, 0.09, fill=accent, geom="roundRect", adj=50000)

TOTAL = 8
slides = []

# ---------- 1 封面 ----------
s = Slide("开场：这份 PPT 本身就是用新建的 ppt-studio 技能做的，原生可编辑、带备注，今天用它讲清三条路线怎么选。")
s.shape(0, 0, 13.333, 7.5, fill=BG)
s.shape(0, 0, 0.16, 7.5, fill=CYAN)
for r in range(5):
    for c in range(10):
        s.shape(10.35 + c*0.26, 0.55 + r*0.26, 0.05, 0.05, fill=LINE, geom="ellipse")
# right visual: three route cards stacked, offset
for i, (label, sub, acc) in enumerate([
        ("路线一", "可编辑 PPTX", CYAN),
        ("路线二", "HTML 幻灯片", VIOLET),
        ("路线三", "Gamma 智能体", AMBER)]):
    x, y = 8.55 + i*0.42, 2.05 + i*1.28
    s.shape(x, y, 3.55, 1.08, fill=SURF, line=LINE, geom="roundRect", adj=9000)
    s.shape(x+0.22, y+0.24, 0.16, 0.6, fill=acc, geom="roundRect", adj=50000)
    s.text(x+0.6, y+0.16, 2.85, 0.85,
           [P(label, 14, True, acc), P(sub, 21, True, INK, space_before=2)])
s.text(0.95, 1.35, 7.6, 0.45, [P("P P T   S T U D I O   演 示 稿", 15, True, CYAN)])
s.text(0.95, 1.95, 7.7, 2.3,
       [P("AI 做 PPT", 60, True, INK, line=108),
        P("三条路线怎么选", 60, True, INK, line=108)])
s.shape(0.98, 4.62, 1.15, 0.08, fill=AMBER)
s.text(0.95, 4.92, 7.4, 0.9,
       [P("没有全能工具，只有对的场景", 23, False, MUTED)])
s.text(0.95, 6.45, 7.4, 0.45,
       [P("2026.12.22  ·  ppt-studio 制作  ·  原生可编辑 PPTX", 16, False, MUTED)])
slides.append(s)

# ---------- 2 一句话结论 ----------
s = base(2, TOTAL, "结 论 先 行", "没有全能工具，按场景选路线")
s.notes = "先给结论：选错格式比做得丑更麻烦。交文件、投屏讲、赶草稿是三件不同的事，对应三条路线。"
data = [
    ("交文件", "可编辑 PPTX", CYAN,
     ["周报、学术汇报、套模板", "文字图表都能点进去改", "代表：ppt-master 方法"]),
    ("投屏讲", "HTML 幻灯片", VIOLET,
     ["路演、录屏、分享链接", "视觉上限高、动画丰富", "代表：归藏 HTML 技能"]),
    ("赶草稿", "Gamma 等智能体", AMBER,
     ["分钟级出稿对齐思路", "要连账号、耗额度", "导出排版可能错位"]),
]
for i, (scene, route, acc, lines) in enumerate(data):
    x = 0.75 + i*4.06
    card(s, x, 2.55, 3.72, 3.85, acc)
    s.text(x+0.35, 2.95, 3.05, 0.5, [P(scene, 18, True, acc)])
    s.text(x+0.35, 3.42, 3.1, 0.75, [P(route, 27, True, INK, line=110)])
    s.shape(x+0.35, 4.32, 0.6, 0.05, fill=acc)
    s.text(x+0.35, 4.58, 3.08, 1.7,
           [P("· " + t, 18, False, MUTED, line=125, space_before=7) for t in lines])
slides.append(s)

# ---------- 3 路线一 ----------
s = base(3, TOTAL, "路 线 一 · 交 文 件", "可编辑 PPTX：交得出去，改得回来", CYAN)
s.notes = "路线一适合要交文件、反复修改、套学校或公司模板的场景。验收标准是文字图表都是原生对象，禁止整页图片冒充可编辑。"
rows = [
    ("原生对象", "文字、形状、图表都是原生对象，能点进去改"),
    ("套模板", "能对齐学校 / 公司模板，页眉页脚、配色一次定好"),
    ("可复用", "图表数据留得住，下周周报换数字不用重做"),
]
for i, (h, b) in enumerate(rows):
    y = 2.5 + i*1.12
    s.shape(0.75, y, 0.52, 0.52, fill=SURF2, line=CYAN, geom="ellipse")
    s.text(0.93, y, 0.3, 0.52, [P(str(i+1), 19, True, CYAN)], anchor="m", autofit=False)
    s.text(1.55, y-0.04, 6.4, 1.0,
           [P(h, 21, True, INK),
            P(b, 18, False, MUTED, space_before=3, line=122)])
# right: mock editable slide window
s.shape(8.15, 2.45, 4.45, 3.1, fill=SURF, line=LINE, geom="roundRect", adj=5000)
s.shape(8.15, 2.45, 4.45, 0.42, fill=SURF2, geom="roundRect", adj=12000)
for i, c in enumerate([RED, AMBER, CYAN]):
    s.shape(8.38+i*0.3, 2.59, 0.15, 0.15, fill=c, geom="ellipse")
s.text(9.45, 2.52, 3.0, 0.3, [P("report.pptx", 14, False, MUTED)])
s.text(8.5, 3.12, 3.8, 0.55, [P("本周进展", 24, True, INK)])
s.shape(8.5, 3.78, 3.3, 0.09, fill=LINE, geom="roundRect", adj=50000)
s.shape(8.5, 4.02, 2.7, 0.09, fill=LINE, geom="roundRect", adj=50000)
# mini native bar chart in mock
for i, (bh, acc) in enumerate([(0.42, CYAN), (0.68, VIOLET), (0.55, AMBER)]):
    s.shape(8.6+i*0.62, 5.18-bh, 0.4, bh, fill=acc, geom="roundRect", adj=12000)
s.shape(10.85, 4.55, 1.45, 0.62, fill=BG, line=CYAN, geom="roundRect", adj=16000)
s.text(11.08, 4.55, 1.3, 0.62, [P("可点选编辑", 14, True, CYAN)], anchor="m", autofit=False)
s.shape(0.75, 6.02, 11.83, 0.72, fill="2A2118", line=AMBER, geom="roundRect", adj=14000)
s.text(1.1, 6.02, 11.2, 0.72,
       [{"runs": [P("代价：", 18, True, AMBER),
                  P("慢一些，精细排版要逐页验收；ppt-master 本体太重，我们只吸收方法、不整包安装。",
                    18, False, INK)]}],
       anchor="m")
slides.append(s)

# ---------- 4 路线二 ----------
s = base(4, TOTAL, "路 线 二 · 投 屏 讲", "HTML 幻灯片：好看，但不是文件", VIOLET)
s.notes = "路线二视觉上限最高，两种代表风格：归藏的杂志风和瑞士网格。适合投屏、录屏、发链接；要交 .pptx 文件时不要走这条。"
# magazine panel
s.shape(0.75, 2.5, 5.72, 3.35, fill=PAPER, geom="roundRect", adj=3500)
s.text(1.15, 2.82, 4.9, 0.4, [P("编 辑 杂 志 风", 14, True, RED)])
s.text(1.15, 3.22, 4.95, 1.3,
       [P("把汇报做成", 34, True, DARKTX, font=SERIF, line=112),
        P("一本杂志", 34, True, DARKTX, font=SERIF, line=112)])
s.shape(1.17, 4.72, 0.85, 0.06, fill=RED)
s.text(1.15, 4.95, 4.9, 0.7,
       [P("衬线大标题 · 留白 · 图文叙事（归藏）", 18, False, "5A5548")])
# swiss panel
s.shape(6.86, 2.5, 5.72, 3.35, fill="FFFFFF", geom="roundRect", adj=3500)
s.shape(6.86, 2.5, 5.72, 0.16, fill=RED)
s.text(7.26, 2.95, 4.9, 0.4, [P("SWISS GRID 瑞士排版", 14, True, RED)])
s.text(7.26, 3.35, 4.95, 1.3,
       [P("网格即秩序", 34, True, "111111", line=112),
        P("左对齐 · 大字号", 34, True, "111111", line=112)])
for i in range(4):
    s.shape(7.26+i*1.28, 5.02, 1.05, 0.34,
            fill=RED if i == 0 else "111111")
s.text(7.26, 5.48, 4.9, 0.35, [P("frontend-slides：先选风格再生成", 18, False, "444444")])
s.shape(0.75, 6.08, 11.83, 0.66, fill=SURF, line=VIOLET, geom="roundRect", adj=15000)
s.text(1.1, 6.08, 11.2, 0.66,
       [{"runs": [P("共同点：", 18, True, VIOLET),
                  P("单文件 HTML、离线能开、键盘翻页、带演讲备注；交文件给老师 / 公司时不走这条。",
                    18, False, INK)]}],
       anchor="m")
slides.append(s)

# ---------- 5 路线三 ----------
s = base(5, TOTAL, "路 线 三 · 赶 草 稿", "Gamma 等智能体：快，但有账要算", AMBER)
s.notes = "路线三胜在速度，适合内部快速对齐。代价是连账号、耗额度、内容发到第三方，导出 PPTX 后排版可能错位，所以用之前先确认。"
s.shape(0.75, 2.5, 4.1, 3.3, fill=SURF, line=AMBER, geom="roundRect", adj=4500)
s.text(1.1, 2.85, 3.45, 1.5,
       [P("分钟级", 48, True, AMBER, line=105),
        P("一句话出完整初稿", 21, True, INK, space_before=6)])
s.text(1.1, 4.85, 3.45, 0.8,
       [P("先对齐思路，再谈精修", 18, False, MUTED, line=125)])
items = [
    ("额度有限", "免费点数用完就停"),
    ("导出错位", "转 PPTX 后排版可能变样"),
    ("内容外发", "素材发到第三方，先确认"),
    ("深度一般", "论证深度要自己把关"),
]
for i, (h, b) in enumerate(items):
    x = 5.25 + (i % 2)*3.85
    y = 2.5 + (i // 2)*1.72
    card(s, x, y, 3.62, 1.5, AMBER)
    s.text(x+0.3, y+0.22, 3.05, 1.15,
           [P(h, 20, True, INK),
            P(b, 18, False, MUTED, space_before=4, line=120)])
s.text(0.75, 6.18, 11.83, 0.55,
       [{"runs": [P("我们的规矩：", 19, True, AMBER),
                  P("用 Gamma 前先经用户确认，不擅自把内容发出去。",
                    19, False, INK)]}])
slides.append(s)

# ---------- 6 数据页 ----------
s = base(6, TOTAL, "审 计 数 据", "四个开源技能，我们审完打了分")
s.notes = "数据来自 2026-12-22 的只读审计：六个维度各 0-2 分，满分 12。归藏最高分但 AGPL 只能学方法；四家都没有静默外发，结论都是吸收方法、不整包安装。"
scores = [
    ("guizang-ppt-skill", "归藏 · HTML 杂志风", 10, VIOLET, "AGPL，只学方法"),
    ("ppt-master", "原生可编辑 PPTX", 9, CYAN, "本体太重，吸收方法"),
    ("html-ppt-skill", "HTML 主题系统", 9, CYAN, "只取分类思路"),
    ("frontend-slides", "先选风格再生成", 8, VIOLET, "不吸收部署脚本"),
]
x0, bw = 4.35, 5.9   # bar area; 12 分 = bw
for i, (name, sub, val, acc, note) in enumerate(scores):
    y = 2.62 + i*0.98
    s.text(0.75, y-0.06, 3.45, 0.85,
           [P(name, 19, True, INK), P(sub, 15, False, MUTED, space_before=2)])
    s.shape(x0, y+0.08, bw, 0.44, fill=SURF2, geom="roundRect", adj=50000)
    s.shape(x0, y+0.08, bw*val/12, 0.44, fill=acc, geom="roundRect", adj=50000)
    s.text(x0+bw*val/12+0.18, y+0.02, 1.1, 0.55,
           [{"runs": [P(str(val), 26, True, INK), P(" /12", 16, False, MUTED)]}])
    s.text(11.35, y+0.14, 1.9, 0.4, [P(note, 14, False, MUTED)])
# axis ticks
for v in (0, 4, 8, 12):
    tx = x0 + bw*v/12
    s.shape(tx, 6.52, 0.016, 0.14, fill=LINE)
    s.text(tx-0.3, 6.68, 0.6, 0.3, [P(str(v), 14, False, MUTED, align="c")])
s.text(0.75, 6.62, 3.4, 0.35, [P("来源：2026-12-22 只读审计", 14, False, MUTED)])
slides.append(s)

# ---------- 7 ppt-studio 流程 ----------
s = base(7, TOTAL, "我 们 的 解 法", "ppt-studio：先选路线，再动手")
s.notes = "新技能的流程：先说清场景，按场景选路线，制作时大纲先行一页一观点，最后渲染逐页验收，没验证不算做完。"
steps = [
    ("1 · 说场景", "交文件？\n投屏？赶草稿？", CYAN),
    ("2 · 选路线", "PPTX / HTML\nGamma 先确认", VIOLET),
    ("3 · 出大纲", "一页一个观点\n先对齐再设计", CYAN),
    ("4 · 制作", "统一配色\n中文排版下限", VIOLET),
    ("5 · 验收交付", "渲染逐页目检\n验证完才交付", AMBER),
]
for i, (h, b, acc) in enumerate(steps):
    x = 0.75 + i*2.44
    card(s, x, 2.75, 2.18, 2.5, acc)
    s.text(x+0.24, 3.05, 1.75, 0.55, [P(h, 19, True, acc)])
    s.text(x+0.24, 3.75, 1.92, 1.3,
           [P(t, 18, False, INK, line=128) for t in b.split("\n")])
    if i < 4:
        s.text(x+2.16, 3.78, 0.3, 0.5, [P("›", 26, True, MUTED, align="c")])
s.shape(0.75, 5.75, 11.83, 0.85, fill=SURF, line=LINE, geom="roundRect", adj=12000)
s.text(1.1, 5.75, 11.2, 0.85,
       [{"runs": [P("已吸收：", 18, True, CYAN),
                  P("原生可编辑 · 杂志风/瑞士排版 · 先选风格　",
                    18, False, INK),
                  P("未吸收：", 18, True, AMBER),
                  P("整包代码、重依赖、生图部署", 18, False, INK)]}],
       anchor="m")
slides.append(s)

# ---------- 8 结尾 ----------
s = Slide("收尾：以后做 PPT 直接说主题和场景，比如周报交文件 8 页，我按 ppt-studio 选路线、制作、验收后交付。")
s.shape(0, 0, 13.333, 7.5, fill=BG)
s.shape(0, 0, 0.16, 7.5, fill=AMBER)
for r in range(5):
    for c in range(10):
        s.shape(10.35 + c*0.26, 5.55 + r*0.26, 0.05, 0.05, fill=LINE, geom="ellipse")
s.text(0.95, 1.5, 11.0, 0.45, [P("下 一 次 ， 这 样 说 就 行", 15, True, AMBER)])
s.text(0.95, 2.05, 11.6, 1.9,
       [P("说主题和场景，", 48, True, INK, line=112),
        P("剩下的交给我", 48, True, INK, line=112)])
s.shape(0.95, 4.35, 8.6, 1.05, fill=SURF, line=LINE, geom="roundRect", adj=9000)
s.shape(0.95, 4.35, 0.09, 1.05, fill=CYAN)
s.text(1.35, 4.35, 8.0, 1.05,
       [{"runs": [P("“", 22, True, CYAN),
                  P("帮我做一份周报 PPT，8 页，交文件", 22, False, INK),
                  P("”", 22, True, CYAN)]}],
       anchor="m")
s.text(0.95, 5.85, 11.0, 0.9,
       [P("选对路线，比堆工具更重要。", 21, False, MUTED),
        P("— ppt-studio", 17, False, MUTED, space_before=8)])
slides.append(s)

# ---------- OOXML packaging (stdlib) ----------
THEME = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="ppt-studio-demo">
<a:themeElements>
<a:clrScheme name="s"><a:dk1><a:sysClr val="windowText" lastClr="000000"/></a:dk1>
<a:lt1><a:sysClr val="window" lastClr="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="0B1020"/></a:dk2>
<a:lt2><a:srgbClr val="F2F4FA"/></a:lt2><a:accent1><a:srgbClr val="38D6C4"/></a:accent1>
<a:accent2><a:srgbClr val="8B7CFF"/></a:accent2><a:accent3><a:srgbClr val="FFB454"/></a:accent3>
<a:accent4><a:srgbClr val="000000"/></a:accent4><a:accent5><a:srgbClr val="000000"/></a:accent5>
<a:accent6><a:srgbClr val="000000"/></a:accent6><a:hlink><a:srgbClr val="38D6C4"/></a:hlink>
<a:folHlink><a:srgbClr val="8B7CFF"/></a:folHlink></a:clrScheme>
<a:fontScheme name="f"><a:majorFont><a:latin typeface="Noto Sans CJK SC"/><a:ea typeface="Noto Sans CJK SC"/></a:majorFont>
<a:minorFont><a:latin typeface="Noto Sans CJK SC"/><a:ea typeface="Noto Sans CJK SC"/></a:minorFont></a:fontScheme>
<a:fmtScheme name="fmt"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
<a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>
<a:lnStyleLst><a:ln><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>
<a:ln><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>
<a:ln><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst>
<a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle>
<a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>
<a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
<a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst>
</a:fmtScheme></a:themeElements></a:theme>'''

MASTER = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/>
<a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2"
 accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
<p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles></p:sldMaster>'''

LAYOUT = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank">
<p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/>
<p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>
<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>'''

R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
def rels(items):
    body = "".join(f'<Relationship Id="{i}" Type="{t}" Target="{g}"/>'
                   for i, t, g in items)
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            + body + '</Relationships>')

def notes_xml(text):
    holder = Slide("")
    holder.text(0.7, 0.7, 6.0, 3.0, [P(text, 14, False, "1A1A2E")])
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<p:notes xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
            '<p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/>'
            '<p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/>'
            '<a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/>'
            '</a:xfrm></p:grpSpPr>' + "".join(holder.shapes) +
            '</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/>'
            '</p:clrMapOvr></p:notes>')

def build(path):
    n = len(slides)
    ct = ['<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
          '<Default Extension="xml" ContentType="application/xml"/>',
          '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
          '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
          '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
          '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>']
    ct += [f'<Override PartName="/ppt/slides/slide{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
           for i in range(n)]
    ct += [f'<Override PartName="/ppt/notesSlides/notesSlide{i+1}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>'
           for i in range(n)]
    pres_ids = "".join(f'<p:sldId id="{256+i}" r:id="rId{i+2}"/>' for i in range(n))
    pres = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
            '<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>'
            f'<p:sldIdLst>{pres_ids}</p:sldIdLst>'
            f'<p:sldSz cx="{W}" cy="{H}"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                   '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   + "".join(ct) + "</Types>")
        z.writestr("_rels/.rels", rels([("rId1", R + "officeDocument", "ppt/presentation.xml")]))
        z.writestr("ppt/presentation.xml", pres)
        z.writestr("ppt/_rels/presentation.xml.rels", rels(
            [("rId1", R + "slideMaster", "slideMasters/slideMaster1.xml")] +
            [(f"rId{i+2}", R + "slide", f"slides/slide{i+1}.xml") for i in range(n)]))
        z.writestr("ppt/slideMasters/slideMaster1.xml", MASTER)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", rels(
            [("rId1", R + "slideLayout", "../slideLayouts/slideLayout1.xml"),
             ("rId2", R + "theme", "../theme/theme1.xml")]))
        z.writestr("ppt/slideLayouts/slideLayout1.xml", LAYOUT)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", rels(
            [("rId1", R + "slideMaster", "../slideMasters/slideMaster1.xml")]))
        z.writestr("ppt/theme/theme1.xml", THEME)
        for i, s in enumerate(slides):
            z.writestr(f"ppt/slides/slide{i+1}.xml", s.xml())
            z.writestr(f"ppt/slides/_rels/slide{i+1}.xml.rels", rels(
                [("rId1", R + "slideLayout", "../slideLayouts/slideLayout1.xml"),
                 ("rId2", R + "notesSlide", f"../notesSlides/notesSlide{i+1}.xml")]))
            z.writestr(f"ppt/notesSlides/notesSlide{i+1}.xml", notes_xml(s.notes))
            z.writestr(f"ppt/notesSlides/_rels/notesSlide{i+1}.xml.rels", rels(
                [("rId1", R + "slide", f"../slides/slide{i+1}.xml")]))

if __name__ == "__main__":
    build(OUT / "ai-ppt-routes.pptx")
    print("built", OUT / "ai-ppt-routes.pptx", "slides:", len(slides))
