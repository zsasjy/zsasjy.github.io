> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# VPS调度器（VPScheduler）

<div class="node-meta"><code>VPScheduler</code><span>model/sampling/schedulers</span><span>角色：噪声调度表</span></div>

VPScheduler 节点旨在基于方差保持（VP）调度方法生成一系列噪声水平（sigma 值）。该序列对于指导扩散模型中的去噪过程至关重要，可实现图像或其他数据类型的受控生成。

## 参数

| 参数         | 类型    | 默认 / 范围               | 说明                                                       |
| ---------- | ----- | --------------------- | -------------------------------------------------------- |
| `steps`    | INT   | 1 \~ 10000            | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。 |
| `beta_d`   | FLOAT | 0.0 \~ 5000.0，步长 0.01 | 决定整体噪声水平分布，影响生成噪声水平的方差。                                  |
| `beta_min` | FLOAT | 0.0 \~ 5000.0，步长 0.01 | 设置噪声水平的最小边界，确保噪声不低于特定阈值。                                 |
| `eps_s`    | FLOAT | 0.0 \~ 1.0，步长 0.0001  | 调整起始 epsilon 值，微调扩散过程中的初始噪声水平。                           |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：—（部分变体接 MODEL）
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `steps`（20）、`beta_d`（19.9）、`beta_min`（0.1） 开始填就能跑起来。输出通常接 `SamplerCustomAdvanced`。输出类型是 SIGMAS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VPScheduler 端口与连线示意](/svg/VPScheduler.svg)

## 同类节点

[基本调度器](/nodes/02/BasicScheduler.md) · [Karras调度器](/nodes/02/KarrasScheduler.md) · [AlignYourSteps调度器](/nodes/02/AlignYourStepsScheduler.md) · [Beta采样调度器](/nodes/02/BetaSamplingScheduler.md) · [Exponential调度器](/nodes/02/ExponentialScheduler.md) · [Flux2调度器](/nodes/02/Flux2Scheduler.md) · [GITS调度器](/nodes/02/GITSScheduler.md) · [Ideogram 4 调度器](/nodes/02/Ideogram4Scheduler.md) · [LTXV调度器](/nodes/02/LTXVScheduler.md) · [Laplace调度器](/nodes/02/LaplaceScheduler.md) · [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler.md) · [Polyexponential调度器](/nodes/02/PolyexponentialScheduler.md)
