> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像到视频（Hunyuan）（HunyuanImageToVideo）

<div class="node-meta"><code>HunyuanImageToVideo</code><span>model/conditioning/hunyuan video</span><span>角色：图像编码</span></div>

HunyuanImageToVideo 节点使用 Hunyuan 视频模型将图像转换为视频潜在表示。它接收条件输入和可选的起始图像，生成视频潜在表示，这些潜在表示可由视频生成模型进一步处理。该节点支持不同的引导类型，用于控制起始图像如何影响视频生成过程。

## 参数

| 参数                | 类型                | 默认 / 范围                         | 说明                                           |
| ----------------- | ----------------- | ------------------------------- | -------------------------------------------- |
| `positive`        | CONDITIONING · 条件 | —（连线输入）                         | 当提供 start_image 时，应用了图像引导的修改后的正向条件           |
| `vae`             | VAE · 自编码器        | —（连线输入）                         | 用于将图像编码到潜在空间的 VAE 模型                         |
| `width`           | INT               | 16 \~ 16384，步长 16               | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`          | INT               | 16 \~ 16384，步长 16               | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`          | INT               | 1 \~ 16384，步长 4                 | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `batch_size`      | INT               | 1 \~ 4096                       | 一次生成的图片数量，显存占用线性增长。                          |
| `guidance_type`   | COMBO             | v1 (concat)、v2 (replace)、custom | Flux 专用，dev 模型 2.5-4.0，越高越贴提示词。              |
| `start_image`（选填） | IMAGE · 图像        | —（连线输入）                         | 区间起始，可为负。                                    |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| latent   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`vae`、`width`（848） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![HunyuanImageToVideo 端口与连线示意](/svg/HunyuanImageToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[HunyuanRefinerLatent](/nodes/03/HunyuanRefinerLatent.md) · [图像到视频（Hunyuan Video 15 ）](/nodes/03/HunyuanVideo15ImageToVideo.md) · [Hunyuan Video 15超分辨率](/nodes/03/HunyuanVideo15SuperResolution.md) · [文本编码（Hunyuan视频_图像到视频）](/nodes/03/TextEncodeHunyuanVideo_ImageToVideo.md)
