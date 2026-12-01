> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Hunyuan3Dv2条件（Hunyuan3Dv2Conditioning）

<div class="node-meta"><code>Hunyuan3Dv2Conditioning</code><span>model/conditioning/hunyuan 3d</span><span>角色：条件编码</span></div>

Hunyuan3Dv2Conditioning 节点处理 CLIP 视觉输出，为 3D 模型生成条件数据。它从视觉输出中提取最后的隐藏状态嵌入，并创建正条件和负条件对。正条件使用实际的嵌入，而负条件使用形状相同的零值嵌入。

## 参数

| 参数                   | 类型                 | 默认 / 范围 | 说明                       |
| -------------------- | ------------------ | ------- | ------------------------ |
| `clip_vision_output` | CLIP_VISION_OUTPUT | —（连线输入） | 把提示词编码成条件的文本塔，必须与模型家族匹配。 |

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

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip_vision_output` 开始填就能跑起来。典型接法：`CLIPVisionEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Hunyuan3Dv2Conditioning 端口与连线示意](/svg/Hunyuan3Dv2Conditioning.svg)

## 同类节点

[Hunyuan3Dv2条件多视角](/nodes/03/Hunyuan3Dv2ConditioningMultiView.md)
