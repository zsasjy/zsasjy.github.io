> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV音频VAE编码（LTXVAudioVAEEncode）

<div class="node-meta"><code>LTXVAudioVAEEncode</code><span>model/latent/ltxv</span><span>角色：潜空间创建</span></div>

LTXV Audio VAE Encode 节点接收音频输入，并使用指定的 Audio VAE 模型将其压缩为更小的潜在表示。此过程对于在潜在空间工作流中生成或操作音频至关重要，因为它将原始音频数据转换为流程中其他节点可以理解和处理的格式。

## 参数

| 参数          | 类型         | 默认 / 范围 | 说明          |
| ----------- | ---------- | ------- | ----------- |
| `audio`     | AUDIO · 音频 | —（连线输入） | AUDIO 波形数据。 |
| `audio_vae` | VAE · 自编码器 | —（连线输入） | AUDIO 波形数据。 |

## 输出

| 输出           | 类型     | 说明  |
| ------------ | ------ | --- |
| Audio Latent | LATENT | 潜空间 |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `audio`、`audio_vae` 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVAudioVAEEncode 端口与连线示意](/svg/LTXVAudioVAEEncode.svg)

## 同类节点

[空Latent视频（LTXV）](/nodes/04/EmptyLTXVLatentVideo.md) · [LTXV音频VAE解码](/nodes/04/LTXVAudioVAEDecode.md) · [拼接 AV 潜空间](/nodes/04/LTXVConcatAVLatent.md) · [LTXV 空音频潜空间](/nodes/04/LTXVEmptyLatentAudio.md) · [LTXV 冻结潜空间](/nodes/04/LTXVFreezeLatent.md) · [LTXV潜空间上采样器](/nodes/04/LTXVLatentUpsampler.md) · [分离 AV 潜空间](/nodes/04/LTXVSeparateAVLatent.md)
