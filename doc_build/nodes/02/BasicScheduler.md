> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 基本调度器（BasicScheduler）

<div class="node-meta"><code>BasicScheduler</code><span>model/sampling/schedulers</span><span>角色：噪声调度表</span><span class="star">★ 常用节点</span></div>

`BasicScheduler` 节点旨在根据提供的 `scheduler`、`model` 和去噪参数，为扩散模型计算一组 sigma 值序列。它会根据 `denoise` 因子动态调整总步数，以微调扩散过程，为高级采样流程中需要精细控制的不同阶段（例如多阶段采样）提供精确的“配方”。

## 参数

| 参数          | 类型           | 默认 / 范围                                      | 说明                                                        |
| ----------- | ------------ | -------------------------------------------- | --------------------------------------------------------- |
| `model`     | MODEL · 扩散模型 | —（连线输入）                                      | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。  |
| `scheduler` | COMBO        | simple、sgm_uniform、karras、exponential …共 9 项 | 决定每步噪声水平。karras、normal、beta、sgm_uniform 常用；karras 低步数表现好。 |
| `steps`     | INT          | 1 \~ 10000                                   | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。  |
| `denoise`   | FLOAT        | 0.0 \~ 1.0，步长 0.01                           | 1.0 = 完全重绘；0.4-0.6 图生图保留原构图；局部重绘常用 0.6-0.85。              |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `model`、`scheduler`（simple、sgm_uniform、karras、exponential …共 9 项）、`steps`（20） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `SamplerCustomAdvanced`。注意：降噪强度是图生图的核心旋钮：0.3-0.45 微调风格，0.55-0.7 换风格，0.85 以上接近重绘。

## 端口与连线示意

![BasicScheduler 端口与连线示意](/svg/BasicScheduler.svg)

## 实战提示

- 降噪强度是图生图的核心旋钮：0.3-0.45 微调风格，0.55-0.7 换风格，0.85 以上接近重绘。

## 同类节点

[Karras调度器](/nodes/02/KarrasScheduler.md) · [AlignYourSteps调度器](/nodes/02/AlignYourStepsScheduler.md) · [Beta采样调度器](/nodes/02/BetaSamplingScheduler.md) · [Exponential调度器](/nodes/02/ExponentialScheduler.md) · [Flux2调度器](/nodes/02/Flux2Scheduler.md) · [GITS调度器](/nodes/02/GITSScheduler.md) · [Ideogram 4 调度器](/nodes/02/Ideogram4Scheduler.md) · [LTXV调度器](/nodes/02/LTXVScheduler.md) · [Laplace调度器](/nodes/02/LaplaceScheduler.md) · [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler.md) · [Polyexponential调度器](/nodes/02/PolyexponentialScheduler.md) · [SDTurbo调度器](/nodes/02/SDTurboScheduler.md)
