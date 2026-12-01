> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# PiD 条件处理（PiDConditioning）

<div class="node-meta"><code>PiDConditioning</code><span>model/conditioning</span><span>角色：条件修饰</span></div>

将 `latent` 和 `degrade_sigma` 值附加到 CONDITIONING，以便用于 PiD 解码或放大。这使您可以控制 `latent` 在被处理前的降质程度。

## 参数

| 参数              | 类型                | 默认 / 范围                 | 说明                                                           |
| --------------- | ----------------- | ----------------------- | ------------------------------------------------------------ |
| `positive`      | CONDITIONING · 条件 | —（连线输入）                 | 你希望出现的内容，来自 CLIPTextEncode。                                  |
| `latent`        | LATENT · 潜空间      | —（连线输入）                 | 要附加到条件数据中的 `latent`（来自 VAEEncode 或 KSampler）。                |
| `latent_format` | COMBO             | flux、sd3、sdxl、qwenimage | LATENT。                                                      |
| `degrade_sigma` | FLOAT             | 0.0 \~ 1.0，步长 0.01      | 要应用的降质程度。0 表示干净的 `latent`。增大此值可对损坏的 `latent` 输出进行降噪（默认：0.0）。 |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`latent`、`latent_format`（flux） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![PiDConditioning 端口与连线示意](/svg/PiDConditioning.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [ClipTextEncode](/nodes/03/CLIPTextEncode.md) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [应用风格模型](/nodes/03/StyleModelApply.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md) · [多参考潜空间](/nodes/03/ReferenceMultiLatent.md) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md) · [保存条件](/nodes/03/SaveConditioning.md)
