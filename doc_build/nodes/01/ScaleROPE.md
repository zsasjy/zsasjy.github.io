> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 缩放ROPE（ScaleROPE）

<div class="node-meta"><code>ScaleROPE</code><span>model/patch</span><span>角色：模型补丁</span></div>

ScaleROPE 节点允许你通过分别对 X、Y 和 T（时间）分量应用独立的缩放和偏移因子，来修改模型的旋转位置编码（ROPE）。这是一个高级实验性节点，用于调整模型的位置编码行为。

## 参数

| 参数        | 类型           | 默认 / 范围                | 说明                                |
| --------- | ------------ | ---------------------- | --------------------------------- |
| `model`   | MODEL · 扩散模型 | —（连线输入）                | 已应用新的 ROPE 缩放和偏移参数的模型。            |
| `scale_x` | FLOAT        | 0.0 \~ 100.0，步长 0.1    | 应用于 ROPE 的 X 分量的缩放因子（默认值：1.0）。    |
| `shift_x` | FLOAT        | -256.0 \~ 256.0，步长 0.1 | 应用于 ROPE 的 X 分量的偏移值（默认值：0.0）。     |
| `scale_y` | FLOAT        | 0.0 \~ 100.0，步长 0.1    | 应用于 ROPE 的 Y 分量的缩放因子（默认值：1.0）。    |
| `shift_y` | FLOAT        | -256.0 \~ 256.0，步长 0.1 | 应用于 ROPE 的 Y 分量的偏移值（默认值：0.0）。     |
| `scale_t` | FLOAT        | 0.0 \~ 100.0，步长 0.1    | 应用于 ROPE 的 T（时间）分量的缩放因子（默认值：1.0）。 |
| `shift_t` | FLOAT        | -256.0 \~ 256.0，步长 0.1 | 应用于 ROPE 的 T（时间）分量的偏移值（默认值：0.0）。  |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`scale_x`（1.0）、`shift_x`（0.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![ScaleROPE 端口与连线示意](/svg/ScaleROPE.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)
