> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# BerniniConditioning（BerniniConditioning）

<div class="node-meta"><code>BerniniConditioning</code><span>model/conditioning/bernini</span><span>角色：图像编码</span></div>

BerniniConditioning 节点为 Wan2.2-A14B 模型准备视频和图像条件数据。它使用提供的 VAE 对源视频、参考视频和参考图像进行编码，然后将它们作为上下文令牌附加到条件数据中。任务将根据连接的输入自动推断。

## 参数

| 参数                     | 类型                | 默认 / 范围          | 说明                                           |
| ---------------------- | ----------------- | ---------------- | -------------------------------------------- |
| `positive`             | CONDITIONING · 条件 | —（连线输入）          | 附加了上下文潜变量的正向条件数据                             |
| `negative`             | CONDITIONING · 条件 | —（连线输入）          | 附加了上下文潜变量的负向条件数据                             |
| `vae`                  | VAE · 自编码器        | —（连线输入）          | 用于编码视频和图像输入的 VAE 模型                          |
| `width`                | INT               | 16 \~ 8192，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`               | INT               | 16 \~ 8192，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`               | INT               | 1 \~ 8192，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `batch_size`           | INT               | 1 \~ 4096        | 一次生成的图片数量，显存占用线性增长。                          |
| `source_video`（选填）     | IMAGE · 图像        | —（连线输入）          | 提供内容的一方。                                     |
| `reference_video`（选填）  | IMAGE · 图像        | —（连线输入）          | —                                            |
| `reference_images`（选填） | COMFY_AUTOGROW_V3 | —（连线输入）          | —                                            |
| `ref_max_size`（选填）     | INT               | 16 \~ 8192，步长 16 | —                                            |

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

![BerniniConditioning 端口与连线示意](/svg/BerniniConditioning.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
