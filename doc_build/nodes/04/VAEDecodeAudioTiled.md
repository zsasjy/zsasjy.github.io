> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VAE解码音频（分块）（VAEDecodeAudioTiled）

<div class="node-meta"><code>VAEDecodeAudioTiled</code><span>model/latent</span><span>角色：音频处理</span></div>

此节点使用变分自编码器（VAE）将压缩的音频表示（潜在样本）转换回音频波形。它通过较小的重叠区块（tiles）处理数据以管理内存使用，适用于处理较长的音频序列。解码后的音频还会进行归一化，以保持其音量水平一致。

## 参数

| 参数          | 类型           | 默认 / 范围         | 说明                             |
| ----------- | ------------ | --------------- | ------------------------------ |
| `samples`   | LATENT · 潜空间 | —（连线输入）         | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `vae`       | VAE · 自编码器   | —（连线输入）         | 用于执行解码的变分自编码器模型。               |
| `tile_size` | INT          | 32 \~ 8192，步长 8 | —                              |
| `overlap`   | INT          | 0 \~ 1024，步长 8  | —                              |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| AUDIO | AUDIO | 音频 |

## 怎么接

- **上游**：EmptyLatentAudio / 音频模型编码 / LoadAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：音频潜空间解码：`samples` 接音频 LATENT、`vae` 接音频 VAE，输出 AUDIO 接 SaveAudio，或接 CreateVideo 的 `audio` 口合成带声音的视频。

## 使用案例

属于「音频处理」类节点，向下游提供音频数据。从 `samples`、`vae`、`tile_size`（512） 开始填就能跑起来。典型接法：`EmptyLatentAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VAEDecodeAudioTiled 端口与连线示意](/svg/VAEDecodeAudioTiled.svg)

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage.md) · [合成Latent](/nodes/04/LatentComposite.md) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked.md) · [缩放Latent](/nodes/04/LatentUpscale.md) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy.md) · [加载Latent](/nodes/04/LoadLatent.md) · [保存Latent](/nodes/04/SaveLatent.md) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask.md) · [VAE解码](/nodes/04/VAEDecode.md) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled.md) · [VAE编码](/nodes/04/VAEEncode.md) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint.md)
