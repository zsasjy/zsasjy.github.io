> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV调度器（LTXVScheduler）

<div class="node-meta"><code>LTXVScheduler</code><span>model/sampling/schedulers</span><span>角色：噪声调度表</span></div>

LTXVScheduler 节点为自定义采样过程生成 sigma 值。它根据所提供 latent 中的 token 数量计算噪声调度，或在未连接 latent 时使用默认的 4096 个 token，并且可以选择性地拉伸 sigma 值，使最终值与指定的 `terminal` 值相匹配。

## 参数

| 参数           | 类型           | 默认 / 范围              | 说明                                                                  |
| ------------ | ------------ | -------------------- | ------------------------------------------------------------------- |
| `steps`      | INT          | 1 \~ 10000           | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。            |
| `max_shift`  | FLOAT        | 0.0 \~ 100.0，步长 0.01 | Flow 类模型（Flux 等）的采样偏移，分辨率越高越需要调大。                                   |
| `base_shift` | FLOAT        | 0.0 \~ 100.0，步长 0.01 | Flow 匹配模型的时间步偏移基准，通常保持默认。                                           |
| `stretch`    | BOOLEAN · 布尔 | true / false         | —                                                                   |
| `terminal`   | FLOAT        | 0.0 \~ 0.99，步长 0.01  | —                                                                   |
| `latent`（选填） | LATENT · 潜空间 | —（连线输入）              | 可选的 latent 输入，用于计算 sigma 调整所需的 token 数量。未提供时，使用默认的 4096 个 token 数量。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `steps`（20）、`max_shift`（2.05）、`base_shift`（0.95） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `SamplerCustomAdvanced`。输出类型是 SIGMAS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVScheduler 端口与连线示意](/svg/LTXVScheduler.svg)

## 同类节点

[基本调度器](/nodes/02/BasicScheduler.md) · [Karras调度器](/nodes/02/KarrasScheduler.md) · [AlignYourSteps调度器](/nodes/02/AlignYourStepsScheduler.md) · [Beta采样调度器](/nodes/02/BetaSamplingScheduler.md) · [Exponential调度器](/nodes/02/ExponentialScheduler.md) · [Flux2调度器](/nodes/02/Flux2Scheduler.md) · [GITS调度器](/nodes/02/GITSScheduler.md) · [Ideogram 4 调度器](/nodes/02/Ideogram4Scheduler.md) · [Laplace调度器](/nodes/02/LaplaceScheduler.md) · [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler.md) · [Polyexponential调度器](/nodes/02/PolyexponentialScheduler.md) · [SDTurbo调度器](/nodes/02/SDTurboScheduler.md)
