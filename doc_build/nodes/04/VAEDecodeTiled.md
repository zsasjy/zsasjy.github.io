> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VAE解码（分块）（VAEDecodeTiled）

<div class="node-meta"><code>VAEDecodeTiled</code><span>model/latent</span><span>角色：潜空间解码</span><span class="star">★ 常用节点</span></div>

VAEDecodeTiled 节点使用分块方式将潜在表示解码为图像，以高效处理大图像。它通过以较小的分块进行处理来管理内存占用，同时保持图像质量。该节点还通过以带重叠的分块方式处理时间帧来支持视频 VAE，以实现平滑过渡。

## 参数

| 参数                 | 类型           | 默认 / 范围          | 说明                             |
| ------------------ | ------------ | ---------------- | ------------------------------ |
| `samples`          | LATENT · 潜空间 | —（连线输入）          | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `vae`              | VAE · 自编码器   | —（连线输入）          | 用于解码潜在样本的 VAE 模型               |
| `tile_size`        | INT          | 64 \~ 4096，步长 32 | —                              |
| `overlap`          | INT          | 0 \~ 4096，步长 32  | —                              |
| `temporal_size`    | INT          | 8 \~ 4096，步长 4   | —                              |
| `temporal_overlap` | INT          | 4 \~ 4096，步长 4   | —                              |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 图像 | IMAGE | 图像 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把采样器输出的 `samples`(LATENT) 接进来，并对上同家族的 `vae`（SD1.5 / SDXL / Flux 的 latent 互不通用）；输出的 IMAGE 直接进 SaveImage 或 PreviewImage。

## 使用案例

属于「潜空间解码」类节点，向下游提供图像数据。从 `samples`、`vae`、`tile_size`（512） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEEncode`。注意：VAE 必须与主模型同家族（SD1.5 的 VAE 不能解 SDXL、Flux 的 latent）。

## 端口与连线示意

![VAEDecodeTiled 端口与连线示意](/svg/VAEDecodeTiled.svg)

## 实战提示

- VAE 必须与主模型同家族（SD1.5 的 VAE 不能解 SDXL、Flux 的 latent）。

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md) · [空Latent音频](/nodes/04/EmptyLatentAudio.md)
