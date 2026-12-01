> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Beta采样调度器（BetaSamplingScheduler）

<div class="node-meta"><code>BetaSamplingScheduler</code><span>model/sampling/schedulers</span><span>角色：噪声调度表</span></div>

BetaSamplingScheduler 节点使用 beta 调度算法为采样过程生成一系列噪声水平（sigmas）。它接收一个模型和配置参数，以创建自定义的噪声调度，从而控制图像生成过程中的去噪过程。该调度器允许通过 alpha 和 beta 参数对噪声降低轨迹进行微调。

## 参数

| 参数      | 类型           | 默认 / 范围             | 说明                                                       |
| ------- | ------------ | ------------------- | -------------------------------------------------------- |
| `model` | MODEL · 扩散模型 | —（连线输入）             | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `steps` | INT          | 1 \~ 10000          | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。 |
| `alpha` | FLOAT        | 0.0 \~ 50.0，步长 0.01 | beta 调度器的 alpha 参数，控制调度曲线（默认值：0.6，高级参数）                  |
| `beta`  | FLOAT        | 0.0 \~ 50.0，步长 0.01 | beta 调度器的 beta 参数，控制调度曲线（默认值：0.6，高级参数）                   |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `model`、`steps`（20）、`alpha`（0.6） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `SamplerCustomAdvanced`。输出类型是 SIGMAS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![BetaSamplingScheduler 端口与连线示意](/svg/BetaSamplingScheduler.svg)

## 同类节点

[基本调度器](/nodes/02/BasicScheduler.md) · [Karras调度器](/nodes/02/KarrasScheduler.md) · [AlignYourSteps调度器](/nodes/02/AlignYourStepsScheduler.md) · [Exponential调度器](/nodes/02/ExponentialScheduler.md) · [Flux2调度器](/nodes/02/Flux2Scheduler.md) · [GITS调度器](/nodes/02/GITSScheduler.md) · [Ideogram 4 调度器](/nodes/02/Ideogram4Scheduler.md) · [LTXV调度器](/nodes/02/LTXVScheduler.md) · [Laplace调度器](/nodes/02/LaplaceScheduler.md) · [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler.md) · [Polyexponential调度器](/nodes/02/PolyexponentialScheduler.md) · [SDTurbo调度器](/nodes/02/SDTurboScheduler.md)
