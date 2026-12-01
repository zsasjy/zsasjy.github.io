> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Ideogram 4 调度器（Ideogram4Scheduler）

<div class="node-meta"><code>Ideogram4Scheduler</code><span>model/sampling/schedulers</span><span>角色：噪声调度表</span></div>

Ideogram 4 Scheduler 节点根据 Ideogram 4 参考调度，为扩散采样过程生成一系列 sigma 值（噪声水平）。它会创建一条可适应图像尺寸的自定义噪声调度，并允许通过统计参数进行微调。

## 参数

| 参数       | 类型    | 默认 / 范围               | 说明                                                       |
| -------- | ----- | --------------------- | -------------------------------------------------------- |
| `steps`  | INT   | 1 \~ 200              | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。 |
| `width`  | INT   | 256 \~ 8192，步长 16     | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。             |
| `height` | INT   | 256 \~ 8192，步长 16     | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                     |
| `mu`     | FLOAT | -10.0 \~ 10.0，步长 0.05 | —                                                        |
| `std`    | FLOAT | 0.1 \~ 5.0，步长 0.05    | —                                                        |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：—（部分变体接 MODEL）
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `steps`（20）、`width`（1024）、`height`（1024） 开始填就能跑起来。输出通常接 `SamplerCustomAdvanced`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![Ideogram4Scheduler 端口与连线示意](/svg/Ideogram4Scheduler.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[基本调度器](/nodes/02/BasicScheduler.md) · [Karras调度器](/nodes/02/KarrasScheduler.md) · [AlignYourSteps调度器](/nodes/02/AlignYourStepsScheduler.md) · [Beta采样调度器](/nodes/02/BetaSamplingScheduler.md) · [Exponential调度器](/nodes/02/ExponentialScheduler.md) · [Flux2调度器](/nodes/02/Flux2Scheduler.md) · [GITS调度器](/nodes/02/GITSScheduler.md) · [LTXV调度器](/nodes/02/LTXVScheduler.md) · [Laplace调度器](/nodes/02/LaplaceScheduler.md) · [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler.md) · [Polyexponential调度器](/nodes/02/PolyexponentialScheduler.md) · [SDTurbo调度器](/nodes/02/SDTurboScheduler.md)
