> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ReferenceTimbreAudio（ReferenceTimbreAudio）

<div class="node-meta"><code>ReferenceTimbreAudio</code><span>model/conditioning</span><span>角色：条件修饰</span></div>

此节点为 "ace step 1.5" 流程设置参考音频。它接收一个 `conditioning` 输入以及可选的音频潜在表示，然后将该潜在数据附加到 `conditioning`，以便后续节点可以将其用作参考音频音色潜在表示。此节点被标记为实验性。

## 参数

| 参数             | 类型                | 默认 / 范围 | 说明                                                           |
| -------------- | ----------------- | ------- | ------------------------------------------------------------ |
| `conditioning` | CONDITIONING · 条件 | —（连线输入） | 修改后的 `conditioning` 数据；如果提供了可选的 `latent` 输入，则现在包含参考音频音色潜在表示。 |
| `latent`（选填）   | LATENT · 潜空间      | —（连线输入） | LATENT。                                                      |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ReferenceTimbreAudio 端口与连线示意](/svg/ReferenceTimbreAudio.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [ClipTextEncode](/nodes/03/CLIPTextEncode.md) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [应用风格模型](/nodes/03/StyleModelApply.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md) · [PiD 条件处理](/nodes/03/PiDConditioning.md) · [多参考潜空间](/nodes/03/ReferenceMultiLatent.md) · [保存条件](/nodes/03/SaveConditioning.md)
