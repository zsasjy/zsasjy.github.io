---
title: "Flux2调度器（Flux2Scheduler）"
description: "生成每一步对应的噪声强度序列（sigmas），决定自定义采样流程的步长曲线。"
sidebar: false
---

<div class="node-meta"><code>Flux2Scheduler</code><span>model/sampling/schedulers</span><span>角色：噪声调度表</span></div>

Flux2Scheduler 生成用于去噪过程的噪声水平序列（sigmas），专门针对 Flux 模型定制。它根据去噪步数和目标图像尺寸计算调度，这会影响图像生成过程中噪声去除的进程。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `steps` | INT | 1 ~ 4096 | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。 |
| `width` | INT | 16 ~ 16384 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height` | INT | 16 ~ 16384 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：—（部分变体接 MODEL）
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `steps`（20）、`width`（1024）、`height`（1024） 开始填就能跑起来。输出通常接 `SamplerCustomAdvanced`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![Flux2Scheduler 端口与连线示意](/svg/Flux2Scheduler.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[基本调度器](/nodes/02/BasicScheduler) · [Karras调度器](/nodes/02/KarrasScheduler) · [AlignYourSteps调度器](/nodes/02/AlignYourStepsScheduler) · [Beta采样调度器](/nodes/02/BetaSamplingScheduler) · [Exponential调度器](/nodes/02/ExponentialScheduler) · [GITS调度器](/nodes/02/GITSScheduler) · [Ideogram 4 调度器](/nodes/02/Ideogram4Scheduler) · [LTXV调度器](/nodes/02/LTXVScheduler) · [Laplace调度器](/nodes/02/LaplaceScheduler) · [OptimalSteps调度器](/nodes/02/OptimalStepsScheduler) · [Polyexponential调度器](/nodes/02/PolyexponentialScheduler) · [SDTurbo调度器](/nodes/02/SDTurboScheduler)

