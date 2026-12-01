> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Wan22图像转视频潜变量（Wan22ImageToVideoLatent）

<div class="node-meta"><code>Wan22ImageToVideoLatent</code><span>model/conditioning/wan</span><span>角色：图像编码</span></div>

Wan22ImageToVideoLatent 从图像创建视频潜表示。它生成具有指定宽度、高度、帧长度和批次大小的空白视频潜空间，并且可选地将起始图像序列编码到视频潜空间的开头帧中。当提供起始图像时，该节点将其编码到潜空间中，并创建相应的噪声掩码，用于标记生成过程中应被去噪的区域。

## 参数

| 参数                | 类型         | 默认 / 范围           | 说明                                           |
| ----------------- | ---------- | ----------------- | -------------------------------------------- |
| `vae`             | VAE · 自编码器 | —（连线输入）           | 用于将起始图像编码到潜空间中的 VAE 模型                       |
| `width`           | INT        | 32 \~ 16384，步长 32 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`          | INT        | 32 \~ 16384，步长 32 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`          | INT        | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `batch_size`      | INT        | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                          |
| `start_image`（选填） | IMAGE · 图像 | —（连线输入）           | 区间起始，可为负。                                    |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：VAELoader / CheckpointLoaderSimple
- **下游**：VAEDecode / 下一段采样
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `vae`、`width`（1280）、`height`（704） 开始填就能跑起来。典型接法：`VAELoader` → 本节点 → `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![Wan22ImageToVideoLatent 端口与连线示意](/svg/Wan22ImageToVideoLatent.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[Wan首尾帧视频](/nodes/03/WanFirstLastFrameToVideo.md) · [图像到视频（Wan）](/nodes/03/WanImageToVideo.md)
