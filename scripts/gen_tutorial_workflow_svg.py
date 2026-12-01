# -*- coding: utf-8 -*-
"""生成教程用的默认文生图工作流示意图。

视觉规范与节点页的 node_svg 保持一致：
白卡片 + #94a3b8 描边 + #f1f5f9 标题条 + 端口彩色圆点 + #cbd5e1 连线。
"""

TYPE_COLOR = {
    "MODEL": "#8b5cf6", "CLIP": "#ca8a04", "VAE": "#ef4444",
    "CONDITIONING": "#f97316", "LATENT": "#ec4899", "IMAGE": "#2563eb",
}


def color(t):
    return TYPE_COLOR.get(t, "#64748b")


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def tw(s, size=11.5):
    w = 0.0
    for ch in str(s):
        w += size * 0.60 if ord(ch) < 128 else size
    return w


ROW_H = 26
BOX_TOP_PAD = 46
HEAD_H = 30
WIDTH = 1260
HEIGHT = 420

# (id, 中文名, 英文名, x, y, w, 输入, 输出)
NODES = [
    ("ckpt", "模型加载器", "CheckpointLoaderSimple", 16, 40, 240,
     [], [("MODEL", "MODEL"), ("CLIP", "CLIP"), ("VAE", "VAE")]),
    ("clip_pos", "文本编码 · 正向", "CLIPTextEncode", 300, 40, 230,
     [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
    ("clip_neg", "文本编码 · 反向", "CLIPTextEncode", 300, 170, 230,
     [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
    ("ks", "K 采样器", "KSampler", 570, 180, 260,
     [("model", "MODEL"), ("positive", "CONDITIONING"),
      ("negative", "CONDITIONING"), ("latent_image", "LATENT")],
     [("LATENT", "LATENT")]),
    ("latent", "空 Latent 图像", "EmptyLatentImage", 16, 210, 240,
     [], [("LATENT", "LATENT")]),
    ("vae", "VAE 解码", "VAEDecode", 876, 290, 190,
     [("samples", "LATENT"), ("vae", "VAE")], [("IMAGE", "IMAGE")]),
    ("save", "保存图像", "SaveImage", 1092, 290, 140,
     [("images", "IMAGE")], []),
]

GEOM = {n[0]: n for n in NODES}


def box_h(rows):
    return rows * ROW_H + 56


def port_y(nid, index):
    y0 = GEOM[nid][4]
    return y0 + BOX_TOP_PAD + index * ROW_H + ROW_H / 2


def path(points):
    d = f"M{points[0][0]},{points[0][1]}"
    for x, y in points[1:]:
        d += f" L{x},{y}"
    return d


def node_rect(nid):
    _, cn, en, x, y, w, ins, outs = GEOM[nid]
    rows = max(len(ins), len(outs), 1)
    h = box_h(rows)
    p = []
    p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" '
             f'fill="#ffffff" stroke="#94a3b8" stroke-width="1.2"/>')
    p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{HEAD_H}" rx="10" fill="#f1f5f9"/>')
    p.append(f'<rect x="{x}" y="{y + 20}" width="{w}" height="10" fill="#f1f5f9"/>')

    avail = w - 24
    title, sub = cn, en
    # 中文名优先完整显示，放不下才截；英文名放不下就直接省略
    if tw(title, 12.5) + tw(sub, 10.5) + 16 > avail:
        sub = ""
        if tw(title, 12.5) > avail:
            keep = int(avail / 12.5)
            title = title[:max(3, keep)] + "…"
    p.append(f'<text x="{x + 12}" y="{y + 20}" font-size="12.5" font-weight="600" '
             f'fill="#0f172a">{esc(title)}</text>')
    if sub:
        p.append(f'<text x="{x + w - 12}" y="{y + 20}" font-size="10.5" fill="#94a3b8" '
                 f'text-anchor="end">{esc(sub)}</text>')

    for i, (k, t) in enumerate(ins):
        cy = port_y(nid, i)
        c = color(t)
        p.append(f'<circle cx="{x}" cy="{cy}" r="5" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
        p.append(f'<text x="{x + 12}" y="{cy + 4}" font-size="11.5" fill="#334155">{esc(k)}</text>')
        p.append(f'<text x="{x + 16 + tw(k):.0f}" y="{cy + 4}" font-size="9.5" fill="{c}" '
                 f'font-weight="600">{esc(t)}</text>')

    for i, (k, t) in enumerate(outs):
        cy = port_y(nid, i)
        c = color(t)
        p.append(f'<circle cx="{x + w}" cy="{cy}" r="5" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
        p.append(f'<text x="{x + w - 12}" y="{cy + 4}" font-size="11.5" fill="#334155" '
                 f'text-anchor="end">{esc(k)}</text>')
        if k != t:
            p.append(f'<text x="{x + w - 16 - tw(k):.0f}" y="{cy + 4}" font-size="9.5" '
                     f'fill="{c}" font-weight="600" text-anchor="end">{esc(t)}</text>')
    return "".join(p)


def right(nid, idx):
    _, _, _, x, _, w, _, _ = GEOM[nid]
    return x + w, port_y(nid, idx)


def left(nid, idx):
    _, _, _, x, _, _, _, _ = GEOM[nid]
    return x, port_y(nid, idx)


def main():
    LINKS = [
        # MODEL → KSampler.model：从 CKPT 右侧下来，走两个编码器之间的空隙，再进 KSampler
        [right("ckpt", 0), (264, right("ckpt", 0)[1]), (264, 160), (552, 160),
         (552, left("ks", 0)[1]), left("ks", 0)],
        # CLIP → 两个文本编码器（同一竖线分叉）
        [right("ckpt", 1), (276, right("ckpt", 1)[1]), (276, left("clip_pos", 0)[1]), left("clip_pos", 0)],
        [right("ckpt", 1), (276, right("ckpt", 1)[1]), (276, left("clip_neg", 0)[1]), left("clip_neg", 0)],
        # 正向 / 反向条件 → KSampler
        [right("clip_pos", 0), (546, right("clip_pos", 0)[1]), (546, left("ks", 1)[1]), left("ks", 1)],
        [right("clip_neg", 0), (558, right("clip_neg", 0)[1]), (558, left("ks", 2)[1]), left("ks", 2)],
        # VAE → VAEDecode：走底部空通道绕行
        [right("ckpt", 2), (292, right("ckpt", 2)[1]), (292, 370), (858, 370),
         (858, left("vae", 1)[1]), left("vae", 1)],
        # 空 latent → KSampler.latent_image（直角折线，避免斜穿）
        [right("latent", 0), (500, right("latent", 0)[1]), (500, left("ks", 3)[1]), left("ks", 3)],
        # KSampler → VAEDecode.samples
        [right("ks", 0), (846, right("ks", 0)[1]), (846, left("vae", 0)[1]), left("vae", 0)],
        # VAEDecode → SaveImage
        [right("vae", 0), left("save", 0)],
    ]

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
        f'width="{WIDTH}" height="{HEIGHT}" '
        f'style="max-width:100%;height:auto;display:block;font-family:ui-sans-serif,system-ui,'
        f'-apple-system,\'PingFang SC\',sans-serif">',
        f'<rect x="0" y="0" width="{WIDTH}" height="{HEIGHT}" fill="#fbfcfe" rx="12"/>',
    ]

    for pts in LINKS:
        parts.append(f'<path d="{path(pts)}" fill="none" stroke="#cbd5e1" stroke-width="1.6" '
                     f'stroke-linejoin="round"/>')

    for n in NODES:
        parts.append(node_rect(n[0]))

    parts.append("</svg>")
    out = "".join(parts)
    open("/home/user/Doubao/chats/38457596532827650/comfyui-rspress/docs/public/svg/"
         "tutorial-default-workflow.svg", "w").write(out)
    print("written, bytes:", len(out))


if __name__ == "__main__":
    main()
