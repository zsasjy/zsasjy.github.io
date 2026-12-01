> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SD_4X放大条件（SD_4XUpscale_Conditioning）

<div class="node-meta"><code>SD_4XUpscale_Conditioning</code><span>model/conditioning/stable diffusion upscaler</span><span>角色：图像编码</span></div>

SD_4XUpscale_Conditioning 节点用于为使用扩散模型放大图像准备条件数据。它会按所选比例缩放输入图像，添加可选的噪声增强，并返回修改后的正向与负向条件数据，以及一个与放大后尺寸匹配的空 latent。

## 参数

| 参数                   | 类型                | 默认 / 范围             | 说明                                              |
| -------------------- | ----------------- | ------------------- | ----------------------------------------------- |
| `images`             | IMAGE · 图像        | —（连线输入）             | IMAGE 张量批次，可一次处理多张。                             |
| `positive`           | CONDITIONING · 条件 | —（连线输入）             | 应用了缩放后的图像数据和噪声增强设置后的修改版正向条件数据。                  |
| `negative`           | CONDITIONING · 条件 | —（连线输入）             | 应用了缩放后的图像数据和噪声增强设置后的修改版负向条件数据。                  |
| `scale_ratio`        | FLOAT             | 0.0 \~ 10.0，步长 0.01 | 整体缩放比例。                                         |
| `noise_augmentation` | FLOAT             | 0.0 \~ 1.0，步长 0.001 | 需接入 RandomNoise / DisableNoise 等噪声节点，自定义采样流程必填。 |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| negative | CONDITIONING | 条件  |
| latent   | LATENT       | 潜空间 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：KSampler.positive / negative
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `images`、`positive`、`negative` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `KSampler.positive`。注意：图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 端口与连线示意

![SD_4XUpscale_Conditioning 端口与连线示意](/svg/SD_4XUpscale_Conditioning.svg)

## 实战提示

- 图生图记得把降噪强度调低于 1，否则等于完全重绘。
