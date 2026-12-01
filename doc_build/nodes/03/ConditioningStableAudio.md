> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# StableAudio条件（ConditioningStableAudio）

<div class="node-meta"><code>ConditioningStableAudio</code><span>model/conditioning/stable audio</span><span>角色：条件修饰</span></div>

ConditioningStableAudio 节点用于在音频生成时向正负条件输入中添加时序信息。它设置开始时间和总时长参数，帮助控制音频内容应在何时生成以及生成多长时间。该节点通过附加音频特定的时序元数据来修改现有条件数据。

## 参数

| 参数              | 类型                | 默认 / 范围              | 说明                          |
| --------------- | ----------------- | -------------------- | --------------------------- |
| `positive`      | CONDITIONING · 条件 | —（连线输入）              | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative`      | CONDITIONING · 条件 | —（连线输入）              | 你不希望出现的内容，CFG>1 时才生效。       |
| `seconds_start` | FLOAT             | 0.0 \~ 1000.0，步长 0.1 | —                           |
| `seconds_total` | FLOAT             | 0.0 \~ 1000.0，步长 0.1 | —                           |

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

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`seconds_start`（0.0） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ConditioningStableAudio 端口与连线示意](/svg/ConditioningStableAudio.svg)
