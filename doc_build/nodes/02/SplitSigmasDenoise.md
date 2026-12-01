> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 分离Sigma降噪（SplitSigmasDenoise）

<div class="node-meta"><code>SplitSigmasDenoise</code><span>model/sampling/sigmas</span><span>角色：噪声调度表</span><span class="star">★ 常用节点</span></div>

SplitSigmasDenoise 节点根据去噪强度参数将一串 sigma 值序列分为两部分。它将输入的 sigmas 拆分为高 sigma 序列和低 sigma 序列，拆分点由总步数（sigma 值数量减一）乘以 `denoise` 因子确定。这样可以将噪声调度划分为不同强度区间，以便进行专门处理。

## 参数

| 参数        | 类型           | 默认 / 范围            | 说明                                           |
| --------- | ------------ | ------------------ | -------------------------------------------- |
| `sigmas`  | SIGMAS · 调度表 | —（连线输入）            | 输入的 sigma 值序列，表示噪声调度                         |
| `denoise` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 1.0 = 完全重绘；0.4-0.6 图生图保留原构图；局部重绘常用 0.6-0.85。 |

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

属于「噪声调度表」类节点，向下游提供采样调度表。从 `sigmas`、`denoise`（1.0） 开始填就能跑起来。典型接法：`BasicScheduler` → 本节点 → `SamplerCustomAdvanced`。注意：降噪强度是图生图的核心旋钮：0.3-0.45 微调风格，0.55-0.7 换风格，0.85 以上接近重绘。

## 端口与连线示意

![SplitSigmasDenoise 端口与连线示意](/svg/SplitSigmasDenoise.svg)

## 实战提示

- 降噪强度是图生图的核心旋钮：0.3-0.45 微调风格，0.55-0.7 换风格，0.85 以上接近重绘。

## 同类节点

[翻转Sigma](/nodes/02/FlipSigmas.md) · [自定义Sigmas](/nodes/02/ManualSigmas.md) · [设置第一个Sigma](/nodes/02/SetFirstSigma.md) · [分离Sigma](/nodes/02/SplitSigmas.md) · [插值扩展Sigmas](/nodes/02/ExtendIntermediateSigmas.md) · [采样比到Sigma](/nodes/02/SamplingPercentToSigma.md)
