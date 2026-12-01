> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanInfiniteTalkToVideo（WanInfiniteTalkToVideo）

<div class="node-meta"><code>WanInfiniteTalkToVideo</code><span>model/conditioning/wan/infinite talk</span><span>角色：图像编码</span></div>

WanInfiniteTalkToVideo 根据音频输入生成视频序列。它使用视频扩散模型，以从一个或两个说话人提取的音频特征为条件，生成说话人头部视频的潜在表示。该节点可以生成新序列，或使用先前帧作为运动上下文来扩展现有序列。 ### 通用输入

## 参数

| 参数                       | 类型                    | 默认 / 范围               | 说明                                                       |
| ------------------------ | --------------------- | --------------------- | -------------------------------------------------------- |
| `mode`                   | COMFY_DYNAMICCOMBO_V3 | —（连线输入）               | —                                                        |
| `model`                  | MODEL · 扩散模型          | —（连线输入）               | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `model_patch`            | MODEL_PATCH           | —（连线输入）               | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `positive`               | CONDITIONING · 条件     | —（连线输入）               | 你希望出现的内容，来自 CLIPTextEncode。                              |
| `negative`               | CONDITIONING · 条件     | —（连线输入）               | 你不希望出现的内容，CFG>1 时才生效。                                    |
| `vae`                    | VAE · 自编码器            | —（连线输入）               | 用于在图像和潜在空间之间进行编码的 VAE。                                   |
| `width`                  | INT                   | 16 \~ 16384，步长 16     | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。             |
| `height`                 | INT                   | 16 \~ 16384，步长 16     | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                     |
| `length`                 | INT                   | 1 \~ 16384，步长 4       | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                            |
| `audio_encoder_output_1` | AUDIO_ENCODER_OUTPUT  | —（连线输入）               | AUDIO 波形数据。                                              |
| `motion_frame_count`     | INT                   | 1 \~ 33               | —                                                        |
| `audio_scale`            | FLOAT                 | -10.0 \~ 10.0，步长 0.01 | AUDIO 波形数据。                                              |
| `clip_vision_output`（选填） | CLIP_VISION_OUTPUT    | —（连线输入）               | 把提示词编码成条件的文本塔，必须与模型家族匹配。                                 |
| `start_image`（选填）        | IMAGE · 图像            | —（连线输入）               | 区间起始，可为负。                                                |
| `previous_frames`（选填）    | IMAGE · 图像            | —（连线输入）               | —                                                        |

## 输出

| 输出         | 类型           | 说明   |
| ---------- | ------------ | ---- |
| model      | MODEL        | 扩散模型 |
| positive   | CONDITIONING | 条件   |
| negative   | CONDITIONING | 条件   |
| latent     | LATENT       | 潜空间  |
| trim_image | INT          | 整数   |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：KSampler / 下一个补丁节点
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供可采样的模型对象。从 `mode`、`model`、`model_patch` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `KSampler`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WanInfiniteTalkToVideo 端口与连线示意](/svg/WanInfiniteTalkToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 图生图记得把降噪强度调低于 1，否则等于完全重绘。
