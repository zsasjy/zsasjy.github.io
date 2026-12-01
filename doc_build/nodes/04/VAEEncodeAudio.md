> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VAE编码（音频）（VAEEncodeAudio）

<div class="node-meta"><code>VAEEncodeAudio</code><span>model/latent</span><span>角色：潜空间创建</span></div>

VAE Encode Audio 节点使用变分自编码器（VAE）将音频数据转换为潜在表示。它通过 VAE 处理传入的音频，生成压缩的潜在样本，可用于后续的音频生成或操作任务。如果音频的采样率与 VAE 预期的采样率不同，音频会在编码前自动重采样。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明                    |
| ------- | ---------- | ------- | --------------------- |
| `audio` | AUDIO · 音频 | —（连线输入） | AUDIO 波形数据。           |
| `vae`   | VAE · 自编码器 | —（连线输入） | 用于将音频编码到潜在空间的变分自编码器模型 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `audio`、`vae` 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VAEEncodeAudio 端口与连线示意](/svg/VAEEncodeAudio.svg)

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md)
