> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV音频VAE解码（LTXVAudioVAEDecode）

<div class="node-meta"><code>LTXVAudioVAEDecode</code><span>model/latent/ltxv</span><span>角色：音频处理</span></div>

LTXV Audio VAE 解码节点将音频的潜在表示转换回音频波形。它使用专门的 Audio VAE 模型来执行此解码过程，生成音频输出及其对应的采样率。

## 参数

| 参数          | 类型           | 默认 / 范围 | 说明                             |
| ----------- | ------------ | ------- | ------------------------------ |
| `samples`   | LATENT · 潜空间 | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `audio_vae` | VAE · 自编码器   | —（连线输入） | AUDIO 波形数据。                    |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| Audio | AUDIO | 音频 |

## 怎么接

- **上游**：EmptyLatentAudio / 音频模型编码 / LoadAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：音频潜空间解码：`samples` 接音频 LATENT、`vae` 接音频 VAE，输出 AUDIO 接 SaveAudio，或接 CreateVideo 的 `audio` 口合成带声音的视频。

## 使用案例

属于「音频处理」类节点，向下游提供音频数据。从 `samples`、`audio_vae` 开始填就能跑起来。典型接法：`EmptyLatentAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVAudioVAEDecode 端口与连线示意](/svg/LTXVAudioVAEDecode.svg)

## 同类节点

[空Latent视频（LTXV）](/nodes/04/EmptyLTXVLatentVideo.md) · [LTXV音频VAE编码](/nodes/04/LTXVAudioVAEEncode.md) · [拼接 AV 潜空间](/nodes/04/LTXVConcatAVLatent.md) · [LTXV 空音频潜空间](/nodes/04/LTXVEmptyLatentAudio.md) · [LTXV 冻结潜空间](/nodes/04/LTXVFreezeLatent.md) · [LTXV潜空间上采样器](/nodes/04/LTXVLatentUpsampler.md) · [分离 AV 潜空间](/nodes/04/LTXVSeparateAVLatent.md)
