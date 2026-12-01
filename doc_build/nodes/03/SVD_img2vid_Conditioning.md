> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SVD_img2vid条件（SVD_img2vid_Conditioning）

<div class="node-meta"><code>SVD_img2vid_Conditioning</code><span>model/conditioning/stable video</span><span>角色：图像编码</span></div>

SVD_img2vid_Conditioning 节点用于准备基于 Stable Video Diffusion 的视频生成条件数据。它接收初始图像，通过 CLIP 视觉编码器和 VAE 编码器进行处理，生成正负条件对，以及用于视频生成的空潜在空间。该节点设置了控制生成视频中运动量、帧率和增强级别的必要参数。

## 参数

| 参数                   | 类型                  | 默认 / 范围             | 说明                                           |
| -------------------- | ------------------- | ------------------- | -------------------------------------------- |
| `clip_vision`        | CLIP_VISION · 视觉编码器 | —（连线输入）             | 把参考图编码成视觉嵌入。                                 |
| `init_image`         | IMAGE · 图像          | —（连线输入）             | —                                            |
| `vae`                | VAE · 自编码器          | —（连线输入）             | 用于将图像编码到潜在空间的 VAE 模型                         |
| `width`              | INT                 | 16 \~ 16384，步长 8    | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`             | INT                 | 16 \~ 16384，步长 8    | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `video_frames`       | INT                 | 1 \~ 4096           | 视频对象，含帧序列与音频轨。                               |
| `motion_bucket_id`   | INT                 | 1 \~ 1023           | —                                            |
| `fps`                | INT                 | 1 \~ 1024           | 每秒帧数，决定视频播放速度与时长。                            |
| `augmentation_level` | FLOAT               | 0.0 \~ 10.0，步长 0.01 | —                                            |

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

![SVD_img2vid_Conditioning 端口与连线示意](/svg/SVD_img2vid_Conditioning.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 图生图记得把降噪强度调低于 1，否则等于完全重绘。
