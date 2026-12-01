> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 条件默认合并（ConditioningSetDefaultCombine）

<div class="node-meta"><code>ConditioningSetDefaultCombine</code><span>advanced/hooks/cond single</span><span>角色：条件修饰</span></div>

把多段条件按「追加」语义合并，并允许设置默认生效区间。

## 参数

| 参数             | 类型                | 默认 / 范围 | 说明 |
| -------------- | ----------------- | ------- | -- |
| `cond`         | CONDITIONING · 条件 | —（连线输入） | —  |
| `cond_DEFAULT` | CONDITIONING · 条件 | —（连线输入） | —  |
| `hooks`（选填）    | HOOKS · 钩子        | —（连线输入） | —  |

## 输出

| 输出 | 类型           | 说明 |
| -- | ------------ | -- |
| 条件 | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `cond`、`cond_DEFAULT` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ConditioningSetDefaultCombine 端口与连线示意](/svg/ConditioningSetDefaultCombine.svg)

## 同类节点

[条件设置属性](/nodes/12/ConditioningSetProperties.md) · [条件设置属性合并](/nodes/12/ConditioningSetPropertiesAndCombine.md)
