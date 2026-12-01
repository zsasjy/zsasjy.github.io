> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 冻结潜空间（LTXVFreezeLatent）

<div class="node-meta"><code>LTXVFreezeLatent</code><span>model/latent/ltxv</span><span>角色：潜空间处理</span></div>

LTXV Freeze Latent 节点会将 latent 的噪声掩码设置为零，从而在采样运行期间保持该 latent 干净且不变。它适用于视频和音频 latent，因此可以在 latent 与其他 latent 拼接之前，或在其完全不应被去噪时，将其冻结。

## 参数

| 参数       | 类型           | 默认 / 范围 | 说明                               |
| -------- | ------------ | ------- | -------------------------------- |
| `latent` | LATENT · 潜空间 | —（连线输入） | 已添加零噪声掩码的输入 latent，因此它在采样期间保持干净。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| latent | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `latent` 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVFreezeLatent 端口与连线示意](/svg/LTXVFreezeLatent.svg)

## 同类节点

[空Latent视频（LTXV）](/nodes/04/EmptyLTXVLatentVideo.md) · [LTXV音频VAE解码](/nodes/04/LTXVAudioVAEDecode.md) · [LTXV音频VAE编码](/nodes/04/LTXVAudioVAEEncode.md) · [拼接 AV 潜空间](/nodes/04/LTXVConcatAVLatent.md) · [LTXV 空音频潜空间](/nodes/04/LTXVEmptyLatentAudio.md) · [LTXV潜空间上采样器](/nodes/04/LTXVLatentUpsampler.md) · [分离 AV 潜空间](/nodes/04/LTXVSeparateAVLatent.md)
