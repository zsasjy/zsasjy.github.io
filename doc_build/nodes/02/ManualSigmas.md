> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 自定义Sigmas（ManualSigmas）

<div class="node-meta"><code>ManualSigmas</code><span>model/sampling/sigmas</span><span>角色：噪声调度表</span><span class="star">★ 常用节点</span></div>

ManualSigmas 节点允许你为采样过程手动定义自定义的噪声水平序列（sigmas）。你以字符串形式输入一串数字，节点会将其转换为可供其他采样节点使用的 SIGMAS 张量。这适用于测试或创建特定的噪声调度。

## 参数

| 参数       | 类型     | 默认 / 范围 | 说明                         |
| -------- | ------ | ------- | -------------------------- |
| `sigmas` | STRING | 文本      | 包含从输入字符串中提取的 sigma 值序列的张量。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| SIGMAS | SIGMAS | 调度表 |

## 怎么接

- **上游**：—（部分变体接 MODEL）
- **下游**：SamplerCustomAdvanced / SplitSigmas
- **接线**：输出 SIGMAS 给 SamplerCustomAdvanced 的 `sigmas`，或先经 SplitSigmas / SetFirstSigma 改造；它决定了每一步的噪声水平，等价于传统流程里的「调度器 + 步数」。

## 使用案例

属于「噪声调度表」类节点，向下游提供采样调度表。从 `sigmas`（1, 0.5） 开始填就能跑起来。输出通常接 `SamplerCustomAdvanced`。输出类型是 SIGMAS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ManualSigmas 端口与连线示意](/svg/ManualSigmas.svg)

## 同类节点

[翻转Sigma](/nodes/02/FlipSigmas.md) · [设置第一个Sigma](/nodes/02/SetFirstSigma.md) · [分离Sigma](/nodes/02/SplitSigmas.md) · [分离Sigma降噪](/nodes/02/SplitSigmasDenoise.md) · [插值扩展Sigmas](/nodes/02/ExtendIntermediateSigmas.md) · [采样比到Sigma](/nodes/02/SamplingPercentToSigma.md)
