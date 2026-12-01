> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 分离 AV 潜空间（LTXVSeparateAVLatent）

<div class="node-meta"><code>LTXVSeparateAVLatent</code><span>model/latent/ltxv</span><span>角色：潜空间处理</span></div>

LTXVSeparateAVLatent 节点用于将组合的音频-视频潜在表示拆分为两个独立的潜在表示：一个包含视频数据，另一个包含音频数据。此节点适用于任何音频-视频模型，例如 LTXV 或 MiniMax H3。`samples` 张量沿其第一个维度进行拆分，第一个元素成为视频潜在表示，第二个元素成为音频潜在表示；如果存在噪声掩码（`noise_mask`），则按相同方式拆分。

## 参数

| 参数          | 类型           | 默认 / 范围 | 说明 |
| ----------- | ------------ | ------- | -- |
| `av_latent` | LATENT · 潜空间 | —（连线输入） | —  |

## 输出

| 输出           | 类型     | 说明  |
| ------------ | ------ | --- |
| video_latent | LATENT | 潜空间 |
| audio_latent | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `av_latent` 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVSeparateAVLatent 端口与连线示意](/svg/LTXVSeparateAVLatent.svg)

## 同类节点

[空Latent视频（LTXV）](/nodes/04/EmptyLTXVLatentVideo.md) · [LTXV音频VAE解码](/nodes/04/LTXVAudioVAEDecode.md) · [LTXV音频VAE编码](/nodes/04/LTXVAudioVAEEncode.md) · [拼接 AV 潜空间](/nodes/04/LTXVConcatAVLatent.md) · [LTXV 空音频潜空间](/nodes/04/LTXVEmptyLatentAudio.md) · [LTXV 冻结潜空间](/nodes/04/LTXVFreezeLatent.md) · [LTXV潜空间上采样器](/nodes/04/LTXVLatentUpsampler.md)
