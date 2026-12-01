> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanVace视频（WanVaceToVideo）

<div class="node-meta"><code>WanVaceToVideo</code><span>model/conditioning/wan/vace</span><span>角色：条件修饰</span></div>

WanVaceToVideo 节点为 VACE 控制的视频生成模型准备视频条件数据。它将正向和负向条件与可选的控制视频、控制蒙版和参考图像结合，通过 VAE 进行编码，并输出更新后的条件、空 latent 张量和 trim 值。

## 参数

| 参数                    | 类型                | 默认 / 范围               | 说明                                                  |
| --------------------- | ----------------- | --------------------- | --------------------------------------------------- |
| `positive`            | CONDITIONING · 条件 | —（连线输入）               | 已应用视频控制数据（vace_frames、vace_mask、vace_strength）的正向条件 |
| `negative`            | CONDITIONING · 条件 | —（连线输入）               | 已应用视频控制数据（vace_frames、vace_mask、vace_strength）的负向条件 |
| `vae`                 | VAE · 自编码器        | —（连线输入）               | 用于编码图像和视频帧的 VAE 模型                                  |
| `width`               | INT               | 16 \~ 16384，步长 16     | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。        |
| `height`              | INT               | 16 \~ 16384，步长 16     | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                |
| `length`              | INT               | 1 \~ 16384，步长 4       | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                       |
| `batch_size`          | INT               | 1 \~ 4096             | 一次生成的图片数量，显存占用线性增长。                                 |
| `strength`            | FLOAT             | 0.0 \~ 1000.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                         |
| `control_video`（选填）   | IMAGE · 图像        | —（连线输入）               | —                                                   |
| `control_masks`（选填）   | MASK · 遮罩         | —（连线输入）               | —                                                   |
| `reference_image`（选填） | IMAGE · 图像        | —（连线输入）               | —                                                   |

## 输出

| 输出          | 类型           | 说明  |
| ----------- | ------------ | --- |
| positive    | CONDITIONING | 条件  |
| negative    | CONDITIONING | 条件  |
| latent      | LATENT       | 潜空间 |
| trim_latent | INT          | 整数  |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WanVaceToVideo 端口与连线示意](/svg/WanVaceToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
