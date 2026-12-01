> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存Latent（SaveLatent）

<div class="node-meta"><code>SaveLatent</code><span>model/latent</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

SaveLatent 将潜在张量以 `.latent` 文件形式保存到磁盘，以便后续复用或共享。它接收潜在样本，以自动生成的名称将其写入输出文件夹，并可嵌入工作流元数据（如提示词）到保存的文件中。相同的潜在样本也会原样传递，以供进一步处理。

## 参数

| 参数                | 类型           | 默认 / 范围 | 说明                              |
| ----------------- | ------------ | ------- | ------------------------------- |
| `samples`         | LATENT · 潜空间 | —（连线输入） | 与输入相同的潜在样本，原样传递，不做任何更改。         |
| `filename_prefix` | STRING       | 文本      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |

## 输出

| 输出      | 类型     | 说明  |
| ------- | ------ | --- |
| samples | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：把 `samples` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`filename_prefix`（latents/ComfyUI） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveLatent 端口与连线示意](/svg/SaveLatent.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md) · [空Latent音频](/nodes/04/EmptyLatentAudio.md)
