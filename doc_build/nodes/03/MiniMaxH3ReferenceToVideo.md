> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MiniMax H3 参考转视频（MiniMaxH3ReferenceToVideo）

<div class="node-meta"><code>MiniMaxH3ReferenceToVideo</code><span>model/conditioning/minimax</span><span>角色：条件编码</span></div>

MiniMax H3 Reference to Video 创建 MiniMax H3 参考视频生成所需的文本条件化数据和空音频-视频 latent。您需要提供提示词，以及可选的参考图像、视频和音频片段，节点会将这些参考编码为模型在生成时可以使用的条件化数据。提示词通过 `、` 和 \`\` 标签引用这些参考。

## 参数

| 参数                     | 类型                | 默认 / 范围           | 说明                                           |
| ---------------------- | ----------------- | ----------------- | -------------------------------------------- |
| `clip`                 | CLIP · 文本编码器      | —（连线输入）           | 用于对提示词进行分词，并将参考媒体编码为条件化 token 的 CLIP 模型。     |
| `prompt`               | STRING            | 多行文本              | 文本提示内容。                                      |
| `width`                | INT               | 32 \~ 16384，步长 32 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`               | INT               | 32 \~ 16384，步长 32 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`               | INT               | 5 \~ 3600，步长 17   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `ref_image_size`       | COMBO             | match、max         | —                                            |
| `vae`（选填）              | VAE · 自编码器        | —（连线输入）           | 视频 VAE。没有它时，参考图像/视频只会对文本编码器进行条件化。            |
| `audio_vae`（选填）        | VAE · 自编码器        | —（连线输入）           | 音频 VAE。没有它时，参考音频只会对文本编码器进行条件化。               |
| `ref_images`（选填）       | COMFY_AUTOGROW_V3 | —（连线输入）           | —                                            |
| `ref_videos`（选填）       | COMFY_AUTOGROW_V3 | —（连线输入）           | —                                            |
| `ref_video_audios`（选填） | COMFY_AUTOGROW_V3 | —（连线输入）           | —                                            |
| `ref_audios`（选填）       | COMFY_AUTOGROW_V3 | —（连线输入）           | —                                            |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| LATENT   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`prompt`（多行文本）、`width`（1344） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![MiniMaxH3ReferenceToVideo 端口与连线示意](/svg/MiniMaxH3ReferenceToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[为 MiniMax H3 添加引导](/nodes/03/MiniMaxH3AddGuide.md) · [MiniMax H3 图像转视频](/nodes/03/MiniMaxH3ImageToVideo.md)
