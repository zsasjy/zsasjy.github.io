> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VAE编码（分块）（VAEEncodeTiled）

<div class="node-meta"><code>VAEEncodeTiled</code><span>model/latent</span><span>角色：图像编码</span></div>

VAEEncodeTiled 通过将图像拆分为较小的图块，并使用变分自编码器对其进行编码来处理图像。这种分块方法可以处理否则可能超出内存限制的大型图像。该节点同时支持图像和视频 VAE，并分别提供空间和时间维度上的分块控制。

## 参数

| 参数                 | 类型         | 默认 / 范围          | 说明             |
| ------------------ | ---------- | ---------------- | -------------- |
| `pixels`           | IMAGE · 图像 | —（连线输入）          | IMAGE。         |
| `vae`              | VAE · 自编码器 | —（连线输入）          | 用于编码的变分自编码器模型。 |
| `tile_size`        | INT        | 64 \~ 4096，步长 64 | —              |
| `overlap`          | INT        | 0 \~ 4096，步长 32  | —              |
| `temporal_size`    | INT        | 8 \~ 4096，步长 4   | —              |
| `temporal_overlap` | INT        | 4 \~ 4096，步长 4   | —              |

## 输出

| 输出  | 类型     | 说明  |
| --- | ------ | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEDecode / 下一段采样
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `pixels`、`vae`、`tile_size`（512） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEDecode`。注意：图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 端口与连线示意

![VAEEncodeTiled 端口与连线示意](/svg/VAEEncodeTiled.svg)

## 实战提示

- 图生图记得把降噪强度调低于 1，否则等于完全重绘。

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md)
