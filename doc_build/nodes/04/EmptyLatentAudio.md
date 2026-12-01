> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空Latent音频（EmptyLatentAudio）

<div class="node-meta"><code>EmptyLatentAudio</code><span>model/latent</span><span>角色：潜空间创建</span></div>

Empty Latent Audio 节点会创建一个用于音频处理的空潜空间张量。该节点会生成一个具有指定时长和批次大小的空白音频潜空间表示，可用作音频生成或处理工作流的起点。该节点会根据音频时长和采样率自动计算合适的潜空间维度。

## 参数

| 参数           | 类型    | 默认 / 范围              | 说明                  |
| ------------ | ----- | -------------------- | ------------------- |
| `seconds`    | FLOAT | 1.0 \~ 1000.0，步长 0.1 | —                   |
| `batch_size` | INT   | 1 \~ 4096            | 一次生成的图片数量，显存占用线性增长。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `seconds`（47.6）、`batch_size`（1） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![EmptyLatentAudio 端口与连线示意](/svg/EmptyLatentAudio.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md)
