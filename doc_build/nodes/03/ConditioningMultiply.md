> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ConditioningMultiply（ConditioningMultiply）

<div class="node-meta"><code>ConditioningMultiply</code><span>model/conditioning/transform</span><span>角色：条件修饰</span></div>

此节点将 conditioning 值乘以指定系数，使您能够缩放 conditioning 对生成过程的影响。其工作原理是将乘数同时应用于主 conditioning 张量和池化输出值。

## 参数

| 参数             | 类型                | 默认 / 范围                 | 说明                              |
| -------------- | ----------------- | ----------------------- | ------------------------------- |
| `conditioning` | CONDITIONING · 条件 | —（连线输入）                 | 经过乘法缩放后的 conditioning 数据        |
| `multiplier`   | FLOAT             | -100.0 \~ 100.0，步长 0.01 | 用于乘以 conditioning 值的系数（默认值：1.0） |

## 输出

| 输出 | 类型           | 说明 |
| -- | ------------ | -- |
| 条件 | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning`、`multiplier`（1.0） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ConditioningMultiply 端口与连线示意](/svg/ConditioningMultiply.svg)

## 同类节点

[条件平均](/nodes/03/ConditioningAverage.md) · [条件合并](/nodes/03/ConditioningCombine.md) · [条件连接](/nodes/03/ConditioningConcat.md) · [条件采样区域](/nodes/03/ConditioningSetArea.md) · [条件遮罩](/nodes/03/ConditioningSetMask.md) · [设置条件时间](/nodes/03/ConditioningSetTimestepRange.md) · [条件采样区域（系数）](/nodes/03/ConditioningSetAreaPercentage.md) · [调节设置区域百分比视频](/nodes/03/ConditioningSetAreaPercentageVideo.md) · [条件采样区域强度](/nodes/03/ConditioningSetAreaStrength.md) · [条件零化](/nodes/03/ConditioningZeroOut.md)
