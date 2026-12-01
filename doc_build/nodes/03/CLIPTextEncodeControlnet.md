> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP文本编码(ControlNet)（CLIPTextEncodeControlnet）

<div class="node-meta"><code>CLIPTextEncodeControlnet</code><span>model/conditioning</span><span>角色：条件修饰</span></div>

CLIP Text Encode (Controlnet) 节点使用 CLIP 模型对文本提示进行编码，并将生成的文本编码添加到现有的条件数据中。它将文本嵌入作为 controlnet 交叉注意力参数存储在每个条件条目内，因此返回的条件数据会携带该额外的 controlnet 信息。

## 参数

| 参数             | 类型                | 默认 / 范围 | 说明                                                                                                  |
| -------------- | ----------------- | ------- | --------------------------------------------------------------------------------------------------- |
| `clip`         | CLIP · 文本编码器      | —（连线输入） | 用于文本分词和编码的 CLIP 模型                                                                                  |
| `conditioning` | CONDITIONING · 条件 | —（连线输入） | 增强的条件数据，包含从 CLIP 文本编码派生的新增 controlnet 交叉注意力参数（`cross_attn_controlnet` 和 `pooled_output_controlnet`） |
| `text`         | STRING            | 多行文本    | 要叠加的文字内容。                                                                                           |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`conditioning`、`text`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPTextEncodeControlnet 端口与连线示意](/svg/CLIPTextEncodeControlnet.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [ClipTextEncode](/nodes/03/CLIPTextEncode.md) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [应用风格模型](/nodes/03/StyleModelApply.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md) · [PiD 条件处理](/nodes/03/PiDConditioning.md) · [多参考潜空间](/nodes/03/ReferenceMultiLatent.md) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md) · [保存条件](/nodes/03/SaveConditioning.md)
