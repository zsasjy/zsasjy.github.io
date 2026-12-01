> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV潜空间上采样器（LTXVLatentUpsampler）

<div class="node-meta"><code>LTXVLatentUpsampler</code><span>model/latent/ltxv</span><span>角色：潜空间处理</span></div>

LTXVLatentUpsampler 节点将视频 latent 表示的空间分辨率提高到两倍。它使用专用的放大模型处理 latent 数据，该数据首先会被反归一化，然后使用所提供的 VAE 的通道统计信息重新归一化。此节点专为 latent 空间中的视频工作流设计。

## 参数

| 参数              | 类型                   | 默认 / 范围 | 说明                                                     |
| --------------- | -------------------- | ------- | ------------------------------------------------------ |
| `samples`       | LATENT · 潜空间         | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。                         |
| `upscale_model` | LATENT_UPSCALE_MODEL | —（连线输入） | —                                                      |
| `vae`           | VAE · 自编码器           | —（连线输入） | 用于在放大前对输入 latent 进行反归一化，并在放大后对输出 latent 进行归一化的 VAE 模型。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`upscale_model`、`vae` 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVLatentUpsampler 端口与连线示意](/svg/LTXVLatentUpsampler.svg)

## 同类节点

[空Latent视频（LTXV）](/nodes/04/EmptyLTXVLatentVideo.md) · [LTXV音频VAE解码](/nodes/04/LTXVAudioVAEDecode.md) · [LTXV音频VAE编码](/nodes/04/LTXVAudioVAEEncode.md) · [拼接 AV 潜空间](/nodes/04/LTXVConcatAVLatent.md) · [LTXV 空音频潜空间](/nodes/04/LTXVEmptyLatentAudio.md) · [LTXV 冻结潜空间](/nodes/04/LTXVFreezeLatent.md) · [分离 AV 潜空间](/nodes/04/LTXVSeparateAVLatent.md)
