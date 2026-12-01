> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 空音频潜空间（LTXVEmptyLatentAudio）

<div class="node-meta"><code>LTXVEmptyLatentAudio</code><span>model/latent/ltxv</span><span>角色：潜空间创建</span></div>

LTXV Empty Latent Audio 节点创建一批空（零填充）的潜在音频张量。它读取连接的 Audio VAE 模型的配置，以确定正确的潜在维度，例如通道数和频率区间数，并根据帧数和帧率计算需要多少音频潜在。生成的空潜在可用作音频生成或操作工作流的起点。

## 参数

| 参数              | 类型         | 默认 / 范围   | 说明                  |
| --------------- | ---------- | --------- | ------------------- |
| `frames_number` | INT        | 1 \~ 1000 | 视频帧批次。              |
| `frame_rate`    | FLOAT,INT  | —（连线输入）   | 编码时的每秒帧数。           |
| `batch_size`    | INT        | 1 \~ 4096 | 一次生成的图片数量，显存占用线性增长。 |
| `audio_vae`     | VAE · 自编码器 | —（连线输入）   | AUDIO 波形数据。         |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| Latent | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `frames_number`（97）、`frame_rate`（25.0）、`batch_size`（1） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![LTXVEmptyLatentAudio 端口与连线示意](/svg/LTXVEmptyLatentAudio.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[空Latent视频（LTXV）](/nodes/04/EmptyLTXVLatentVideo.md) · [LTXV音频VAE解码](/nodes/04/LTXVAudioVAEDecode.md) · [LTXV音频VAE编码](/nodes/04/LTXVAudioVAEEncode.md) · [拼接 AV 潜空间](/nodes/04/LTXVConcatAVLatent.md) · [LTXV 冻结潜空间](/nodes/04/LTXVFreezeLatent.md) · [LTXV潜空间上采样器](/nodes/04/LTXVLatentUpsampler.md) · [分离 AV 潜空间](/nodes/04/LTXVSeparateAVLatent.md)
