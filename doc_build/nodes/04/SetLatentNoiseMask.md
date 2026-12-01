> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 设置Latent噪波遮罩（SetLatentNoiseMask）

<div class="node-meta"><code>SetLatentNoiseMask</code><span>model/latent</span><span>角色：潜空间处理</span><span class="star">★ 常用节点</span></div>

此节点用于对一组潜在样本应用噪声掩码。它通过整合指定的掩码来修改输入样本，从而改变其噪声特性。

## 参数

| 参数        | 类型           | 默认 / 范围 | 说明                             |
| --------- | ------------ | ------- | ------------------------------ |
| `samples` | LATENT · 潜空间 | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `mask`    | MASK · 遮罩    | —（连线输入） | 白色区域参与运算。                      |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

给已有 latent 指定「哪些位置加噪声」，配合普通 `VAEEncode` 做局部重绘。

和 `VAEEncodeForInpaint` 的区别：它不会涂灰遮罩区，保留原图信息，所以更适合 `denoise` 较低（0.4\~0.6）的精细修补；遮罩面积大、要彻底重画时用 `VAEEncodeForInpaint`。

接法：`VAEEncode` → 本节点 `samples`，`mask` 接遮罩，输出接 `KSampler.latent_image`。

## 端口与连线示意

![SetLatentNoiseMask 端口与连线示意](/svg/SetLatentNoiseMask.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md) · [空Latent音频](/nodes/04/EmptyLatentAudio.md)
