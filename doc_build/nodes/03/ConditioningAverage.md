> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 条件平均（ConditioningAverage）

<div class="node-meta"><code>ConditioningAverage</code><span>model/conditioning/transform</span><span>角色：条件修饰</span><span class="star">★ 常用节点</span></div>

`ConditioningAverage` 节点用于根据指定权重混合两组不同的条件（如文本提示），生成介于两者之间的新条件向量。通过调整权重参数，您可以灵活控制每组条件对最终结果的影响程度。该功能特别适用于提示插值、风格融合等高级应用场景。 如下图所示，通过调整 `conditioning_to` 的强度，您可以输出介于两个条件之间的结果。

## 参数

| 参数                         | 类型                | 默认 / 范围            | 说明             |
| -------------------------- | ----------------- | ------------------ | -------------- |
| `conditioning_to`          | CONDITIONING · 条件 | —（连线输入）            | 被叠加/替换的条件。     |
| `conditioning_from`        | CONDITIONING · 条件 | —（连线输入）            | 提供内容的条件。       |
| `conditioning_to_strength` | FLOAT             | 0.0 \~ 1.0，步长 0.01 | 文本/图像编码后的条件张量。 |

## 输出

| 输出 | 类型           | 说明 |
| -- | ------------ | -- |
| 条件 | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning_to`、`conditioning_from`、`conditioning_to_strength`（1.0） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ConditioningAverage 端口与连线示意](/svg/ConditioningAverage.svg)

## 同类节点

[条件合并](/nodes/03/ConditioningCombine.md) · [条件连接](/nodes/03/ConditioningConcat.md) · [条件采样区域](/nodes/03/ConditioningSetArea.md) · [条件遮罩](/nodes/03/ConditioningSetMask.md) · [设置条件时间](/nodes/03/ConditioningSetTimestepRange.md) · [ConditioningMultiply](/nodes/03/ConditioningMultiply.md) · [条件采样区域（系数）](/nodes/03/ConditioningSetAreaPercentage.md) · [调节设置区域百分比视频](/nodes/03/ConditioningSetAreaPercentageVideo.md) · [条件采样区域强度](/nodes/03/ConditioningSetAreaStrength.md) · [条件零化](/nodes/03/ConditioningZeroOut.md)
