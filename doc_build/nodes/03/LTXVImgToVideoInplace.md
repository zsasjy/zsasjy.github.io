> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV图像转视频（原地）（LTXVImgToVideoInplace）

<div class="node-meta"><code>LTXVImgToVideoInplace</code><span>model/conditioning/ltxv</span><span>角色：图像编码</span></div>

LTXVImgToVideoInplace 将输入图像编码到潜在空间，并将这些编码帧放置在现有潜在视频的开头。`strength` 值控制编码图像对这些初始帧的条件化强度，当启用 `bypass` 时，将原样返回输入的 latent。

## 参数

| 参数         | 类型           | 默认 / 范围      | 说明                          |
| ---------- | ------------ | ------------ | --------------------------- |
| `vae`      | VAE · 自编码器   | —（连线输入）      | 用于将输入图像编码到潜在空间的 VAE 模型。     |
| `image`    | IMAGE · 图像   | —（连线输入）      | RGB 图像输入；尺寸不一致会被缩放或裁切。      |
| `latent`   | LATENT · 潜空间 | —（连线输入）      | LATENT。                     |
| `strength` | FLOAT        | 0.0 \~ 1.0   | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |
| `bypass`   | BOOLEAN · 布尔 | true / false | —                           |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| latent | LATENT | 潜空间 |

## 怎么接

- **上游**：VAELoader / CheckpointLoaderSimple
- **下游**：VAEDecode / 下一段采样
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `vae`、`image`、`latent` 开始填就能跑起来。典型接法：`VAELoader` → 本节点 → `VAEDecode`。注意：图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 端口与连线示意

![LTXVImgToVideoInplace 端口与连线示意](/svg/LTXVImgToVideoInplace.svg)

## 实战提示

- 图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 同类节点

[获取 IC-LoRA 参数](/nodes/03/GetICLoRAParameters.md) · [LTXV 添加生成的关键帧](/nodes/03/LTXVAddGeneratedKeyframes.md) · [LTXV添加指导](/nodes/03/LTXVAddGuide.md) · [LTXV 添加潜空间引导](/nodes/03/LTXVAddLatentGuide.md) · [LTXV条件](/nodes/03/LTXVConditioning.md) · [LTXV裁剪指导](/nodes/03/LTXVCropGuides.md) · [LTXV 时长预测器](/nodes/03/LTXVDurationPredictor.md) · [LTXV 将生成的关键帧转为引导](/nodes/03/LTXVGeneratedKeyframesToGuides.md) · [图像到视频（LTXV）](/nodes/03/LTXVImgToVideo.md) · [LTXV 参考音频（ID-LoRA）](/nodes/03/LTXVReferenceAudio.md) · [LTXV 分离生成的关键帧](/nodes/03/LTXVSeparateGeneratedKeyframes.md)
