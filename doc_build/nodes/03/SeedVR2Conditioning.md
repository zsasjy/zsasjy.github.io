> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 应用 SeedVR2 条件（SeedVR2Conditioning）

<div class="node-meta"><code>SeedVR2Conditioning</code><span>model/conditioning</span><span>角色：条件编码</span></div>

从 VAE 潜空间构建正向和负向条件，以供 SeedVR2 模型使用。它会验证输入的潜空间和模型结构，向潜空间添加一个掩码通道，并返回两个条件输出。

## 参数

| 参数                 | 类型           | 默认 / 范围 | 说明                                    |
| ------------------ | ------------ | ------- | ------------------------------------- |
| `model`            | MODEL · 扩散模型 | —（连线输入） | SeedVR2 模型。                           |
| `vae_conditioning` | LATENT · 潜空间 | —（连线输入） | 用于构建条件的 SeedVR2 VAE 潜空间（显示名称：latent）。 |

## 输出

| 输出       | 类型           | 说明 |
| -------- | ------------ | -- |
| positive | CONDITIONING | 条件 |
| negative | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `model`、`vae_conditioning` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SeedVR2Conditioning 端口与连线示意](/svg/SeedVR2Conditioning.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [ClipTextEncode](/nodes/03/CLIPTextEncode.md) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [应用风格模型](/nodes/03/StyleModelApply.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md) · [PiD 条件处理](/nodes/03/PiDConditioning.md) · [多参考潜空间](/nodes/03/ReferenceMultiLatent.md) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md)
