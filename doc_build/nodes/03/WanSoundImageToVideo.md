> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像到视频（WanSound）（WanSoundImageToVideo）

<div class="node-meta"><code>WanSoundImageToVideo</code><span>model/conditioning/wan/sound</span><span>角色：图像编码</span></div>

WanSoundImageToVideo 节点为 Wan 声音到视频生成准备条件化信息和一个空的 latent 视频张量。它可以选择性地整合音频编码、参考图像、控制视频和运动参考，以引导生成的视频。

## 参数

| 参数                         | 类型                   | 默认 / 范围           | 说明                                                                      |
| -------------------------- | -------------------- | ----------------- | ----------------------------------------------------------------------- |
| `positive`                 | CONDITIONING · 条件    | —（连线输入）           | 处理后的正向条件化数据，已针对视频生成进行修改；当提供相应可选输入时，会包含音频嵌入、参考 latent、运动参考和控制视频条件化       |
| `negative`                 | CONDITIONING · 条件    | —（连线输入）           | 处理后的负向条件化数据，已针对视频生成进行修改；当提供相应可选输入时，会包含音频嵌入（设置为零）、参考 latent、运动参考和控制视频条件化 |
| `vae`                      | VAE · 自编码器           | —（连线输入）           | 用于将参考图像、运动参考和控制视频帧编码为 latent 表示的 VAE 模型                                 |
| `width`                    | INT                  | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。                            |
| `height`                   | INT                  | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                                    |
| `length`                   | INT                  | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                                           |
| `batch_size`               | INT                  | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                                                     |
| `audio_encoder_output`（选填） | AUDIO_ENCODER_OUTPUT | —（连线输入）           | AUDIO 波形数据。                                                             |
| `ref_image`（选填）            | IMAGE · 图像           | —（连线输入）           | —                                                                       |
| `control_video`（选填）        | IMAGE · 图像           | —（连线输入）           | —                                                                       |
| `ref_motion`（选填）           | IMAGE · 图像           | —（连线输入）           | —                                                                       |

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

![WanSoundImageToVideo 端口与连线示意](/svg/WanSoundImageToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[图像到视频扩展（WanSound）](/nodes/03/WanSoundImageToVideoExtend.md)
