> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Hunyuan3Dv2条件多视角（Hunyuan3Dv2ConditioningMultiView）

<div class="node-meta"><code>Hunyuan3Dv2ConditioningMultiView</code><span>model/conditioning/hunyuan 3d</span><span>角色：条件编码</span></div>

Hunyuan3Dv2ConditioningMultiView 节点会将最多四个视角（front、left、back 和 right）的 CLIP 视觉输出组合成单个多视角条件。每个提供的视角都会在其 CLIP 视觉嵌入上添加位置编码，然后将得到的嵌入拼接起来。该节点基于组合后的嵌入输出一个正向条件，并输出一个用相同形状的零填充的负向条件。

## 参数

| 参数          | 类型                 | 默认 / 范围 | 说明       |
| ----------- | ------------------ | ------- | -------- |
| `front`（选填） | CLIP_VISION_OUTPUT | —（连线输入） | —        |
| `left`（选填）  | CLIP_VISION_OUTPUT | —（连线输入） | 向左侧扩展像素。 |
| `back`（选填）  | CLIP_VISION_OUTPUT | —（连线输入） | —        |
| `right`（选填） | CLIP_VISION_OUTPUT | —（连线输入） | 向右侧扩展像素。 |

## 输出

| 输出       | 类型           | 说明 |
| -------- | ------------ | -- |
| positive | CONDITIONING | 条件 |
| negative | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPVisionEncode
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `front`、`left`、`back` 开始填就能跑起来。典型接法：`CLIPVisionEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Hunyuan3Dv2ConditioningMultiView 端口与连线示意](/svg/Hunyuan3Dv2ConditioningMultiView.svg)

## 同类节点

[Hunyuan3Dv2条件](/nodes/03/Hunyuan3Dv2Conditioning.md)
