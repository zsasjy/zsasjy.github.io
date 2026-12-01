> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanTrack视频（WanTrackToVideo）

<div class="node-meta"><code>WanTrackToVideo</code><span>model/conditioning/wan/move</span><span>角色：图像编码</span></div>

WanTrackToVideo 节点通过处理轨迹点并生成相应的视频帧，将运动跟踪数据转换为视频序列。它以跟踪坐标作为输入，生成可用于视频生成的视频条件（conditioning）和潜在（latent）表示。当未提供轨迹时，它会回退到标准的图像到视频转换。

## 参数

| 参数                       | 类型                 | 默认 / 范围              | 说明                                                          |
| ------------------------ | ------------------ | -------------------- | ----------------------------------------------------------- |
| `positive`               | CONDITIONING · 条件  | —（连线输入）              | 你希望出现的内容，来自 CLIPTextEncode。                                 |
| `negative`               | CONDITIONING · 条件  | —（连线输入）              | 你不希望出现的内容，CFG>1 时才生效。                                       |
| `vae`                    | VAE · 自编码器         | —（连线输入）              | 用于编码和解码的 VAE 模型                                             |
| `tracks`                 | STRING             | 多行文本                 | JSON 格式的跟踪数据，以多行字符串形式表示（默认：`"[]"`）。每条轨迹会被填充或截断至固定长度 121 个点。 |
| `width`                  | INT                | 16 \~ 16384，步长 16    | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。                |
| `height`                 | INT                | 16 \~ 16384，步长 16    | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                        |
| `length`                 | INT                | 1 \~ 16384，步长 4      | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                               |
| `batch_size`             | INT                | 1 \~ 4096            | 一次生成的图片数量，显存占用线性增长。                                         |
| `temperature`            | FLOAT              | 1.0 \~ 1000.0，步长 0.1 | 暖冷倾向，越高越暖。                                                  |
| `topk`                   | INT                | 1 \~ 10              | 运动修补的 Top-k 值（默认：2）                                         |
| `start_image`            | IMAGE · 图像         | —（连线输入）              | 区间起始，可为负。                                                   |
| `clip_vision_output`（选填） | CLIP_VISION_OUTPUT | —（连线输入）              | 把提示词编码成条件的文本塔，必须与模型家族匹配。                                    |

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

![WanTrackToVideo 端口与连线示意](/svg/WanTrackToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[生成轨道](/nodes/03/GenerateTracks.md) · [WanMove合并轨道](/nodes/03/WanMoveConcatTrack.md) · [WanMove轨道到视频](/nodes/03/WanMoveTrackToVideo.md) · [WanMove坐标到轨道](/nodes/03/WanMoveTracksFromCoords.md) · [WanMove预览轨道](/nodes/03/WanMoveVisualizeTracks.md)
