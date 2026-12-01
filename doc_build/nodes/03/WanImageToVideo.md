> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像到视频（Wan）（WanImageToVideo）

<div class="node-meta"><code>WanImageToVideo</code><span>model/conditioning/wan</span><span>角色：图像编码</span></div>

WanImageToVideo 节点为视频生成准备条件和潜在表示。它为视频创建一个空的潜在空间，并可选地结合起始图像和 CLIP 视觉输出以引导生成。正向和负向条件输入都会使用提供的图像和视觉数据进行更新。

## 参数

| 参数                       | 类型                 | 默认 / 范围           | 说明                                                                                            |
| ------------------------ | ------------------ | ----------------- | --------------------------------------------------------------------------------------------- |
| `positive`               | CONDITIONING · 条件  | —（连线输入）           | 正向条件，已使用图像和视觉数据更新                                                                             |
| `negative`               | CONDITIONING · 条件  | —（连线输入）           | 负向条件，已使用图像和视觉数据更新                                                                             |
| `vae`                    | VAE · 自编码器         | —（连线输入）           | 用于将图像编码到潜在空间的 VAE 模型                                                                          |
| `width`                  | INT                | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。                                                  |
| `height`                 | INT                | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                                                          |
| `length`                 | INT                | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                                                                 |
| `batch_size`             | INT                | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                                                                           |
| `clip_vision_output`（选填） | CLIP_VISION_OUTPUT | —（连线输入）           | 把提示词编码成条件的文本塔，必须与模型家族匹配。                                                                      |
| `start_image`（选填）        | IMAGE · 图像         | —（连线输入）           | 区间起始，可为负。                                                                                     |
| `ref_pad_image`（选填）      | IMAGE · 图像         | —（连线输入）           | 可选的参考图像，其首帧会替换帧序列的中性灰色填充。它会被调整到指定的 `width` 和 `height`，且仅使用批次中的第一张图像。仅在同时提供 `start_image` 时生效。 |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| negative | CONDITIONING | 条件  |
| latent   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

图生视频的核心节点，负责把「首帧图 + 文本条件」拼成采样器能用的输入。

输入五路：`positive` / `negative`（提示词）、`vae`、`start_image`（首帧）、`clip_vision_output`（WAN 2.2 这类模型需要）。

输出三路：**改写后的** positive / negative，以及已经编码好首帧的 `latent`。所以 `KSampler` 的输入全部来自它，不能再接原提示词 —— 接错不会报错，但首帧完全不生效。

`width` / `height` 决定输出尺寸（默认 832 × 480），`length` 是帧数（默认 81）。

## 端口与连线示意

![WanImageToVideo 端口与连线示意](/svg/WanImageToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[Wan22图像转视频潜变量](/nodes/03/Wan22ImageToVideoLatent.md) · [Wan首尾帧视频](/nodes/03/WanFirstLastFrameToVideo.md)
