> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Wan动画转视频（WanAnimateToVideo）

<div class="node-meta"><code>WanAnimateToVideo</code><span>model/conditioning/wan/animate</span><span>角色：条件修饰</span></div>

WanAnimateToVideo 节点用于准备 conditioning 数据和初始 latent，以使用 Wan 生成动画视频，输入包括参考图像、姿态、人脸、背景以及可选的前一个块的运动。它还支持通过读取和更新 `video_frame_offset` 值来分块生成长视频。该节点标记为实验性。

## 参数

| 参数                           | 类型                 | 默认 / 范围           | 说明                                           |
| ---------------------------- | ------------------ | ----------------- | -------------------------------------------- |
| `positive`                   | CONDITIONING · 条件  | —（连线输入）           | 你希望出现的内容，来自 CLIPTextEncode。                  |
| `negative`                   | CONDITIONING · 条件  | —（连线输入）           | 你不希望出现的内容，CFG>1 时才生效。                        |
| `vae`                        | VAE · 自编码器         | —（连线输入）           | 用于将图像和视频输入编码到潜在空间的 VAE 模型。                   |
| `width`                      | INT                | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`                     | INT                | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`                     | INT                | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `batch_size`                 | INT                | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                          |
| `continue_motion_max_frames` | INT                | 1 \~ 16384，步长 4   | —                                            |
| `video_frame_offset`         | INT                | 0 \~ 16384        | 视频对象，含帧序列与音频轨。                               |
| `clip_vision_output`（选填）     | CLIP_VISION_OUTPUT | —（连线输入）           | 把提示词编码成条件的文本塔，必须与模型家族匹配。                     |
| `reference_image`（选填）        | IMAGE · 图像         | —（连线输入）           | —                                            |
| `face_video`（选填）             | IMAGE · 图像         | —（连线输入）           | —                                            |
| `pose_video`（选填）             | IMAGE · 图像         | —（连线输入）           | —                                            |
| `background_video`（选填）       | IMAGE · 图像         | —（连线输入）           | —                                            |
| `character_mask`（选填）         | MASK · 遮罩          | —（连线输入）           | —                                            |
| `continue_motion`（选填）        | IMAGE · 图像         | —（连线输入）           | —                                            |

## 输出

| 输出                 | 类型           | 说明  |
| ------------------ | ------------ | --- |
| positive           | CONDITIONING | 条件  |
| negative           | CONDITIONING | 条件  |
| latent             | LATENT       | 潜空间 |
| trim_latent        | INT          | 整数  |
| trim_image         | INT          | 整数  |
| video_frame_offset | INT          | 整数  |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WanAnimateToVideo 端口与连线示意](/svg/WanAnimateToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[WanAnimate2Cache](/nodes/03/WanAnimate2Cache.md) · [WanAnimate2ToVideo](/nodes/03/WanAnimate2ToVideo.md)
