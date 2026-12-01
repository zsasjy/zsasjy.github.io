> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MiniMax H3 图像转视频（MiniMaxH3ImageToVideo）

<div class="node-meta"><code>MiniMaxH3ImageToVideo</code><span>model/conditioning/minimax</span><span>角色：图像编码</span></div>

此节点准备使用 MiniMax H3 模型生成视频所需的 conditioning 和空 latent。它接收文本提示词，以及可选的视频首帧和/或尾帧图像，并将其转换为模型输入。关键帧图像会被调整尺寸、编码，并分别附加到视频开头和结尾的 conditioning 上。

## 参数

| 参数                | 类型           | 默认 / 范围           | 说明                                            |
| ----------------- | ------------ | ----------------- | --------------------------------------------- |
| `clip`            | CLIP · 文本编码器 | —（连线输入）           | 用于对提示词进行分词，并将关键帧图像编码为 conditioning 的 CLIP 模型。 |
| `vae`             | VAE · 自编码器   | —（连线输入）           | 当提供关键帧图像时，用于将关键帧图像编码到 latent 空间的 VAE 模型。      |
| `prompt`          | STRING       | 多行文本              | 文本提示内容。                                       |
| `width`           | INT          | 32 \~ 16384，步长 32 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。  |
| `height`          | INT          | 32 \~ 16384，步长 32 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。          |
| `length`          | INT          | 5 \~ 3600，步长 17   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                 |
| `first_frame`（选填） | IMAGE · 图像   | —（连线输入）           | —                                             |
| `last_frame`（选填）  | IMAGE · 图像   | —（连线输入）           | —                                             |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| LATENT   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`vae`、`prompt`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![MiniMaxH3ImageToVideo 端口与连线示意](/svg/MiniMaxH3ImageToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 同类节点

[为 MiniMax H3 添加引导](/nodes/03/MiniMaxH3AddGuide.md) · [MiniMax H3 参考转视频](/nodes/03/MiniMaxH3ReferenceToVideo.md)
