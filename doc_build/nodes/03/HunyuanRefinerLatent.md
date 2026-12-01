> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# HunyuanRefinerLatent（HunyuanRefinerLatent）

<div class="node-meta"><code>HunyuanRefinerLatent</code><span>model/conditioning/hunyuan video</span><span>角色：条件修饰</span></div>

HunyuanRefinerLatent 节点为 Hunyuan 视频精炼过程准备 conditioning 和 latent 数据。它将输入的 latent 图像数据附加到正向和负向 conditioning 上，对其应用噪声增强值，并创建一个新的、填充为零的、具有 32 个通道的 latent，以供进一步处理。

## 参数

| 参数                   | 类型                | 默认 / 范围            | 说明                                                    |
| -------------------- | ----------------- | ------------------ | ----------------------------------------------------- |
| `positive`           | CONDITIONING · 条件 | —（连线输入）            | 你希望出现的内容，来自 CLIPTextEncode。                           |
| `negative`           | CONDITIONING · 条件 | —（连线输入）            | 你不希望出现的内容，CFG>1 时才生效。                                 |
| `latent`             | LATENT · 潜空间      | —（连线输入）            | 潜在表示输入，用作 conditioning 的 latent 图像数据，并定义输出 latent 的维度 |
| `noise_augmentation` | FLOAT             | 0.0 \~ 1.0，步长 0.01 | 需接入 RandomNoise / DisableNoise 等噪声节点，自定义采样流程必填。       |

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

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`latent` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![HunyuanRefinerLatent 端口与连线示意](/svg/HunyuanRefinerLatent.svg)

## 同类节点

[图像到视频（Hunyuan）](/nodes/03/HunyuanImageToVideo.md) · [图像到视频（Hunyuan Video 15 ）](/nodes/03/HunyuanVideo15ImageToVideo.md) · [Hunyuan Video 15超分辨率](/nodes/03/HunyuanVideo15SuperResolution.md) · [文本编码（Hunyuan视频_图像到视频）](/nodes/03/TextEncodeHunyuanVideo_ImageToVideo.md)
