> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanAnimate2ToVideo（WanAnimate2ToVideo）

<div class="node-meta"><code>WanAnimate2ToVideo</code><span>model/conditioning/wan/animate</span><span>角色：图像编码</span></div>

WanAnimate2ToVideo 通过将参考图像中的人物的面部表情、身体动作和手势从单独的姿态视频中转移，从而对参考图像中的人物进行动画化。它构建条件数据以及一个起始潜在表示，供视频生成采样器用于创建动画。

## 参数

| 参数                            | 类型                 | 默认 / 范围             | 说明                                                                          |
| ----------------------------- | ------------------ | ------------------- | --------------------------------------------------------------------------- |
| `positive`                    | CONDITIONING · 条件  | —（连线输入）             | 用于采样的正向条件，附带了参考图像、掩码和可选姿态数据。                                                |
| `negative`                    | CONDITIONING · 条件  | —（连线输入）             | 用于采样的负向条件，附带了相同的参考图像、掩码和可选姿态数据。                                             |
| `vae`                         | VAE · 自编码器         | —（连线输入）             | 用于将参考图像和视频帧编码到潜在空间中的 VAE。                                                   |
| `width`                       | INT                | 16 \~ 16384，步长 16   | 输出视频宽度（像素）。（默认值：832）                                                        |
| `height`                      | INT                | 16 \~ 16384，步长 16   | 输出视频高度（像素）。（默认值：480）                                                        |
| `length`                      | INT                | 1 \~ 16384，步长 4     | 要生成的帧数。（默认值：81）                                                             |
| `batch_size`                  | INT                | 1 \~ 4096           | 同时生成的视频数量。（默认值：1）                                                           |
| `video_frame_offset`          | INT                | 0 \~ 16384          | 在姿态视频中向前跳过的帧数；等于调整后的输入偏移量加上已生成的帧数。                                          |
| `pose_strength`               | FLOAT              | 0.0 \~ 10.0，步长 0.01 | 缩放姿态视频对运动的影响程度。1.0 为训练时的行为；低于此值会减弱遵循程度，高于此值会增强。0.0 会使其静音，但不会完全移除。 （默认值：1.0） |
| `pose_start_percent`          | FLOAT              | 0.0 \~ 1.0，步长 0.01  | 姿态影响开始的采样百分比。在该窗口之外，姿态分支被完全跳过，这也会加速这些步骤。（默认值：0.0）                           |
| `pose_end_percent`            | FLOAT              | 0.0 \~ 1.0，步长 0.01  | 姿态影响结束的采样百分比。运动通常在早期就已确立，因此例如 0.7 可以在保持编排的同时放宽精细细节。（默认值：1.0）                |
| `reference_image_strength`    | FLOAT              | 0.0 \~ 10.0，步长 0.01 | 缩放生成帧对参考图像潜在帧的注意力强度。低于 1.0 会放宽身份/外观遵循度（例如允许提示重新造型），高于此值则会防止漂移而收紧。（默认值：1.0）  |
| `reference_image`（选填）         | IMAGE · 图像         | —（连线输入）             | 要制作动画的人物。如果省略，则使用黑色图像。                                                      |
| `pose_video`（选填）              | IMAGE · 图像         | —（连线输入）             | 其运动被转移到参考人物的视频。如果其帧数少于 `length`，则最后一帧将重复以填补缺失帧。                             |
| `clip_vision_output`（选填）      | CLIP_VISION_OUTPUT | —（连线输入）             | 参考图像的 CLIP 视觉特征。                                                            |
| `positive_pose`（选填）           | CONDITIONING · 条件  | —（连线输入）             | 用于姿态视频分支的提示，描述运动而非人物。默认为 `positive`。同时用于 cond 和 uncond 传递。                  |
| `clip_vision_output_pose`（选填） | CLIP_VISION_OUTPUT | —（连线输入）             | 姿态视频第一帧的 CLIP 视觉特征。默认为 `clip_vision_output`。                                |
| `continue_motion`（选填）         | IMAGE · 图像         | —（连线输入）             | 用于延续时间一致性的先前运动序列。仅使用该序列的最后一帧作为起始运动帧。                                        |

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
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WanAnimate2ToVideo 端口与连线示意](/svg/WanAnimate2ToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[WanAnimate2Cache](/nodes/03/WanAnimate2Cache.md) · [Wan动画转视频](/nodes/03/WanAnimateToVideo.md)
