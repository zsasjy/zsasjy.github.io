> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像到视频扩展（WanSound）（WanSoundImageToVideoExtend）

<div class="node-meta"><code>WanSoundImageToVideoExtend</code><span>model/conditioning/wan/sound</span><span>角色：图像编码</span></div>

WanSoundImageToVideoExtend 节点用于扩展现有的视频潜在变量，生成额外帧，并可选择由音频、参考图像和控制视频引导。它以起始视频潜在变量为基础，生成更长的视频序列，并利用所提供的条件和音频线索来影响新内容。

## 参数

| 参数                         | 类型                   | 默认 / 范围         | 说明                            |
| -------------------------- | -------------------- | --------------- | ----------------------------- |
| `positive`                 | CONDITIONING · 条件    | —（连线输入）         | 你希望出现的内容，来自 CLIPTextEncode。   |
| `negative`                 | CONDITIONING · 条件    | —（连线输入）         | 你不希望出现的内容，CFG>1 时才生效。         |
| `vae`                      | VAE · 自编码器           | —（连线输入）         | 用于将参考图像和控制视频编码到潜在空间的变分自编码器    |
| `length`                   | INT                  | 1 \~ 16384，步长 4 | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。 |
| `video_latent`             | LATENT · 潜空间         | —（连线输入）         | 视频对象，含帧序列与音频轨。                |
| `audio_encoder_output`（选填） | AUDIO_ENCODER_OUTPUT | —（连线输入）         | AUDIO 波形数据。                   |
| `ref_image`（选填）            | IMAGE · 图像           | —（连线输入）         | —                             |
| `control_video`（选填）        | IMAGE · 图像           | —（连线输入）         | —                             |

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

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 端口与连线示意

![WanSoundImageToVideoExtend 端口与连线示意](/svg/WanSoundImageToVideoExtend.svg)

## 实战提示

- 图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 同类节点

[图像到视频（WanSound）](/nodes/03/WanSoundImageToVideo.md)
