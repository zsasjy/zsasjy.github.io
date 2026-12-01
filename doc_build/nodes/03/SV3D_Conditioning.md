> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SV3D条件（SV3D_Conditioning）

<div class="node-meta"><code>SV3D_Conditioning</code><span>model/conditioning/stable video 3d</span><span>角色：图像编码</span></div>

SV3D_Conditioning 使用 SV3D 模型为 3D 视频生成准备条件数据。它接收一张初始图像，并通过 CLIP vision 和 VAE 编码器对其进行处理，从而创建正向和负向条件数据，以及一个 latent 表示。该节点会根据指定的视频帧数，生成用于多帧视频生成的相机仰角和方位角序列。

## 参数

| 参数             | 类型                  | 默认 / 范围              | 说明                                           |
| -------------- | ------------------- | -------------------- | -------------------------------------------- |
| `clip_vision`  | CLIP_VISION · 视觉编码器 | —（连线输入）              | 把参考图编码成视觉嵌入。                                 |
| `init_image`   | IMAGE · 图像          | —（连线输入）              | —                                            |
| `vae`          | VAE · 自编码器          | —（连线输入）              | 用于将图像编码到 latent 空间的 VAE 模型                   |
| `width`        | INT                 | 16 \~ 16384，步长 8     | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`       | INT                 | 16 \~ 16384，步长 8     | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `video_frames` | INT                 | 1 \~ 4096            | 视频对象，含帧序列与音频轨。                               |
| `elevation`    | FLOAT               | -90.0 \~ 90.0，步长 0.1 | 相机上下俯仰角度。                                    |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| negative | CONDITIONING | 条件  |
| latent   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPVisionLoader
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip_vision`、`init_image`、`vae` 开始填就能跑起来。典型接法：`CLIPVisionLoader` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![SV3D_Conditioning 端口与连线示意](/svg/SV3D_Conditioning.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 图生图记得把降噪强度调低于 1，否则等于完全重绘。
