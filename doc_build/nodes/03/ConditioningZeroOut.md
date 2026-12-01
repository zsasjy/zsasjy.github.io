> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 条件零化（ConditioningZeroOut）

<div class="node-meta"><code>ConditioningZeroOut</code><span>model/conditioning/transform</span><span>角色：条件修饰</span></div>

此节点将 conditioning 数据结构中的特定元素归零，从而有效消除它们在后续处理步骤中的影响。它专为高级 conditioning 操作设计，在这些操作中需要直接操控 conditioning 的内部表示。

## 参数

| 参数             | 类型                | 默认 / 范围 | 说明                                                      |
| -------------- | ----------------- | ------- | ------------------------------------------------------- |
| `conditioning` | CONDITIONING · 条件 | —（连线输入） | 修改后的 conditioning 数据结构，其中 `pooled_output` 元素在适用处已被设置为零。 |

## 输出

| 输出 | 类型           | 说明 |
| -- | ------------ | -- |
| 条件 | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ConditioningZeroOut 端口与连线示意](/svg/ConditioningZeroOut.svg)

## 同类节点

[条件平均](/nodes/03/ConditioningAverage.md) · [条件合并](/nodes/03/ConditioningCombine.md) · [条件连接](/nodes/03/ConditioningConcat.md) · [条件采样区域](/nodes/03/ConditioningSetArea.md) · [条件遮罩](/nodes/03/ConditioningSetMask.md) · [设置条件时间](/nodes/03/ConditioningSetTimestepRange.md) · [ConditioningMultiply](/nodes/03/ConditioningMultiply.md) · [条件采样区域（系数）](/nodes/03/ConditioningSetAreaPercentage.md) · [调节设置区域百分比视频](/nodes/03/ConditioningSetAreaPercentageVideo.md) · [条件采样区域强度](/nodes/03/ConditioningSetAreaStrength.md)
