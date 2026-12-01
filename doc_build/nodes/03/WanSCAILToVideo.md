> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanSCAILToVideo（WanSCAILToVideo）

<div class="node-meta"><code>WanSCAILToVideo</code><span>model/conditioning/wan/scail</span><span>角色：图像编码</span></div>

WanSCAILToVideo 节点为使用 SCAIL 和 SCAIL-2 视频模型进行视频生成准备条件和空 latent 空间。它处理可选输入，例如参考图像、姿态视频、CLIP 视觉输出、彩色身份掩码和前序帧块，将它们嵌入到正向和负向条件中。该节点输出修改后的条件和指定视频尺寸的空白 latent 张量，准备好进行采样。

## 参数

| 参数                         | 类型                 | 默认 / 范围             | 说明                                                                                                  |
| -------------------------- | ------------------ | ------------------- | --------------------------------------------------------------------------------------------------- |
| `positive`                 | CONDITIONING · 条件  | —（连线输入）             | 修改后的正向条件，可能包含嵌入的参考图像 latent、CLIP 视觉输出、姿态视频 latent、驱动掩码、参考掩码或前序帧 latent。                             |
| `negative`                 | CONDITIONING · 条件  | —（连线输入）             | 修改后的负向条件，可能包含嵌入的参考图像 latent、CLIP 视觉输出、姿态视频 latent、驱动掩码、参考掩码或前序帧 latent。                             |
| `vae`                      | VAE · 自编码器         | —（连线输入）             | 用于编码图像和视频帧的 VAE 模型。                                                                                 |
| `width`                    | INT                | 32 \~ 16384，步长 32   | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。                                                        |
| `height`                   | INT                | 32 \~ 16384，步长 32   | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                                                                |
| `length`                   | INT                | 1 \~ 16384，步长 4     | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                                                                       |
| `batch_size`               | INT                | 1 \~ 4096           | 一次生成的图片数量，显存占用线性增长。                                                                                 |
| `pose_strength`            | FLOAT              | 0.0 \~ 10.0，步长 0.01 | —                                                                                                   |
| `pose_start`               | FLOAT              | 0.0 \~ 1.0，步长 0.01  | —                                                                                                   |
| `pose_end`                 | FLOAT              | 0.0 \~ 1.0，步长 0.01  | —                                                                                                   |
| `video_frame_offset`       | INT                | 0 \~ 16384          | 调整后的偏移 + 长度。连接到下一块以进行顺序视频生成。                                                                        |
| `previous_frame_count`     | INT                | 1 \~ 16384，步长 4     | 要锚定的 `previous_frames` 的尾部帧数。SCAIL-2 在 5 下训练（81 帧块，76 帧步长）。（默认：5）。值步长为 4。                           |
| `pose_video`（选填）           | IMAGE · 图像         | —（连线输入）             | —                                                                                                   |
| `pose_video_mask`（选填）      | IMAGE · 图像         | —（连线输入）             | 仅 SCAIL-2。彩色逐身份 SAM3 掩码视频，分辨率与 `pose_video` 相同。                                                     |
| `replacement_mode`（选填）     | BOOLEAN · 布尔       | true / false        | 仅 SCAIL-2。False = 动画模式（`pose_video_mask` 应具有黑色背景）。True = 替换模式（`pose_video_mask` 应具有白色背景）。（默认：False） |
| `reference_image`（选填）      | IMAGE · 图像         | —（连线输入）             | —                                                                                                   |
| `reference_image_mask`（选填） | IMAGE · 图像         | —（连线输入）             | 仅 SCAIL-2。彩色参考掩码，批次与 `reference_image` 匹配（第一个 = 主参考掩码，其余 = 附加 `reference_image` 的身份掩码）。             |
| `clip_vision_output`（选填）   | CLIP_VISION_OUTPUT | —（连线输入）             | 把提示词编码成条件的文本塔，必须与模型家族匹配。                                                                            |
| `previous_frames`（选填）      | IMAGE · 图像         | —（连线输入）             | 仅 SCAIL-2。前一块的完整解码输出。仅最后 `previous_frame_count` 帧用作扩展锚点。                                            |

## 输出

| 输出                 | 类型           | 说明  |
| ------------------ | ------------ | --- |
| positive           | CONDITIONING | 条件  |
| negative           | CONDITIONING | 条件  |
| latent             | LATENT       | 潜空间 |
| video_frame_offset | INT          | 整数  |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WanSCAILToVideo 端口与连线示意](/svg/WanSCAILToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[创建 SCAIL-2 彩色掩码](/nodes/03/SCAIL2ColoredMask.md)
