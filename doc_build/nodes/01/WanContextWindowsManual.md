> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WAN上下文窗口（手动）（WanContextWindowsManual）

<div class="node-meta"><code>WanContextWindowsManual</code><span>model/patch</span><span>角色：模型补丁</span></div>

WAN 上下文窗口（手动）节点允许你手动为 Wan 风格视频模型配置上下文窗口。它会在采样过程中应用这些设置，让你能够控制窗口长度、重叠、调度以及模型处理视频时使用的融合方法。上下文长度和重叠以实际帧为单位指定，并在内部转换为模型的 2D 处理所需的值。

## 参数

| 参数                       | 类型           | 默认 / 范围                                                 | 说明                                                                 |
| ------------------------ | ------------ | ------------------------------------------------------- | ------------------------------------------------------------------ |
| `model`                  | MODEL · 扩散模型 | —（连线输入）                                                 | 应用了上下文窗口配置的模型。                                                     |
| `context_length`         | INT          | 1 \~ 16384，步长 4                                         | —                                                                  |
| `context_overlap`        | INT          | ≥ 0                                                     | —                                                                  |
| `context_schedule`       | COMBO        | standard_static、standard_uniform、looped_uniform、batched | —                                                                  |
| `context_stride`         | INT          | ≥ 1                                                     | —                                                                  |
| `closed_loop`            | BOOLEAN · 布尔 | true / false                                            | —                                                                  |
| `fuse_method`            | COMBO        | pyramid、relative、flat、overlap-linear                    | —                                                                  |
| `freenoise`              | BOOLEAN · 布尔 | true / false                                            | 是否应用 FreeNoise 噪声重排，以改善窗口混合效果（默认值：True）。                           |
| `retain_first_frame`     | BOOLEAN · 布尔 | true / false                                            | 在每个上下文窗口中保留第一个 I2V 帧（可能有助于保留初始参考）（默认值：False）。                      |
| `split_conds_to_windows` | BOOLEAN · 布尔 | true / false                                            | 是否根据区域索引将多个 conditioning（由 ConditionCombine 创建）拆分到每个窗口（默认值：False）。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`context_length`（81）、`context_overlap`（30） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![WanContextWindowsManual 端口与连线示意](/svg/WanContextWindowsManual.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [缩放ROPE](/nodes/01/ScaleROPE.md)
