> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 条件对合并（PairConditioningCombine）

<div class="node-meta"><code>PairConditioningCombine</code><span>advanced/hooks/cond pair</span><span>角色：条件修饰</span></div>

PairConditioningCombine 节点将两组独立的条件配对（每组包含一个正向条件和一个负向条件）合并为一组组合配对。它从两个不同来源获取正向和负向条件，并使用 ComfyUI 的内部逻辑进行组合，最终输出一个正向条件和一个负向条件。此节点为实验性功能，专为高级条件操控工作流设计。

## 参数

| 参数           | 类型                | 默认 / 范围 | 说明                          |
| ------------ | ----------------- | ------- | --------------------------- |
| `positive_A` | CONDITIONING · 条件 | —（连线输入） | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative_A` | CONDITIONING · 条件 | —（连线输入） | 你不希望出现的内容，CFG>1 时才生效。       |
| `positive_B` | CONDITIONING · 条件 | —（连线输入） | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative_B` | CONDITIONING · 条件 | —（连线输入） | 你不希望出现的内容，CFG>1 时才生效。       |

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

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive_A`、`negative_A`、`positive_B` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![PairConditioningCombine 端口与连线示意](/svg/PairConditioningCombine.svg)

## 同类节点

[双路条件默认合并](/nodes/12/PairConditioningSetDefaultCombine.md) · [条件对设置属性](/nodes/12/PairConditioningSetProperties.md) · [条件对设置属性合并](/nodes/12/PairConditioningSetPropertiesAndCombine.md)
