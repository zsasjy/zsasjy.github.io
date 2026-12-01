> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 设置第一个Sigma（SetFirstSigma）

<div class="node-meta"><code>SetFirstSigma</code><span>model/sampling/sigmas</span><span>角色：噪声调度表</span><span class="star">★ 常用节点</span></div>

SetFirstSigma 节点通过仅将序列中的第一个值替换为自定义 sigma 值来修改 sigma 序列。该节点接收一个现有的 sigma 序列和一个新的 sigma 值，然后返回一个新的 sigma 序列，其中除第一个值外的所有值保持不变。

## 参数

| 参数       | 类型           | 默认 / 范围                 | 说明                                 |
| -------- | ------------ | ----------------------- | ---------------------------------- |
| `sigmas` | SIGMAS · 调度表 | —（连线输入）                 | 修改后的 sigma 序列，第一个元素已替换为自定义 sigma 值 |
| `sigma`  | FLOAT        | 0.0 \~ 20000.0，步长 0.001 | 要设置为序列中第一个元素的新 sigma 值（默认值：136.0）  |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：BasicScheduler / KarrasScheduler
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `sigmas`、`sigma`（136.0） 开始填就能跑起来。典型接法：`BasicScheduler` → 本节点 → `SamplerCustomAdvanced`。输出类型是 SIGMAS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SetFirstSigma 端口与连线示意](/svg/SetFirstSigma.svg)

## 同类节点

[翻转Sigma](/nodes/02/FlipSigmas.md) · [自定义Sigmas](/nodes/02/ManualSigmas.md) · [分离Sigma](/nodes/02/SplitSigmas.md) · [分离Sigma降噪](/nodes/02/SplitSigmasDenoise.md) · [插值扩展Sigmas](/nodes/02/ExtendIntermediateSigmas.md) · [采样比到Sigma](/nodes/02/SamplingPercentToSigma.md)
