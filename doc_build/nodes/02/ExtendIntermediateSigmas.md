> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 插值扩展Sigmas（ExtendIntermediateSigmas）

<div class="node-meta"><code>ExtendIntermediateSigmas</code><span>model/sampling/sigmas</span><span>角色：噪声调度表</span></div>

ExtendIntermediateSigmas 节点接收现有的 sigma 值序列，并在它们之间插入额外的中间 sigma 值。它允许你指定要添加多少额外步数、用于插值的间距方法，以及可选的起始和结束 sigma 边界，以控制扩展在 sigma 序列中发生的位置。

## 参数

| 参数               | 类型           | 默认 / 范围                 | 说明                                                       |
| ---------------- | ------------ | ----------------------- | -------------------------------------------------------- |
| `sigmas`         | SIGMAS · 调度表 | —（连线输入）                 | 扩展后的 sigma 序列，其中插入了额外的中间值                                |
| `steps`          | INT          | 1 \~ 100                | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。 |
| `start_at_sigma` | FLOAT        | -1.0 \~ 20000.0，步长 0.01 | 区间起始，可为负。                                                |
| `end_at_sigma`   | FLOAT        | 0.0 \~ 20000.0，步长 0.01  | 区间结束，不含。                                                 |
| `spacing`        | COMBO        | linear、cosine、sine      | —                                                        |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：BasicScheduler / KarrasScheduler
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `sigmas`、`steps`（2）、`start_at_sigma`（-1.0） 开始填就能跑起来。典型接法：`BasicScheduler` → 本节点 → `SamplerCustomAdvanced`。输出类型是 SIGMAS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ExtendIntermediateSigmas 端口与连线示意](/svg/ExtendIntermediateSigmas.svg)

## 同类节点

[翻转Sigma](/nodes/02/FlipSigmas.md) · [自定义Sigmas](/nodes/02/ManualSigmas.md) · [设置第一个Sigma](/nodes/02/SetFirstSigma.md) · [分离Sigma](/nodes/02/SplitSigmas.md) · [分离Sigma降噪](/nodes/02/SplitSigmasDenoise.md) · [采样比到Sigma](/nodes/02/SamplingPercentToSigma.md)
