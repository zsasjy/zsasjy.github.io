> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanDancerVideo（WanDancerVideo）

<div class="node-meta"><code>WanDancerVideo</code><span>model/conditioning/wan/dancer</span><span>角色：条件修饰</span></div>

WanDancerVideo 节点为使用 WanDancer 模型的视频生成准备 conditioning 数据和空的 latent 张量。它将可选的起始图像、遮罩、CLIP vision 嵌入和音频特征附加到正向和负向 conditioning 上，以便它们能够引导生成的视频。

## 参数

| 参数                           | 类型                   | 默认 / 范围           | 说明                                           |
| ---------------------------- | -------------------- | ----------------- | -------------------------------------------- |
| `positive`                   | CONDITIONING · 条件    | —（连线输入）           | 你希望出现的内容，来自 CLIPTextEncode。                  |
| `negative`                   | CONDITIONING · 条件    | —（连线输入）           | 你不希望出现的内容，CFG>1 时才生效。                        |
| `vae`                        | VAE · 自编码器           | —（连线输入）           | 用于将起始图像编码到潜在空间的 VAE。                         |
| `width`                      | INT                  | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`                     | INT                  | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`                     | INT                  | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `clip_vision_output`（选填）     | CLIP_VISION_OUTPUT   | —（连线输入）           | 把提示词编码成条件的文本塔，必须与模型家族匹配。                     |
| `clip_vision_output_ref`（选填） | CLIP_VISION_OUTPUT   | —（连线输入）           | 把提示词编码成条件的文本塔，必须与模型家族匹配。                     |
| `start_image`（选填）            | IMAGE · 图像           | —（连线输入）           | 区间起始，可为负。                                    |
| `mask`（选填）                   | MASK · 遮罩            | —（连线输入）           | 白色区域参与运算。                                    |
| `audio_encoder_output`（选填）   | AUDIO_ENCODER_OUTPUT | —（连线输入）           | AUDIO 波形数据。                                  |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| negative | CONDITIONING | 条件  |
| latent   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WanDancerVideo 端口与连线示意](/svg/WanDancerVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[WanDancerEncodeAudio](/nodes/03/WanDancerEncodeAudio.md)
