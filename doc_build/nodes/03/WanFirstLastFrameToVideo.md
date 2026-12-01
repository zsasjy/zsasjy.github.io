> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Wan首尾帧视频（WanFirstLastFrameToVideo）

<div class="node-meta"><code>WanFirstLastFrameToVideo</code><span>model/conditioning/wan</span><span>角色：图像编码</span></div>

WanFirstLastFrameToVideo 节点通过将起始帧和结束帧与文本提示组合，为视频生成准备条件。它将帧图像编码到潜在空间中，创建一个掩码来告诉视频模型哪些帧是已知的，并在提供 CLIP 视觉特征时附加这些特征。该节点输出更新后的正向和负向条件，以及一个定义待生成视频大小和长度的空潜在变量。

## 参数

| 参数                            | 类型                 | 默认 / 范围           | 说明                                           |
| ----------------------------- | ------------------ | ----------------- | -------------------------------------------- |
| `positive`                    | CONDITIONING · 条件  | —（连线输入）           | 你希望出现的内容，来自 CLIPTextEncode。                  |
| `negative`                    | CONDITIONING · 条件  | —（连线输入）           | 你不希望出现的内容，CFG>1 时才生效。                        |
| `vae`                         | VAE · 自编码器         | —（连线输入）           | 用于将组合后的帧图像编码到潜在空间的 VAE 模型。                   |
| `width`                       | INT                | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`                      | INT                | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`                      | INT                | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `batch_size`                  | INT                | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                          |
| `clip_vision_start_image`（选填） | CLIP_VISION_OUTPUT | —（连线输入）           | 把提示词编码成条件的文本塔，必须与模型家族匹配。                     |
| `clip_vision_end_image`（选填）   | CLIP_VISION_OUTPUT | —（连线输入）           | 把提示词编码成条件的文本塔，必须与模型家族匹配。                     |
| `start_image`（选填）             | IMAGE · 图像         | —（连线输入）           | 区间起始，可为负。                                    |
| `end_image`（选填）               | IMAGE · 图像         | —（连线输入）           | 区间结束，不含。                                     |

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

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WanFirstLastFrameToVideo 端口与连线示意](/svg/WanFirstLastFrameToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[Wan22图像转视频潜变量](/nodes/03/Wan22ImageToVideoLatent.md) · [图像到视频（Wan）](/nodes/03/WanImageToVideo.md)
