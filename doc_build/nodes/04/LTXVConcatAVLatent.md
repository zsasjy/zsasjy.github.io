> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 拼接 AV 潜空间（LTXVConcatAVLatent）

<div class="node-meta"><code>LTXVConcatAVLatent</code><span>model/latent/ltxv</span><span>角色：潜空间处理</span></div>

此节点将视频潜空间和音频潜空间合并为单个联合音视频（AV）潜空间，可供 LTXV 或 MiniMax H3 等 AV 模型使用。如果视频输入已经是 AV 潜空间，则保留其视频流，仅将音频流替换为所提供的音频潜空间。

## 参数

| 参数             | 类型           | 默认 / 范围 | 说明                                                              |
| -------------- | ------------ | ------- | --------------------------------------------------------------- |
| `video_latent` | LATENT · 潜空间 | —（连线输入） | 视频数据的潜空间表示。当它已同时包含视频流和音频流时，节点会保留其视频流，并替换为来自 `audio_latent` 的音频。 |
| `audio_latent` | LATENT · 潜空间 | —（连线输入） | 音频数据的潜空间表示。其长度会被调整以适配视频流：较长的音频会被裁剪，较短的音频会用零填充。                  |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| latent | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `video_latent`、`audio_latent` 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVConcatAVLatent 端口与连线示意](/svg/LTXVConcatAVLatent.svg)

## 同类节点

[空Latent视频（LTXV）](/nodes/04/EmptyLTXVLatentVideo.md) · [LTXV音频VAE解码](/nodes/04/LTXVAudioVAEDecode.md) · [LTXV音频VAE编码](/nodes/04/LTXVAudioVAEEncode.md) · [LTXV 空音频潜空间](/nodes/04/LTXVEmptyLatentAudio.md) · [LTXV 冻结潜空间](/nodes/04/LTXVFreezeLatent.md) · [LTXV潜空间上采样器](/nodes/04/LTXVLatentUpsampler.md) · [分离 AV 潜空间](/nodes/04/LTXVSeparateAVLatent.md)
