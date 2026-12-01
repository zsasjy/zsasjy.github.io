> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MiniMax H3 Sigma Shift（MiniMaxH3SigmaShift）

<div class="node-meta"><code>MiniMaxH3SigmaShift</code><span>model/patch/minimax</span><span>角色：模型补丁</span></div>

为 MiniMax H3 模型设置视频和音频流偏移值。视频偏移控制采样器的 sigma 调度，两个偏移值都会传递给模型的内部 transformer，供其从共享的基础网格中推导音频调度。

## 参数

| 参数            | 类型           | 默认 / 范围               | 说明                        |
| ------------- | ------------ | --------------------- | ------------------------- |
| `model`       | MODEL · 扩散模型 | —（连线输入）               | 已应用视频和音频 sigma 偏移设置的克隆模型。 |
| `shift_video` | FLOAT        | 0.01 \~ 100.0，步长 0.01 | —                         |
| `shift_audio` | FLOAT        | 0.01 \~ 100.0，步长 0.01 | —                         |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`shift_video`（12.0）、`shift_audio`（3.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![MiniMaxH3SigmaShift 端口与连线示意](/svg/MiniMaxH3SigmaShift.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[应用 MiniMax H3 Fun ControlNet](/nodes/01/MiniMaxH3FunControlNetApply.md)
