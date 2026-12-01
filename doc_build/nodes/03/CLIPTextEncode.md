> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ClipTextEncode（CLIPTextEncode）

<div class="node-meta"><code>CLIPTextEncode</code><span>model/conditioning</span><span>角色：条件编码</span><span class="star">★ 常用节点</span></div>

Encodes 一段文本提示词，使用 CLIP 模型将其编码为嵌入，可用于引导扩散模型生成特定图像。 `CLIP Text Encode (CLIPTextEncode)` 充当翻译器，将你的文本描述转换为 AI 能理解的格式。这有助于 AI 解释你的输入并生成所需图像。 可以将其看作与一位说不同语言的艺术家交流。CLIP 模型经过大量图像-文本对训练，通过将你的描述转换为 AI 模型可遵循的“指令”，弥合这一差距。

## 参数

| 参数     | 类型           | 默认 / 范围 | 说明               |
| ------ | ------------ | ------- | ---------------- |
| `text` | STRING       | 多行文本    | 要叠加的文字内容。        |
| `clip` | CLIP · 文本编码器 | —（连线输入） | 用于编码文本的 CLIP 模型。 |

## 输出

| 输出 | 类型           | 说明 |
| -- | ------------ | -- |
| 条件 | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

把自然语言编码成 CONDITIONING。文生图里通常成对出现：一个接 `KSampler.positive`，一个接 `negative`。

写法上有三条实用规则：

- 主体词放最前（CLIP 对开头更敏感），风格词放最后；
- 权重用 `(word:1.3)`，超过 1.6 容易崩；
- 长提示词用 `BREAK` 分段，避免前半段被后半段稀释。

接了 LoRA 的话，触发词必须写进这个节点的 `text` 里，否则 LoRA 等于没挂。

## 端口与连线示意

![CLIPTextEncode 端口与连线示意](/svg/CLIPTextEncode.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [应用风格模型](/nodes/03/StyleModelApply.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md) · [PiD 条件处理](/nodes/03/PiDConditioning.md) · [多参考潜空间](/nodes/03/ReferenceMultiLatent.md) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md) · [保存条件](/nodes/03/SaveConditioning.md)
