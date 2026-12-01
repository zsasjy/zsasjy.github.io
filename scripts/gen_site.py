# -*- coding: utf-8 -*-
"""从 nodes_enriched.json 生成 Rspress 站点内容（679 节点页 + 12 章节页 + 导航）。"""

import json
import os
import re
import shutil
import sys

SRC = "/home/user/Doubao/chats/38457596532827650/_src"
ROOT = "/home/user/Doubao/chats/38457596532827650/comfyui-rspress"
DOCS = os.path.join(ROOT, "docs")
sys.path.insert(0, SRC)

from gen_md import route  # noqa: E402
from kb_chapters import CHAPTERS  # noqa: E402
from kb_workflows import WORKFLOWS  # noqa: E402
from kb_core import CORE  # noqa: E402

nodes = json.load(open(os.path.join(SRC, "nodes_enriched.json"), encoding="utf-8"))

SLUG = {
    "01": "model-loading", "02": "sampling", "03": "conditioning", "04": "latent",
    "05": "image", "06": "mask", "07": "video", "08": "audio", "09": "text",
    "10": "utilities", "11": "3d", "12": "advanced",
}
CH = {c["no"]: c for c in CHAPTERS}

TYPE_CN = {
    "MODEL": "扩散模型", "CLIP": "文本编码器", "VAE": "自编码器", "CONDITIONING": "条件",
    "LATENT": "潜空间", "IMAGE": "图像", "MASK": "遮罩", "VIDEO": "视频", "AUDIO": "音频",
    "MESH": "网格", "SPLAT": "高斯泼溅", "INT": "整数", "FLOAT": "浮点", "STRING": "文本",
    "BOOLEAN": "布尔", "COMBO": "下拉选项", "CONTROL_NET": "ControlNet",
    "CLIP_VISION": "视觉编码器", "SIGMAS": "调度表", "SAMPLER": "采样器对象",
    "GUIDER": "引导器", "NOISE": "噪声", "HOOKS": "钩子", "BOUNDING_BOX": "包围盒",
}


def esc(s):
    """MDX 安全化：转义 JSX 敏感字符。"""
    s = "" if s is None else str(s)
    s = s.replace("{", "&#123;").replace("}", "&#125;")
    s = re.sub(r"<(?![a-z/])", "&lt;", s)
    return s


def clean_intro(s):
    """去掉官方文档里引用的本地图片/HTML 标签，避免 MDX 解析失败。"""
    s = "" if s is None else str(s)
    s = re.sub(r"!\[[^\]]*\]\((?!https?://|/svg/)[^)]*\)", "", s)
    s = re.sub(r"<img[^>]{0,300}>", "", s, flags=re.I)
    s = re.sub(r"</?[a-zA-Z][^>]{0,200}>", "", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def cell(s, limit=None):
    s = esc(s).replace("\n", " ").replace("|", "\\|")
    s = re.sub(r"\s+", " ", s).strip()
    if limit and len(s) > limit:
        s = s[: limit - 1] + "…"
    return s


def out_name(o):
    n = o.get("name") or ""
    t = o.get("type") or ""
    if re.fullmatch(r"out\d*", n) or not n:
        return TYPE_CN.get(t, t)
    return n


def node_page(name, d):
    ch = route(d["cat"])
    star = " ★常用" if name in CORE else ""
    lines = []
    lines.append("---")
    lines.append('title: "%s（%s）"' % (esc(d["cn"]).replace('"', "'"), name))
    lines.append('description: "%s"' % esc(d["usage"].get("summary") or d["intro"]).replace('"', "'")[:120])
    lines.append("sidebar: false")
    lines.append("---")
    lines.append("")
    lines.append(
        '<div class="node-meta"><code>%s</code><span>%s</span><span>角色：%s</span>%s</div>'
        % (name, esc(d["cat"]), esc(d["usage"].get("role_cn", "—")), '<span class="star">★ 常用节点</span>' if star else "")
    )
    lines.append("")
    intro = clean_intro(d.get("intro") or d["usage"].get("summary") or "")
    if intro:
        lines.append(esc(intro))
        lines.append("")
    notes = [x for x in (d.get("notes") or []) if isinstance(x, str)]
    notes = [clean_intro(x) for x in notes]
    notes = [x for x in notes if x and "![" not in x and "asset/" not in x]
    if notes:
        for x in notes:
            lines.append("- " + esc(x))
        lines.append("")

    # 参数
    lines.append("## 参数")
    lines.append("")
    if d["params"]:
        lines.append("| 参数 | 类型 | 默认 / 范围 | 说明 |")
        lines.append("| --- | --- | --- | --- |")
        for p in d["params"]:
            t = p["type"]
            label = "%s · %s" % (t, TYPE_CN[t]) if t in TYPE_CN and t not in ("INT", "FLOAT", "STRING", "COMBO") else t
            req = "" if p.get("required") else "（选填）"
            lines.append(
                "| `%s`%s | %s | %s | %s |"
                % (p["key"], req, cell(label), cell(p.get("range") or "—"), cell(p.get("desc") or "—"))
            )
    else:
        lines.append("该节点没有可调参数。")
    lines.append("")

    # 输出
    lines.append("## 输出")
    lines.append("")
    if d["outputs"]:
        lines.append("| 输出 | 类型 | 说明 |")
        lines.append("| --- | --- | --- |")
        for o in d["outputs"]:
            t = o["type"]
            lines.append("| %s | %s | %s |" % (cell(out_name(o)), t, cell(TYPE_CN.get(t, t))))
    else:
        lines.append("无输出端口，用于预览或落盘。")
    lines.append("")

    u = d["usage"]
    # 接线
    lines.append("## 怎么接")
    lines.append("")
    lines.append("- **上游**：%s" % esc(u.get("upstream") or "—"))
    lines.append("- **下游**：%s" % esc(u.get("downstream") or "—"))
    if u.get("wiring"):
        lines.append("- **接线**：%s" % esc(u["wiring"]))
    lines.append("")

    # 图
    svg = "/svg/%s.svg" % name
    lines.append("## 端口与连线示意")
    lines.append("")
    lines.append("![%s 端口与连线示意](%s)" % (name, svg))
    lines.append("")

    tips = u.get("tips") or []
    if tips:
        lines.append("## 实战提示")
        lines.append("")
        for t in tips:
            lines.append("- " + esc(t))
        lines.append("")

    # 同分类其它节点
    sibs = [n for n, v in nodes.items() if v["cat"] == d["cat"] and n != name]
    if sibs:
        sibs.sort(key=lambda n: (n not in CORE, n))
        lines.append("## 同类节点")
        lines.append("")
        lines.append(" · ".join("[%s](/nodes/%s/%s)" % (esc(nodes[s]["cn"]), ch, s) for s in sibs[:12]))
        lines.append("")
    body = "\n".join(lines)
    body = re.sub(r"!\[[^\]]*\]\((?!https?://|/svg/)[^)]*\)", "", body)
    return body + "\n"


def chapter_page(no, items):
    c = CH[no]
    lvl = ("#", "##")
    lines = []
    lines.append("---")
    lines.append('title: "%s %s"' % (no, c["title"]))
    lines.append('description: "第 %s 章 %s：%d 个节点"' % (no, c["title"], len(items)))
    lines.append("---")
    lines.append("")
    lines.append(esc(c["intro"]))
    lines.append("")

    wf = {x["id"]: x for x in WORKFLOWS}
    if c.get("workflows"):
        lines.append("## 关联工作流")
        lines.append("")
        for w in c["workflows"]:
            meta = wf.get(w, {})
            lines.append("### %s" % esc(meta.get("title", w)))
            lines.append("")
            lines.append("![%s](/svg/wf-%s.svg)" % (meta.get("title", w), w))
            lines.append("")
            if meta.get("desc"):
                lines.append('<p class="figcap">%s</p>' % esc(meta["desc"]))
            lines.append("")

    # 分类统计
    cats = {}
    for n in items:
        cats.setdefault(n["cat"], []).append(n)
    lines.append("## 本章节点分布")
    lines.append("")
    lines.append("| 分类 | 中文名 | 节点数 |")
    lines.append("| --- | --- | --- |")
    for cat in sorted(cats, key=lambda x: (-len(cats[x]), x)):
        lines.append("| `%s` | %s | %d |" % (cat, esc(cats[cat][0]["cat_cn"]), len(cats[cat])))
    lines.append("")

    # 节点清单
    lines.append("## 节点清单")
    lines.append("")
    for cat in sorted(cats, key=lambda x: (-len(cats[x]), x)):
        lines.append("### %s" % esc(cats[cat][0]["cat_cn"]))
        lines.append("")
        lines.append('<span class="catpath">`%s` · %d 个</span>' % (cat, len(cats[cat])))
        lines.append("")
        lines.append("| 节点 | 角色 | 参数 | 输出 |")
        lines.append("| --- | --- | --- | --- |")
        for n in sorted(cats[cat], key=lambda x: x["name"].lower()):
            star = " ★" if n["name"] in CORE else ""
            outs = " / ".join(o["type"] for o in n["outputs"]) or "—"
            lines.append(
                "| [%s](/nodes/%s/%s)%s<br/><code>%s</code> | %s | %d | %s |"
                % (esc(n["cn"]), no, n["name"], star, n["name"], esc(n["usage"].get("role_cn", "—")), len(n["params"]), outs)
            )
        lines.append("")
    body = "\n".join(lines)
    body = re.sub(r"!\[[^\]]*\]\((?!https?://|/svg/)[^)]*\)", "", body)
    return body + "\n"


def main():
    by_ch = {}
    for name, d in nodes.items():
        by_ch.setdefault(route(d["cat"]), []).append((name, d))

    # 清理旧产物
    for sub in ("nodes", "chapters"):
        p = os.path.join(DOCS, sub)
        if os.path.isdir(p):
            shutil.rmtree(p)

    for no, items in sorted(by_ch.items()):
        items.sort(key=lambda x: (x[1]["cat"], x[1]["name"].lower()))
        d = os.path.join(DOCS, "nodes", no)
        os.makedirs(d, exist_ok=True)
        for name, nd in items:
            open(os.path.join(d, name + ".md"), "w", encoding="utf-8").write(node_page(name, nd))
        # 章节页
        os.makedirs(os.path.join(DOCS, "chapters"), exist_ok=True)
        fn = "%s-%s.md" % (no, SLUG[no])
        open(os.path.join(DOCS, "chapters", fn), "w", encoding="utf-8").write(
            chapter_page(no, [x[1] for x in items])
        )
        print(no, CH[no]["title"], len(items))

    # nodes/_meta.json：按章分组，章节内的节点平铺（用于侧栏兜底）
    meta = []
    for no in sorted(by_ch):
        meta.append({"type": "dir", "name": no, "label": "%s %s（%d）" % (no, CH[no]["title"], len(by_ch[no]))})
        sub = [{"type": "file", "name": n, "label": nodes[n]["cn"]} for n, _ in by_ch[no]]
        open(os.path.join(DOCS, "nodes", no, "_meta.json"), "w", encoding="utf-8").write(
            json.dumps(sub, ensure_ascii=False, indent=1)
        )
    open(os.path.join(DOCS, "nodes", "_meta.json"), "w", encoding="utf-8").write(json.dumps(meta, ensure_ascii=False, indent=1))

    # 章节目录
    chmeta = [{"type": "dir", "name": no, "label": "%s %s" % (no, CH[no]["title"])} for no in sorted(by_ch)]
    # 章节页是平铺文件，用 file 引用
    chmeta = [
        {"type": "file", "name": "%s-%s" % (no, SLUG[no]), "label": "%s　%s（%d）" % (no, CH[no]["title"], len(by_ch[no]))}
        for no in sorted(by_ch)
    ]
    open(os.path.join(DOCS, "chapters", "_meta.json"), "w", encoding="utf-8").write(
        json.dumps(chmeta, ensure_ascii=False, indent=1)
    )

    # 根 _meta.json
    root_meta = [
        {"type": "file", "name": "index", "label": "首页"},
        {"type": "dir", "name": "guide", "label": "指南"},
        {"type": "dir", "name": "chapters", "label": "章节目录"},
        {"type": "file", "name": "nodes/index", "label": "全部节点索引（679）"},
    ]
    open(os.path.join(DOCS, "_meta.json"), "w", encoding="utf-8").write(
        json.dumps(root_meta, ensure_ascii=False, indent=1)
    )

    # 全部节点索引页
    idx = ["---", 'title: "全部节点索引"', 'description: "679 个内置节点按章节与分类排列的完整索引"', "---", ""]
    idx.append("按 12 章分组，共 %d 个节点，★ 为高频节点。" % len(nodes))
    idx.append("")
    for no in sorted(by_ch):
        idx.append("## %s %s" % (no, CH[no]["title"]))
        idx.append("")
        idx.append("| 节点 | 分类 | 角色 | 参数 |")
        idx.append("| --- | --- | --- | --- |")
        for n, nd in sorted(by_ch[no], key=lambda x: (x[1]["cat"], x[1]["name"].lower())):
            star = " ★" if n in CORE else ""
            idx.append(
                "| [%s](/nodes/%s/%s)%s<br/><code>%s</code> | %s | %s | %d |"
                % (esc(nd["cn"]), no, n, star, n, esc(nd["cat"]), esc(nd["usage"].get("role_cn", "—")), len(nd["params"]))
            )
        idx.append("")
    open(os.path.join(DOCS, "nodes", "index.md"), "w", encoding="utf-8").write("\n".join(idx) + "\n")

    nav = [
        {"text": "指南", "link": "/guide/reading", "activeMatch": "/guide/"},
        {"text": "章节目录", "link": "/chapters/%s-%s" % ("01", SLUG["01"]), "activeMatch": "/chapters/"},
        {"text": "常用节点", "link": "/nodes/02/KSampler", "activeMatch": "/nodes/"},
    ]
    open(os.path.join(DOCS, "_nav.json"), "w", encoding="utf-8").write(json.dumps(nav, ensure_ascii=False, indent=1))

    # 复制 SVG
    dst = os.path.join(ROOT, "public", "svg")
    os.makedirs(dst, exist_ok=True)
    src = os.path.join(SRC, "ComfyUI节点手册", "assets", "svg")
    n = 0
    for f in os.listdir(src):
        if f.endswith(".svg"):
            shutil.copy(os.path.join(src, f), os.path.join(dst, f))
            n += 1
    print("svg:", n, "nodes:", sum(len(v) for v in by_ch.values()))


if __name__ == "__main__":
    main()
