> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# TripoSplat 条件编码（TripoSplatConditioning）

<div class="node-meta"><code>TripoSplatConditioning</code><span>model/conditioning/triposplat</span><span>角色：图像编码</span></div>

此节点使用 DINOv3 图像编码器和 Flux2 VAE 对输入图像进行编码，为 TripoSplat 模型生成正向和负向条件数据。它还会创建一个固定尺寸的噪声目标（latent 加相机数据），作为 KSampler 的起点。

## 参数

| 参数            | 类型                  | 默认 / 范围 | 说明                     |
| ------------- | ------------------- | ------- | ---------------------- |
| `clip_vision` | CLIP_VISION · 视觉编码器 | —（连线输入） | DINOv3 ViT-H/16+ 图像编码器 |
| `vae`         | VAE · 自编码器          | —（连线输入） | Flux2 VAE              |
| `image`       | IMAGE · 图像          | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| negative | CONDITIONING | 条件  |
| latent   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPVisionLoader
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip_vision`、`vae`、`image` 开始填就能跑起来。典型接法：`CLIPVisionLoader` → 本节点 → `KSampler.positive`。注意：图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 端口与连线示意

![TripoSplatConditioning 端口与连线示意](/svg/TripoSplatConditioning.svg)

## 实战提示

- 图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 同类节点

[TripoSplat 预处理图像](/nodes/03/TripoSplatPreprocessImage.md)
