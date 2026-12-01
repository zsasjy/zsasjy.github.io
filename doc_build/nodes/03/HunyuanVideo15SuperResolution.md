> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Hunyuan Video 15超分辨率（HunyuanVideo15SuperResolution）

<div class="node-meta"><code>HunyuanVideo15SuperResolution</code><span>model/conditioning/hunyuan video</span><span>角色：图像编码</span></div>

HunyuanVideo15SuperResolution 节点为视频超分辨率过程准备条件数据。它接收视频的潜在表示，并可选择接收起始图像，然后将它们与噪声增强和 CLIP 视觉数据一起打包成一种格式，供模型生成更高分辨率的输出。

## 参数

| 参数                       | 类型                 | 默认 / 范围            | 说明                                                        |
| ------------------------ | ------------------ | ------------------ | --------------------------------------------------------- |
| `positive`               | CONDITIONING · 条件  | —（连线输入）            | 你希望出现的内容，来自 CLIPTextEncode。                               |
| `negative`               | CONDITIONING · 条件  | —（连线输入）            | 你不希望出现的内容，CFG>1 时才生效。                                     |
| `latent`                 | LATENT · 潜空间       | —（连线输入）            | 输入潜在变量保持不变地传递。                                            |
| `noise_augmentation`     | FLOAT              | 0.0 \~ 1.0，步长 0.01 | 需接入 RandomNoise / DisableNoise 等噪声节点，自定义采样流程必填。           |
| `vae`（选填）                | VAE · 自编码器         | —（连线输入）            | 用于对可选的 `start_image` 进行编码的 VAE。如果提供了 `start_image`，则为必填项。 |
| `start_image`（选填）        | IMAGE · 图像         | —（连线输入）            | 区间起始，可为负。                                                 |
| `clip_vision_output`（选填） | CLIP_VISION_OUTPUT | —（连线输入）            | 把提示词编码成条件的文本塔，必须与模型家族匹配。                                  |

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

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`latent` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 端口与连线示意

![HunyuanVideo15SuperResolution 端口与连线示意](/svg/HunyuanVideo15SuperResolution.svg)

## 实战提示

- 图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 同类节点

[图像到视频（Hunyuan）](/nodes/03/HunyuanImageToVideo.md) · [HunyuanRefinerLatent](/nodes/03/HunyuanRefinerLatent.md) · [图像到视频（Hunyuan Video 15 ）](/nodes/03/HunyuanVideo15ImageToVideo.md) · [文本编码（Hunyuan视频_图像到视频）](/nodes/03/TextEncodeHunyuanVideo_ImageToVideo.md)
