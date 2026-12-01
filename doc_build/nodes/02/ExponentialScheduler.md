> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Exponential调度器（ExponentialScheduler）

<div class="node-meta"><code>ExponentialScheduler</code><span>model/sampling/schedulers</span><span>角色：噪声调度表</span></div>

`ExponentialScheduler` 节点旨在为扩散采样过程生成遵循指数调度的一系列 sigma 值。它提供了一种可定制的方法来控制扩散过程中每一步应用的噪声水平，从而实现对采样行为的精细调整。

## 参数

| 参数          | 类型    | 默认 / 范围               | 说明                                                       |
| ----------- | ----- | --------------------- | -------------------------------------------------------- |
| `steps`     | INT   | 1 \~ 10000            | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。 |
| `sigma_max` | FLOAT | 0.0 \~ 5000.0，步长 0.01 | 高斯模糊的扩散范围，越大越糊。                                          |
| `sigma_min` | FLOAT | 0.0 \~ 5000.0，步长 0.01 | 高斯模糊的扩散范围，越大越糊。                                          |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：—（部分变体接 MODEL）
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `steps`（20）、`sigma_max`（14.614642）、`sigma_min`（0.0291675） 开始填就能跑起来。输出通常接 `SamplerCustomAdvanced`。输出类型是 SIGMAS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ExponentialScheduler 端口与连线示意](/svg/ExponentialScheduler.svg)

## 同类节点

[基本调度器](/nodes/02/BasicScheduler.md) · [Karras调度器](/nodes/02/KarrasScheduler.md) · [AlignYourSteps调度器](/nodes/02/AlignYourStepsScheduler.md) · [Beta采样调度器](/nodes/02/BetaSamplingScheduler.md) · [Flux2调度器](/nodes/02/Flux2Scheduler.md) · [GITS调度器](/nodes/02/GITSScheduler.md) · [Ideogram 4 调度器](/nodes/02/Ideogram4Scheduler.md) · [LTXV调度器](/nodes/02/LTXVScheduler.md) · [Laplace调度器](/nodes/02/LaplaceScheduler.md) · [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler.md) · [Polyexponential调度器](/nodes/02/PolyexponentialScheduler.md) · [SDTurbo调度器](/nodes/02/SDTurboScheduler.md)
