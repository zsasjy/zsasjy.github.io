> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 条件连接（ConditioningConcat）

<div class="node-meta"><code>ConditioningConcat</code><span>model/conditioning/transform</span><span>角色：条件修饰</span><span class="star">★ 常用节点</span></div>

ConditioningConcat 节点用于拼接条件向量，具体操作是将 'conditioning_from' 向量合并到 'conditioning_to' 向量中。当需要将来自两个来源的条件信息合并为统一的表示时，此操作至关重要。

## 参数

| 参数                  | 类型                | 默认 / 范围 | 说明         |
| ------------------- | ----------------- | ------- | ---------- |
| `conditioning_to`   | CONDITIONING · 条件 | —（连线输入） | 被叠加/替换的条件。 |
| `conditioning_from` | CONDITIONING · 条件 | —（连线输入） | 提供内容的条件。   |

## 输出

| 输出 | 类型           | 说明 |
| -- | ------------ | -- |
| 条件 | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

把两个条件拼接起来，两段语义各自保留强度。

和 `ConditioningCombine` 的选择很简单：

- 两段描述的是**同一对象的不同方面**（人 + 服装）→ Concat
- 两段是**并列的风格倾向**（油画 + 水彩）→ Combine

接在提示词编码之后、采样器之前。

## 端口与连线示意

![ConditioningConcat 端口与连线示意](/svg/ConditioningConcat.svg)

## 同类节点

[条件平均](/nodes/03/ConditioningAverage.md) · [条件合并](/nodes/03/ConditioningCombine.md) · [条件采样区域](/nodes/03/ConditioningSetArea.md) · [条件遮罩](/nodes/03/ConditioningSetMask.md) · [设置条件时间](/nodes/03/ConditioningSetTimestepRange.md) · [ConditioningMultiply](/nodes/03/ConditioningMultiply.md) · [条件采样区域（系数）](/nodes/03/ConditioningSetAreaPercentage.md) · [调节设置区域百分比视频](/nodes/03/ConditioningSetAreaPercentageVideo.md) · [条件采样区域强度](/nodes/03/ConditioningSetAreaStrength.md) · [条件零化](/nodes/03/ConditioningZeroOut.md)
