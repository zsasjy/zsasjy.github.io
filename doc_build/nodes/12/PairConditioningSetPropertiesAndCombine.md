> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 条件对设置属性合并（PairConditioningSetPropertiesAndCombine）

<div class="node-meta"><code>PairConditioningSetPropertiesAndCombine</code><span>advanced/hooks/cond pair</span><span>角色：条件修饰</span></div>

PairConditioningSetPropertiesAndCombine 节点通过将新的条件数据应用于现有的正面和负面条件输入，来修改和组合条件对。它允许您调整所应用条件的强度，并控制条件区域的设置方式。此节点特别适用于需要将多个条件源混合在一起的进阶条件处理工作流程。

## 参数

| 参数              | 类型                | 默认 / 范围             | 说明                          |
| --------------- | ----------------- | ------------------- | --------------------------- |
| `positive`      | CONDITIONING · 条件 | —（连线输入）             | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative`      | CONDITIONING · 条件 | —（连线输入）             | 你不希望出现的内容，CFG>1 时才生效。       |
| `positive_NEW`  | CONDITIONING · 条件 | —（连线输入）             | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative_NEW`  | CONDITIONING · 条件 | —（连线输入）             | 你不希望出现的内容，CFG>1 时才生效。       |
| `strength`      | FLOAT             | 0.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。 |
| `set_cond_area` | COMBO             | default、mask bounds | —                           |
| `mask`（选填）      | MASK · 遮罩         | —（连线输入）             | 白色区域参与运算。                   |
| `hooks`（选填）     | HOOKS · 钩子        | —（连线输入）             | —                           |
| `timesteps`（选填） | TIMESTEPS_RANGE   | —（连线输入）             | —                           |

## 输出

| 输出       | 类型           | 说明 |
| -------- | ------------ | -- |
| positive | CONDITIONING | 条件 |
| negative | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`positive_NEW` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![PairConditioningSetPropertiesAndCombine 端口与连线示意](/svg/PairConditioningSetPropertiesAndCombine.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[条件对合并](/nodes/12/PairConditioningCombine.md) · [双路条件默认合并](/nodes/12/PairConditioningSetDefaultCombine.md) · [条件对设置属性](/nodes/12/PairConditioningSetProperties.md)
