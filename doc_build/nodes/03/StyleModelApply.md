> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 应用风格模型（StyleModelApply）

<div class="node-meta"><code>StyleModelApply</code><span>model/conditioning</span><span>角色：条件修饰</span><span class="star">★ 常用节点</span></div>

此节点将样式模型应用于给定的 conditioning，基于 CLIP 视觉模型的输出增强或改变其样式。它将样式模型的 conditioning 整合到现有的 conditioning 中，从而在生成过程中实现样式的无缝融合。 ### 必需

## 参数

| 参数                   | 类型                 | 默认 / 范围              | 说明                          |
| -------------------- | ------------------ | -------------------- | --------------------------- |
| `conditioning`       | CONDITIONING · 条件  | —（连线输入）              | 文本/图像编码后的条件张量。              |
| `style_model`        | STYLE_MODEL        | —（连线输入）              | 由 StyleModelLoader 加载的风格权重。 |
| `clip_vision_output` | CLIP_VISION_OUTPUT | —（连线输入）              | 把提示词编码成条件的文本塔，必须与模型家族匹配。    |
| `strength`           | FLOAT              | 0.0 \~ 10.0，步长 0.001 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |
| `strength_type`      | COMBO              | multiply、attn_bias   | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |

## 输出

| 输出 | 类型           | 说明 |
| -- | ------------ | -- |
| 条件 | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning`、`style_model`、`clip_vision_output` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![StyleModelApply 端口与连线示意](/svg/StyleModelApply.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer.md) · [ClipTextEncode](/nodes/03/CLIPTextEncode.md) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode.md) · [内补模型条件](/nodes/03/InpaintModelConditioning.md) · [参考Latent](/nodes/03/ReferenceLatent.md) · [音频编码器编码](/nodes/03/AudioEncoderEncode.md) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet.md) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart.md) · [PiD 条件处理](/nodes/03/PiDConditioning.md) · [多参考潜空间](/nodes/03/ReferenceMultiLatent.md) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio.md) · [保存条件](/nodes/03/SaveConditioning.md)
