> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VAE编码（局部重绘）（VAEEncodeForInpaint）

<div class="node-meta"><code>VAEEncodeForInpaint</code><span>model/latent</span><span>角色：潜空间创建</span><span class="star">★ 常用节点</span></div>

此节点专为将图像编码为适用于修复任务的潜在表示而设计，并包含额外的预处理步骤，以调整输入图像和遮罩，确保 VAE 模型能够进行最佳编码。

## 参数

| 参数             | 类型         | 默认 / 范围 | 说明                                                  |
| -------------- | ---------- | ------- | --------------------------------------------------- |
| `pixels`       | IMAGE · 图像 | —（连线输入） | IMAGE。                                              |
| `vae`          | VAE · 自编码器 | —（连线输入） | 用于将图像编码为潜在表示的 VAE 模型。它在转换过程中起着关键作用，决定了输出潜在空间的质量和特征。 |
| `mask`         | MASK · 遮罩  | —（连线输入） | 白色区域参与运算。                                           |
| `grow_mask_by` | INT        | 0 \~ 64 | —                                                   |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

局部重绘专用编码器，比普通 `VAEEncode` 多一个 `mask` 输入和 `grow_mask_by` 参数。

三个输入：`pixels`（原图）、`vae`、`mask`（要改的区域）。它会把遮罩区涂成中性灰再编码，让模型知道这里是待生成区而不是图像内容。

`grow_mask_by` 默认 6，接缝明显时调到 10\~12。相比 `VAEEncode` + `SetLatentNoiseMask` 的写法，它对边缘的处理更自然。

## 端口与连线示意

![VAEEncodeForInpaint 端口与连线示意](/svg/VAEEncodeForInpaint.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [空Latent音频](/nodes/04/EmptyLatentAudio.md)
