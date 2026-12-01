> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanPhantom主体转视频（WanPhantomSubjectToVideo）

<div class="node-meta"><code>WanPhantomSubjectToVideo</code><span>model/conditioning/wan/phantom subject</span><span>角色：图像编码</span></div>

WanPhantomSubjectToVideo 节点为 Wan 视频生成准备条件数据和潜变量。它根据请求的宽度、高度、长度和批大小创建一个空潜变量视频，并且当提供参考图像时，使用 VAE 对其进行编码，并将其作为时间维度的视觉引导添加到条件中。

## 参数

| 参数           | 类型                | 默认 / 范围           | 说明                                               |
| ------------ | ----------------- | ----------------- | ------------------------------------------------ |
| `positive`   | CONDITIONING · 条件 | —（连线输入）           | 当提供图像时，正向条件会沿时间维度拼接编码后的参考图像；否则原样返回输入的 `positive` |
| `negative`   | CONDITIONING · 条件 | —（连线输入）           | 你不希望出现的内容，CFG>1 时才生效。                            |
| `vae`        | VAE · 自编码器        | —（连线输入）           | 当提供参考图像时，用于编码参考图像的 VAE 模型                        |
| `width`      | INT               | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。     |
| `height`     | INT               | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。             |
| `length`     | INT               | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                    |
| `batch_size` | INT               | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                              |
| `images`（选填） | IMAGE · 图像        | —（连线输入）           | IMAGE 张量批次，可一次处理多张。                              |

## 输出

| 输出                | 类型           | 说明  |
| ----------------- | ------------ | --- |
| positive          | CONDITIONING | 条件  |
| negative_text     | CONDITIONING | 条件  |
| negative_img_text | CONDITIONING | 条件  |
| latent            | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`vae` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WanPhantomSubjectToVideo 端口与连线示意](/svg/WanPhantomSubjectToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
