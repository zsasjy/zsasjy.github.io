> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像到视频（Kandinsky5）（Kandinsky5ImageToVideo）

<div class="node-meta"><code>Kandinsky5ImageToVideo</code><span>model/conditioning/kandinsky</span><span>角色：图像编码</span></div>

Kandinsky5ImageToVideo 节点使用 Kandinsky 模型为视频生成准备条件数据和 latent 数据。它会创建按请求的 `width`、`height`、`length` 和 `batch_size` 设定尺寸的空视频 latent，并且可以选择性地对起始图像进行编码，通过更新 `positive` 和 `negative` 条件数据来引导生成视频的初始帧。

## 参数

| 参数                | 类型                | 默认 / 范围           | 说明                                              |
| ----------------- | ----------------- | ----------------- | ----------------------------------------------- |
| `positive`        | CONDITIONING · 条件 | —（连线输入）           | 修改后的正向条件数据，当提供 `start_image` 时，会使用编码后的起始图像数据更新。 |
| `negative`        | CONDITIONING · 条件 | —（连线输入）           | 修改后的负向条件数据，当提供 `start_image` 时，会使用编码后的起始图像数据更新。 |
| `vae`             | VAE · 自编码器        | —（连线输入）           | 用于将可选起始图像编码到潜空间的 VAE 模型。                        |
| `width`           | INT               | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。    |
| `height`          | INT               | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。            |
| `length`          | INT               | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                   |
| `batch_size`      | INT               | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                             |
| `start_image`（选填） | IMAGE · 图像        | —（连线输入）           | 区间起始，可为负。                                       |

## 输出

| 输出          | 类型           | 说明  |
| ----------- | ------------ | --- |
| positive    | CONDITIONING | 条件  |
| negative    | CONDITIONING | 条件  |
| latent      | LATENT       | 潜空间 |
| cond_latent | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![Kandinsky5ImageToVideo 端口与连线示意](/svg/Kandinsky5ImageToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[CLIP文本编码（Kandinsky5）](/nodes/03/CLIPTextEncodeKandinsky5.md)
