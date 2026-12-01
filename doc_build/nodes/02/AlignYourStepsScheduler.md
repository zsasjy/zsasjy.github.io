> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# AlignYourSteps调度器（AlignYourStepsScheduler）

<div class="node-meta"><code>AlignYourStepsScheduler</code><span>model/sampling/schedulers</span><span>角色：噪声调度表</span></div>

AlignYourStepsScheduler 节点会根据不同的模型类型为去噪过程生成 sigma 值（噪声水平）。它会为采样过程的每一步计算合适的噪声水平，并根据 `denoise` 参数调整总步数，从而帮助采样步数与不同扩散模型的具体需求相匹配。

## 参数

| 参数           | 类型    | 默认 / 范围            | 说明                                                       |
| ------------ | ----- | ------------------ | -------------------------------------------------------- |
| `model_type` | COMBO | SD1、SDXL、SVD       | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `steps`      | INT   | 1 \~ 10000         | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。 |
| `denoise`    | FLOAT | 0.0 \~ 1.0，步长 0.01 | 1.0 = 完全重绘；0.4-0.6 图生图保留原构图；局部重绘常用 0.6-0.85。             |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：—（部分变体接 MODEL）
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `model_type`（SD1、SDXL、SVD）、`steps`（10）、`denoise`（1.0） 开始填就能跑起来。输出通常接 `SamplerCustomAdvanced`。注意：降噪强度是图生图的核心旋钮：0.3-0.45 微调风格，0.55-0.7 换风格，0.85 以上接近重绘。

## 端口与连线示意

![AlignYourStepsScheduler 端口与连线示意](/svg/AlignYourStepsScheduler.svg)

## 实战提示

- 降噪强度是图生图的核心旋钮：0.3-0.45 微调风格，0.55-0.7 换风格，0.85 以上接近重绘。

## 同类节点

[基本调度器](/nodes/02/BasicScheduler.md) · [Karras调度器](/nodes/02/KarrasScheduler.md) · [Beta采样调度器](/nodes/02/BetaSamplingScheduler.md) · [Exponential调度器](/nodes/02/ExponentialScheduler.md) · [Flux2调度器](/nodes/02/Flux2Scheduler.md) · [GITS调度器](/nodes/02/GITSScheduler.md) · [Ideogram 4 调度器](/nodes/02/Ideogram4Scheduler.md) · [LTXV调度器](/nodes/02/LTXVScheduler.md) · [Laplace调度器](/nodes/02/LaplaceScheduler.md) · [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler.md) · [Polyexponential调度器](/nodes/02/PolyexponentialScheduler.md) · [SDTurbo调度器](/nodes/02/SDTurboScheduler.md)
