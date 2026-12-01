> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图生图 · 重绘

给一张图，让模型按提示词在它上面重画。和文生图最大的区别只有一个：**不要用空 latent，要用原图编码出来的 latent**。

<div class="fig-scroll">

![图生图工作流](/svg/case-img2img.svg)

</div>

## 链路拆解

```
LoadImage ─ IMAGE ─→ VAEEncode ─ LATENT ─→ KSampler.latent_image
                          ↑
                     Checkpoint.VAE
```

和文生图对比着看，只有两处不同：

1. `EmptyLatentImage` 换成 `LoadImage` + [VAEEncode](/nodes/04/VAEEncode.md)
2. `KSampler` 的 `denoise` 从 1.0 降到 0.5 左右

**尺寸由原图决定**，`VAEEncode` 输出的 latent 已经是原图尺寸，不要再接 `EmptyLatentImage`，接了就会被覆盖。

## denoise 是唯一的核心参数

| denoise     | 效果             | 典型用途         |
| ----------- | -------------- | ------------ |
| 0.2 \~ 0.3  | 轻微调整，构图几乎不变    | 修质感、换光线、调色调  |
| 0.4 \~ 0.5  | 中等重绘，主体保留，细节大改 | 换风格、改服装、改背景  |
| 0.6 \~ 0.7  | 大幅重绘，只留大体轮廓    | 草图转成品、线稿上色   |
| 0.85 \~ 1.0 | 基本等于重画         | 想要新构图就别用图生图了 |

同一个 seed 下反复试 denoise，比调提示词有效得多。建议先锁 0.45，跑一张看差多少，再一次 ±0.1 地挪。

## 节点清单

| 节点                                                            | 作用          | 本案例取值           |
| ------------------------------------------------------------- | ----------- | --------------- |
| [CheckpointLoaderSimple](/nodes/01/CheckpointLoaderSimple.md) | 底模          | 与出图风格匹配         |
| [LoadImage](/nodes/05/LoadImage.md)                           | 读原图         | 图片放 `input/` 目录 |
| [VAEEncode](/nodes/04/VAEEncode.md)                           | 图编码成 latent | 用底模自带 VAE       |
| [CLIPTextEncode](/nodes/03/CLIPTextEncode.md) ×2              | 提示词         | 描述**你想要的样子**    |
| [KSampler](/nodes/02/KSampler.md)                             | 采样          | `denoise` 0.45  |
| [VAEDecode](/nodes/04/VAEDecode.md)                           | 解码          | —               |
| [SaveImage](/nodes/05/SaveImage.md)                           | 存图          | —               |

**KSampler 其余参数**：`steps` 24、`cfg` 6.5、`sampler_name` `dpmpp_2m`、`scheduler` `karras`。因为不需要从零构建，步数可以比文生图略低。

## 提示词和文生图不一样

文生图的提示词是「无中生有」，图生图的提示词是「往哪儿改」。描述要指向变化的部分：

```
oil painting style, thick brush strokes, warm sunset light, detailed foliage
```

而不是把原图里已经有的东西再描述一遍 —— 那只会让模型重复强化已有内容，改不动。

## 常见坑

**出来和原图一模一样** —— `denoise` 太低了（低于 0.15 基本等于没跑），或者 `steps` 太少。

**出来和原图毫无关系** —— `denoise` 给成 1.0 了，这等于完全重画，原图信息被噪声淹没。

**尺寸变了** —— 检查有没有残留的 `EmptyLatentImage` 还在连着 `KSampler`，多个输入接同一个端口时以最后连的为准。

**颜色偏移严重** —— 原图是 sRGB 的 JPG 一般没问题，如果是带 CMYK 或 16 位通道的图，先在外部转成标准 8 位 RGB。

**接不上** —— `LoadImage` 要在 `input/` 目录里选图，直接拖拽图片进 ComfyUI 画布会自动放到 `input/`。

## 变体

- **只改局部**：用 [局部重绘案例](/cases/inpaint.md)，遮罩框住要改的区域，其余不动作。
- **低 denoise 修复**：老照片、模糊图用 0.3 左右重绘一遍，比锐化滤镜自然。
- **草图上色**：线稿给 0.65，提示词写清楚材质和颜色，是这个场景的常用组合。
