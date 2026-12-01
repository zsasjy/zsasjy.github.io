# -*- coding: utf-8 -*-
"""生成「案例库」里各个工作流的连线图。

自动分层布局：按最长路径给节点分层，层内垂直排列，连线走层间通道，
视觉规范与节点页的 node_svg 保持一致（白卡片 / 灰标题条 / 端口彩点）。
"""

TYPE_COLOR = {
    "MODEL": "#8b5cf6", "CLIP": "#ca8a04", "VAE": "#ef4444",
    "CONDITIONING": "#f97316", "LATENT": "#ec4899", "IMAGE": "#2563eb",
    "MASK": "#16a34a", "VIDEO": "#0891b2", "AUDIO": "#059669",
    "CLIP_VISION": "#d97706", "GUIDER": "#b45309", "SAMPLER": "#475569",
    "SIGMAS": "#0d9488", "NOISE": "#64748b", "STYLE_MODEL": "#7c3aed",
    "STRING": "#475569", "INT": "#475569", "FLOAT": "#475569",
}

ROW_H = 26
HEAD_H = 30
TOP_PAD = 46
GAP_Y = 34
PAD = 34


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


def node_h(n):
    rows = max(len(n["ins"]), len(n["outs"]), 1)
    return rows * ROW_H + 56


def node_w(n):
    rows = []
    for k, t in n["ins"]:
        rows.append(12 + tw(k) + 8 + tw(t, 9.5) + 14)
    for k, t in n["outs"]:
        rows.append(12 + tw(k) + 8 + (tw(t, 9.5) if k != t else 0) + 14)
    w = max(rows + [tw(n["cn"], 12.5) + 26])
    w = max(196, min(268, w + 24))
    # 标题 + 英文名放得下就给足宽度
    if tw(n["cn"], 12.5) + tw(n["en"], 10.5) + 34 <= w + 60:
        w = max(w, tw(n["cn"], 12.5) + tw(n["en"], 10.5) + 34)
    return int(min(300, w))


def layout(case):
    nodes = {n["id"]: dict(n) for n in case["nodes"]}
    for n in nodes.values():
        n["w"] = node_w(n)
        n["h"] = node_h(n)

    parents = {i: [] for i in nodes}
    for s, si, d, di in case["edges"]:
        parents[d].append(s)

    layer = {}

    def depth(i, seen=()):
        if i in layer:
            return layer[i]
        ps = [p for p in parents[i] if p not in seen]
        layer[i] = 0 if not ps else max(depth(p, seen + (i,)) for p in ps) + 1
        return layer[i]

    for i in nodes:
        depth(i)

    cols = {}
    for i, n in nodes.items():
        cols.setdefault(layer[i], []).append(i)

    # 每个通道（层间）里的连线数量，用于留出横向偏移空间
    ch_edges = {}
    for s, si, d, di in case["edges"]:
        for c in range(layer[s], layer[d]):
            ch_edges.setdefault(c, []).append((s, d))

    col_gap = {}
    for c in sorted(ch_edges):
        col_gap[c] = 56 + 16 * len(ch_edges[c])

    x = PAD
    col_x = {}
    for c in sorted(cols):
        col_x[c] = x
        width = max(nodes[i]["w"] for i in cols[c])
        x += width + col_gap.get(c, 84)

    width = x - col_gap.get(max(cols), 84) + PAD

    # 层内垂直排布
    heights = {c: sum(nodes[i]["h"] for i in cols[c]) + GAP_Y * (len(cols[c]) - 1)
               for c in cols}
    canvas_h = max(heights.values()) + PAD * 2
    for c, ids in cols.items():
        y = (canvas_h - heights[c]) / 2
        for i in ids:
            nodes[i]["x"] = col_x[c]
            nodes[i]["y"] = y
            y += nodes[i]["h"] + GAP_Y

    return nodes, layer, width, canvas_h


def port_y(n, idx):
    return n["y"] + TOP_PAD + idx * ROW_H + ROW_H / 2


def render(case, out_path):
    nodes, layer, width, height = layout(case)
    width = int(width)
    height = int(height)

    # 通道内偏移分配
    ch_used = {}
    edge_paths = []
    for s, si, d, di in case["edges"]:
        sn, dn = nodes[s], nodes[d]
        sx, sy = sn["x"] + sn["w"], port_y(sn, si)
        dx, dy = dn["x"], port_y(dn, di)
        c = layer[d] - 1 if layer[d] > layer[s] else layer[s]
        k = ch_used.get(c, 0)
        ch_used[c] = k + 1
        tx = dx - 22 - k * 14
        if tx <= sx + 8:
            tx = sx + 18 + k * 12
        edge_paths.append(
            [(sx, sy), (tx, sy), (tx, dy), (dx, dy)]
        )

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" '
        f'style="max-width:100%;height:auto;display:block;font-family:ui-sans-serif,system-ui,'
        f'-apple-system,\'PingFang SC\',sans-serif">',
        f'<rect x="0" y="0" width="{width}" height="{height}" fill="#fbfcfe" rx="12"/>',
    ]

    for pts in edge_paths:
        d = "M%s,%s" % (pts[0][0], pts[0][1])
        for px, py in pts[1:]:
            d += " L%.0f,%.0f" % (px, py)
        parts.append(f'<path d="{d}" fill="none" stroke="#cbd5e1" stroke-width="1.6" '
                     f'stroke-linejoin="round"/>')

    for i, n in nodes.items():
        x, y, w, h = n["x"], n["y"], n["w"], n["h"]
        parts.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}" rx="10" '
                     f'fill="#ffffff" stroke="#94a3b8" stroke-width="1.2"/>')
        parts.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{HEAD_H}" rx="10" fill="#f1f5f9"/>')
        parts.append(f'<rect x="{x:.0f}" y="{y + 20:.0f}" width="{w}" height="10" fill="#f1f5f9"/>')

        title, sub = n["cn"], n["en"]
        if tw(title, 12.5) + tw(sub, 10.5) + 16 > w - 24:
            sub = ""
            if tw(title, 12.5) > w - 24:
                keep = int((w - 24) / 12.5)
                title = title[:max(3, keep)] + "…"
        parts.append(f'<text x="{x + 12:.0f}" y="{y + 20:.0f}" font-size="12.5" '
                     f'font-weight="600" fill="#0f172a">{esc(title)}</text>')
        if sub:
            parts.append(f'<text x="{x + w - 12:.0f}" y="{y + 20:.0f}" font-size="10.5" '
                         f'fill="#94a3b8" text-anchor="end">{esc(sub)}</text>')

        for i2, (k, t) in enumerate(n["ins"]):
            cy = port_y(n, i2)
            c = color(t)
            parts.append(f'<circle cx="{x:.0f}" cy="{cy:.0f}" r="5" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
            parts.append(f'<text x="{x + 12:.0f}" y="{cy + 4:.0f}" font-size="11.5" fill="#334155">{esc(k)}</text>')
            parts.append(f'<text x="{x + 16 + tw(k):.0f}" y="{cy + 4:.0f}" font-size="9.5" fill="{c}" '
                         f'font-weight="600">{esc(t)}</text>')

        for i2, (k, t) in enumerate(n["outs"]):
            cy = port_y(n, i2)
            c = color(t)
            parts.append(f'<circle cx="{x + w:.0f}" cy="{cy:.0f}" r="5" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
            parts.append(f'<text x="{x + w - 12:.0f}" y="{cy + 4:.0f}" font-size="11.5" fill="#334155" '
                         f'text-anchor="end">{esc(k)}</text>')
            if k != t:
                parts.append(f'<text x="{x + w - 16 - tw(k):.0f}" y="{cy + 4:.0f}" font-size="9.5" '
                             f'fill="{c}" font-weight="600" text-anchor="end">{esc(t)}</text>')

    parts.append("</svg>")
    svg = "".join(parts)
    open(out_path, "w").write(svg)
    return len(svg)


def N(id_, cn, en, ins=(), outs=()):
    return {"id": id_, "cn": cn, "en": en, "ins": list(ins), "outs": list(outs)}


CASES = {
    "case-text2img": {
        "nodes": [
            N("ckpt", "模型加载器", "CheckpointLoaderSimple", [],
              [("MODEL", "MODEL"), ("CLIP", "CLIP"), ("VAE", "VAE")]),
            N("lora", "LoRA 加载器", "LoraLoader",
              [("model", "MODEL"), ("clip", "CLIP")],
              [("MODEL", "MODEL"), ("CLIP", "CLIP")]),
            N("pos", "正向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("neg", "反向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("empty", "空 Latent", "EmptyLatentImage", [], [("LATENT", "LATENT")]),
            N("ks", "K 采样器", "KSampler",
              [("model", "MODEL"), ("positive", "CONDITIONING"),
               ("negative", "CONDITIONING"), ("latent_image", "LATENT")],
              [("LATENT", "LATENT")]),
            N("vae", "VAE 解码", "VAEDecode",
              [("samples", "LATENT"), ("vae", "VAE")], [("IMAGE", "IMAGE")]),
            N("save", "保存图像", "SaveImage", [("images", "IMAGE")], []),
        ],
        "edges": [
            ("ckpt", 0, "lora", 0), ("ckpt", 1, "lora", 1),
            ("lora", 0, "ks", 0), ("lora", 1, "pos", 0), ("lora", 1, "neg", 0),
            ("pos", 0, "ks", 1), ("neg", 0, "ks", 2), ("empty", 0, "ks", 3),
            ("ks", 0, "vae", 0), ("ckpt", 2, "vae", 1), ("vae", 0, "save", 0),
        ],
    },
    "case-img2img": {
        "nodes": [
            N("ckpt", "模型加载器", "CheckpointLoaderSimple", [],
              [("MODEL", "MODEL"), ("CLIP", "CLIP"), ("VAE", "VAE")]),
            N("load", "加载图像", "LoadImage", [], [("IMAGE", "IMAGE")]),
            N("enc", "VAE 编码", "VAEEncode",
              [("pixels", "IMAGE"), ("vae", "VAE")], [("LATENT", "LATENT")]),
            N("pos", "正向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("neg", "反向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("ks", "K 采样器（重绘）", "KSampler",
              [("model", "MODEL"), ("positive", "CONDITIONING"),
               ("negative", "CONDITIONING"), ("latent_image", "LATENT")],
              [("LATENT", "LATENT")]),
            N("vae", "VAE 解码", "VAEDecode",
              [("samples", "LATENT"), ("vae", "VAE")], [("IMAGE", "IMAGE")]),
            N("save", "保存图像", "SaveImage", [("images", "IMAGE")], []),
        ],
        "edges": [
            ("ckpt", 1, "pos", 0), ("ckpt", 1, "neg", 0),
            ("load", 0, "enc", 0), ("ckpt", 2, "enc", 1),
            ("ckpt", 0, "ks", 0),
            ("pos", 0, "ks", 1), ("neg", 0, "ks", 2), ("enc", 0, "ks", 3),
            ("ks", 0, "vae", 0), ("ckpt", 2, "vae", 1), ("vae", 0, "save", 0),
        ],
    },
    "case-inpaint": {
        "nodes": [
            N("ckpt", "模型加载器", "CheckpointLoaderSimple", [],
              [("MODEL", "MODEL"), ("CLIP", "CLIP"), ("VAE", "VAE")]),
            N("load", "加载图像", "LoadImage",
              [], [("IMAGE", "IMAGE"), ("MASK", "MASK")]),
            N("enc", "VAE 编码（inpaint）", "VAEEncodeForInpaint",
              [("pixels", "IMAGE"), ("vae", "VAE"), ("mask", "MASK")],
              [("LATENT", "LATENT")]),
            N("pos", "正向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("neg", "反向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("ks", "K 采样器", "KSampler",
              [("model", "MODEL"), ("positive", "CONDITIONING"),
               ("negative", "CONDITIONING"), ("latent_image", "LATENT")],
              [("LATENT", "LATENT")]),
            N("vae", "VAE 解码", "VAEDecode",
              [("samples", "LATENT"), ("vae", "VAE")], [("IMAGE", "IMAGE")]),
            N("save", "保存图像", "SaveImage", [("images", "IMAGE")], []),
        ],
        "edges": [
            ("ckpt", 1, "pos", 0), ("ckpt", 1, "neg", 0),
            ("load", 0, "enc", 0), ("load", 1, "enc", 2), ("ckpt", 2, "enc", 1),
            ("ckpt", 0, "ks", 0),
            ("pos", 0, "ks", 1), ("neg", 0, "ks", 2), ("enc", 0, "ks", 3),
            ("ks", 0, "vae", 0), ("ckpt", 2, "vae", 1), ("vae", 0, "save", 0),
        ],
    },
    "case-upscale": {
        "nodes": [
            N("ckpt", "模型加载器", "CheckpointLoaderSimple", [],
              [("MODEL", "MODEL"), ("CLIP", "CLIP"), ("VAE", "VAE")]),
            N("empty", "空 Latent 1024", "EmptyLatentImage", [], [("LATENT", "LATENT")]),
            N("pos", "正向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("neg", "反向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("ks1", "K 采样器 · 首轮", "KSampler",
              [("model", "MODEL"), ("positive", "CONDITIONING"),
               ("negative", "CONDITIONING"), ("latent_image", "LATENT")],
              [("LATENT", "LATENT")]),
            N("up", "潜空间放大", "LatentUpscale",
              [("samples", "LATENT")], [("LATENT", "LATENT")]),
            N("ks2", "K 采样器 · 二轮", "KSampler",
              [("model", "MODEL"), ("positive", "CONDITIONING"),
               ("negative", "CONDITIONING"), ("latent_image", "LATENT")],
              [("LATENT", "LATENT")]),
            N("vae", "VAE 解码", "VAEDecode",
              [("samples", "LATENT"), ("vae", "VAE")], [("IMAGE", "IMAGE")]),
            N("model", "放大模型加载", "UpscaleModelLoader", [], [("UPSCALE_MODEL", "UPSCALE_MODEL")]),
            N("us", "模型放大", "ImageUpscaleWithModel",
              [("upscale_model", "UPSCALE_MODEL"), ("image", "IMAGE")], [("IMAGE", "IMAGE")]),
            N("save", "保存图像", "SaveImage", [("images", "IMAGE")], []),
        ],
        "edges": [
            ("ckpt", 1, "pos", 0), ("ckpt", 1, "neg", 0),
            ("empty", 0, "ks1", 3), ("ckpt", 0, "ks1", 0),
            ("pos", 0, "ks1", 1), ("neg", 0, "ks1", 2),
            ("ks1", 0, "up", 0), ("up", 0, "ks2", 3),
            ("ckpt", 0, "ks2", 0), ("pos", 0, "ks2", 1), ("neg", 0, "ks2", 2),
            ("ks2", 0, "vae", 0), ("ckpt", 2, "vae", 1),
            ("vae", 0, "us", 1), ("model", 0, "us", 0), ("us", 0, "save", 0),
        ],
    },
    "case-text2video": {
        "nodes": [
            N("unet", "扩散模型加载", "UNETLoader", [], [("MODEL", "MODEL")]),
            N("clip", "文本编码器加载", "CLIPLoader", [], [("CLIP", "CLIP")]),
            N("vae", "VAE 加载", "VAELoader", [], [("VAE", "VAE")]),
            N("pos", "正向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("neg", "反向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("latent", "空视频 Latent", "EmptyHunyuanLatentVideo",
              [], [("LATENT", "LATENT")]),
            N("ks", "K 采样器", "KSampler",
              [("model", "MODEL"), ("positive", "CONDITIONING"),
               ("negative", "CONDITIONING"), ("latent_image", "LATENT")],
              [("LATENT", "LATENT")]),
            N("dec", "VAE 解码", "VAEDecode",
              [("samples", "LATENT"), ("vae", "VAE")], [("IMAGE", "IMAGE")]),
            N("vid", "合成视频", "CreateVideo",
              [("images", "IMAGE")], [("VIDEO", "VIDEO")]),
            N("save", "保存视频", "SaveVideo", [("video", "VIDEO")], []),
        ],
        "edges": [
            ("clip", 0, "pos", 0), ("clip", 0, "neg", 0),
            ("unet", 0, "ks", 0), ("pos", 0, "ks", 1), ("neg", 0, "ks", 2),
            ("latent", 0, "ks", 3), ("ks", 0, "dec", 0), ("vae", 0, "dec", 1),
            ("dec", 0, "vid", 0), ("vid", 0, "save", 0),
        ],
    },
    "case-img2video": {
        "nodes": [
            N("unet", "扩散模型加载", "UNETLoader", [], [("MODEL", "MODEL")]),
            N("ms", "采样偏移", "ModelSamplingSD3", [("model", "MODEL")], [("MODEL", "MODEL")]),
            N("clip", "文本编码器加载", "CLIPLoader", [], [("CLIP", "CLIP")]),
            N("vae", "VAE 加载", "VAELoader", [], [("VAE", "VAE")]),
            N("cvis", "视觉编码器加载", "CLIPVisionLoader", [], [("CLIP_VISION", "CLIP_VISION")]),
            N("img", "加载首帧图像", "LoadImage", [], [("IMAGE", "IMAGE")]),
            N("ce", "图像编码", "CLIPVisionEncode",
              [("clip_vision", "CLIP_VISION"), ("image", "IMAGE")],
              [("CLIP_VISION_OUTPUT", "CLIP_VISION")]),
            N("pos", "正向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("neg", "反向提示词", "CLIPTextEncode",
              [("clip", "CLIP")], [("CONDITIONING", "CONDITIONING")]),
            N("i2v", "图像到视频（Wan）", "WanImageToVideo",
              [("positive", "CONDITIONING"), ("negative", "CONDITIONING"), ("vae", "VAE"),
               ("clip_vision_output", "CLIP_VISION"), ("start_image", "IMAGE")],
              [("positive", "CONDITIONING"), ("negative", "CONDITIONING"), ("latent", "LATENT")]),
            N("ks", "K 采样器", "KSampler",
              [("model", "MODEL"), ("positive", "CONDITIONING"),
               ("negative", "CONDITIONING"), ("latent_image", "LATENT")],
              [("LATENT", "LATENT")]),
            N("dec", "VAE 解码", "VAEDecode",
              [("samples", "LATENT"), ("vae", "VAE")], [("IMAGE", "IMAGE")]),
            N("vid", "合成视频", "CreateVideo", [("images", "IMAGE")], [("VIDEO", "VIDEO")]),
            N("save", "保存视频", "SaveVideo", [("video", "VIDEO")], []),
        ],
        "edges": [
            ("unet", 0, "ms", 0), ("ms", 0, "ks", 0),
            ("clip", 0, "pos", 0), ("clip", 0, "neg", 0),
            ("cvis", 0, "ce", 0), ("img", 0, "ce", 1),
            ("pos", 0, "i2v", 0), ("neg", 0, "i2v", 1),
            ("vae", 0, "i2v", 2), ("ce", 0, "i2v", 3), ("img", 0, "i2v", 4),
            ("i2v", 0, "ks", 1), ("i2v", 1, "ks", 2), ("i2v", 2, "ks", 3),
            ("ks", 0, "dec", 0), ("vae", 0, "dec", 1),
            ("dec", 0, "vid", 0), ("vid", 0, "save", 0),
        ],
    },
}


def main():
    base = ("/home/user/Doubao/chats/38457596532827650/comfyui-rspress/docs/public/svg/")
    for name, case in CASES.items():
        size = render(case, base + name + ".svg")
        print(name, size, "bytes")


if __name__ == "__main__":
    main()
