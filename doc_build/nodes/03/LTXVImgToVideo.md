> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像到视频（LTXV）（LTXVImgToVideo）

<div class="node-meta"><code>LTXVImgToVideo</code><span>model/conditioning/ltxv</span><span>角色：图像编码</span></div>

LTXVImgToVideo 将输入图像转换为视频潜在表示，以供视频生成模型使用。它会将图像调整到指定的宽度和高度，使用 VAE 对其进行编码，并将编码后的帧放置在视频尺寸的全零 latent 的开头。`strength` 控制决定了在视频生成过程中保留多少原始图像内容、修改多少内容。

## 参数

| 参数           | 类型                | 默认 / 范围           | 说明                                           |
| ------------ | ----------------- | ----------------- | -------------------------------------------- |
| `positive`   | CONDITIONING · 条件 | —（连线输入）           | 未经更改直接传递的正向条件，用于生成的 latent                   |
| `negative`   | CONDITIONING · 条件 | —（连线输入）           | 未经更改直接传递的负向条件，用于生成的 latent                   |
| `vae`        | VAE · 自编码器        | —（连线输入）           | 用于将输入图像编码到潜在空间的 VAE 模型                       |
| `image`      | IMAGE · 图像        | —（连线输入）           | RGB 图像输入；尺寸不一致会被缩放或裁切。                       |
| `width`      | INT               | 64 \~ 16384，步长 32 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`     | INT               | 64 \~ 16384，步长 32 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`     | INT               | 9 \~ 16384，步长 8   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `batch_size` | INT               | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                          |
| `strength`   | FLOAT             | 0.0 \~ 1.0        | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                  |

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

![LTXVImgToVideo 端口与连线示意](/svg/LTXVImgToVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [LTXV图像转视频（原地）](/nodes/03/LTXVImgToVideoInplace.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)
