> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 分离Sigma（SplitSigmas）

<div class="node-meta"><code>SplitSigmas</code><span>model/sampling/sigmas</span><span>角色：噪声调度表</span><span class="star">★ 常用节点</span></div>

SplitSigmas 节点用于根据指定步长将 sigma 值序列分割为两部分。此功能对于需要对 sigma 序列的初始部分和后续部分进行不同处理或操作的场景至关重要，能够更灵活、更有针对性地操控这些值。

## 参数

| 参数       | 类型           | 默认 / 范围    | 说明                                                                      |
| -------- | ------------ | ---------- | ----------------------------------------------------------------------- |
| `sigmas` | SIGMAS · 调度表 | —（连线输入）    | 'sigmas' 参数表示待分割的 sigma 值序列。它对于确定分割点以及生成的两个 sigma 值序列至关重要，直接影响节点的执行与结果。 |
| `step`   | INT          | 0 \~ 10000 | 增减间隔。                                                                   |

## 输出

| 输出          | 类型     | 说明  |
| ----------- | ------ | --- |
| high_sigmas | SIGMAS | 调度表 |
| low_sigmas  | SIGMAS | 调度表 |

## 怎么接

- **上游**：BasicScheduler / KarrasScheduler
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `sigmas`、`step`（0） 开始填就能跑起来。典型接法：`BasicScheduler` → 本节点 → `SamplerCustomAdvanced`。输出类型是 SIGMAS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SplitSigmas 端口与连线示意](/svg/SplitSigmas.svg)

## 同类节点

[翻转Sigma](/nodes/02/FlipSigmas.md) · [自定义Sigmas](/nodes/02/ManualSigmas.md) · [设置第一个Sigma](/nodes/02/SetFirstSigma.md) · [分离Sigma降噪](/nodes/02/SplitSigmasDenoise.md) · [插值扩展Sigmas](/nodes/02/ExtendIntermediateSigmas.md) · [采样比到Sigma](/nodes/02/SamplingPercentToSigma.md)
