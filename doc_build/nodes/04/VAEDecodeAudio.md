> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VAE解码（音频）（VAEDecodeAudio）

<div class="node-meta"><code>VAEDecodeAudio</code><span>model/latent</span><span>角色：音频处理</span></div>

此节点使用变分自编码器（VAE）将音频潜空间表示转换回可播放的音频波形。它接收编码后的样本，通过所选的 VAE 对其进行解码，然后对生成的波形进行归一化处理，使整体音量水平保持一致。输出的音频使用 VAE 的音频采样率（默认为 44100 Hz），如果输入样本中存储了采样率，则使用该采样率。

## 参数

| 参数        | 类型           | 默认 / 范围 | 说明                                                                   |
| --------- | ------------ | ------- | -------------------------------------------------------------------- |
| `samples` | LATENT · 潜空间 | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。                                       |
| `vae`     | VAE · 自编码器   | —（连线输入） | 用于将潜空间样本解码为音频的变分自编码器模型。当输入样本未指定采样率时，其音频输出采样率（默认 44100 Hz）决定生成波形的采样率。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| AUDIO | AUDIO | 音频 |

## 怎么接

- **上游**：EmptyLatentAudio / 音频模型编码 / LoadAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：音频潜空间解码：`samples` 接音频 LATENT、`vae` 接音频 VAE，输出 AUDIO 接 SaveAudio，或接 CreateVideo 的 `audio` 口合成带声音的视频。

## 使用案例

属于「音频处理」类节点，向下游提供音频数据。从 `samples`、`vae` 开始填就能跑起来。典型接法：`EmptyLatentAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VAEDecodeAudio 端口与连线示意](/svg/VAEDecodeAudio.svg)

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md)
