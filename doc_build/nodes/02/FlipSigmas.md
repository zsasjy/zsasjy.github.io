> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 翻转Sigma（FlipSigmas）

<div class="node-meta"><code>FlipSigmas</code><span>model/sampling/sigmas</span><span>角色：噪声调度表</span><span class="star">★ 常用节点</span></div>

`FlipSigmas` 节点旨在通过反转扩散模型中使用的 sigma 值序列顺序，并确保如果第一个值原本为零则将其设为非零值，来操控该序列。此操作对于按相反顺序调整噪声水平至关重要，有助于在通过逐步减少数据噪声来运行的模型中进行生成过程。

## 参数

| 参数       | 类型           | 默认 / 范围 | 说明                                                            |
| -------- | ------------ | ------- | ------------------------------------------------------------- |
| `sigmas` | SIGMAS · 调度表 | —（连线输入） | 输出是修改后的 sigma 值序列，经过翻转和调整，以确保如果第一个值原本为零则将其设为非零值，可供后续扩散模型操作使用。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：BasicScheduler / KarrasScheduler
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `sigmas` 开始填就能跑起来。典型接法：`BasicScheduler` → 本节点 → `SamplerCustomAdvanced`。输出类型是 SIGMAS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![FlipSigmas 端口与连线示意](/svg/FlipSigmas.svg)

## 同类节点

[自定义Sigmas](/nodes/02/ManualSigmas.md) · [设置第一个Sigma](/nodes/02/SetFirstSigma.md) · [分离Sigma](/nodes/02/SplitSigmas.md) · [分离Sigma降噪](/nodes/02/SplitSigmasDenoise.md) · [插值扩展Sigmas](/nodes/02/ExtendIntermediateSigmas.md) · [采样比到Sigma](/nodes/02/SamplingPercentToSigma.md)
