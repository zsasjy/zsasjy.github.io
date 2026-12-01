> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanMove轨道到视频（WanMoveTrackToVideo）

<div class="node-meta"><code>WanMoveTrackToVideo</code><span>model/conditioning/wan/move</span><span>角色：图像编码</span></div>

WanMoveTrackToVideo 节点为视频生成准备 conditioning 和潜在空间数据，并整合可选的运动跟踪信息。它将起始图像序列编码为潜在表示，并可融合来自对象轨迹的位置数据，以引导生成视频中的运动。该节点输出修改后的 positive 和 negative conditioning，以及一个可供视频模型使用的空潜在张量。

## 参数

| 参数                       | 类型                 | 默认 / 范围              | 说明                                           |
| ------------------------ | ------------------ | -------------------- | -------------------------------------------- |
| `positive`               | CONDITIONING · 条件  | —（连线输入）              | 你希望出现的内容，来自 CLIPTextEncode。                  |
| `negative`               | CONDITIONING · 条件  | —（连线输入）              | 你不希望出现的内容，CFG>1 时才生效。                        |
| `vae`                    | VAE · 自编码器         | —（连线输入）              | 用于将起始图像编码到潜在空间中的 VAE 模型。                     |
| `strength`               | FLOAT              | 0.0 \~ 100.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                  |
| `width`                  | INT                | 16 \~ 16384，步长 16    | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`                 | INT                | 16 \~ 16384，步长 16    | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`                 | INT                | 1 \~ 16384，步长 4      | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `batch_size`             | INT                | 1 \~ 4096            | 一次生成的图片数量，显存占用线性增长。                          |
| `start_image`            | IMAGE · 图像         | —（连线输入）              | 区间起始，可为负。                                    |
| `tracks`（选填）             | TRACKS             | —（连线输入）              | —                                            |
| `clip_vision_output`（选填） | CLIP_VISION_OUTPUT | —（连线输入）              | 把提示词编码成条件的文本塔，必须与模型家族匹配。                     |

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

![WanMoveTrackToVideo 端口与连线示意](/svg/WanMoveTrackToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[生成轨道](/nodes/03/GenerateTracks.md) · [WanMove合并轨道](/nodes/03/WanMoveConcatTrack.md) · [WanMove坐标到轨道](/nodes/03/WanMoveTracksFromCoords.md) · [WanMove预览轨道](/nodes/03/WanMoveVisualizeTracks.md) · [WanTrack视频](/nodes/03/WanTrackToVideo.md)
