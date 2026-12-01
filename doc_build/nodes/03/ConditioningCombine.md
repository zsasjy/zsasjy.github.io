> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 条件合并（ConditioningCombine）

<div class="node-meta"><code>ConditioningCombine</code><span>model/conditioning/transform</span><span>角色：条件修饰</span><span class="star">★ 常用节点</span></div>

此节点将两个条件输入合并为单个输出，有效融合其信息。两个条件通过列表拼接方式进行组合。

- 对比下方两组内容：左侧使用 ConditioningCombine 节点，右侧显示正常输出。
- 在此示例中，`Conditioning Combine` 中使用的两个条件具有同等重要性。因此，你可以对图像风格、主体特征等使用不同的文本编码，使提示词特征更完整地输出。第二个提示词使用了合并后的完整提示词，但语义理解可能会编码出完全不同的条件。
- 使用此节点，你可以实现：

## 参数

| 参数               | 类型                | 默认 / 范围 | 说明             |
| ---------------- | ----------------- | ------- | -------------- |
| `conditioning_1` | CONDITIONING · 条件 | —（连线输入） | 文本/图像编码后的条件张量。 |
| `conditioning_2` | CONDITIONING · 条件 | —（连线输入） | 文本/图像编码后的条件张量。 |

## 输出

| 输出 | 类型           | 说明 |
| -- | ------------ | -- |
| 条件 | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

把两个 CONDITIONING 合并成一个，两段提示词同时生效、权重均等。

典型用法：一个编码描述主体，一个编码描述风格，合并后接 `KSampler.positive`。

和 `ConditioningConcat` 的区别：Combine 是取平均（两边互相稀释），Concat 是拼接（各自保持强度）。主体和风格都很强时用 Concat。

## 端口与连线示意

![ConditioningCombine 端口与连线示意](/svg/ConditioningCombine.svg)

## 同类节点

[条件平均](/nodes/03/ConditioningAverage.md) · [条件连接](/nodes/03/ConditioningConcat.md) · [条件采样区域](/nodes/03/ConditioningSetArea.md) · [条件遮罩](/nodes/03/ConditioningSetMask.md) · [设置条件时间](/nodes/03/ConditioningSetTimestepRange.md) · [ConditioningMultiply](/nodes/03/ConditioningMultiply.md) · [条件采样区域（系数）](/nodes/03/ConditioningSetAreaPercentage.md) · [调节设置区域百分比视频](/nodes/03/ConditioningSetAreaPercentageVideo.md) · [条件采样区域强度](/nodes/03/ConditioningSetAreaStrength.md) · [条件零化](/nodes/03/ConditioningZeroOut.md)
