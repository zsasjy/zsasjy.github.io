> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV上下文窗口（LTXVContextWindows）

<div class="node-meta"><code>LTXVContextWindows</code><span>model/patch</span><span>角色：模型补丁</span></div>

此节点在采样期间为类 LTXV 模型设置上下文窗口。它将生成过程划分为重叠的窗口，以帮助管理内存使用并提升时间连贯性。

## 参数

| 参数                       | 类型           | 默认 / 范围                                                 | 说明                                                                     |
| ------------------------ | ------------ | ------------------------------------------------------- | ---------------------------------------------------------------------- |
| `model`                  | MODEL · 扩散模型 | —（连线输入）                                                 | 已应用上下文窗口以用于采样的模型。                                                      |
| `context_length`         | INT          | 1 \~ 16384，步长 8                                         | 上下文窗口的长度（以实际帧为单位）。必须为 8\*n + 1。（默认值：145）                               |
| `context_overlap`        | INT          | ≥ 0，步长 8                                                | 上下文窗口的重叠量（以实际帧为单位）。（默认值：40）                                            |
| `context_schedule`       | COMBO        | standard_static、standard_uniform、looped_uniform、batched | 用于上下文窗口的步数相关调度算法。（默认值："UNIFORM_STANDARD"）                              |
| `context_stride`         | INT          | ≥ 1                                                     | 上下文窗口的步幅；仅适用于均匀调度。（默认值：1）                                              |
| `closed_loop`            | BOOLEAN · 布尔 | true / false                                            | 是否闭合上下文窗口循环；仅适用于循环调度。（默认值：False）                                       |
| `fuse_method`            | COMBO        | pyramid、relative、flat、overlap-linear                    | 用于融合上下文窗口的方法。可用选项由 `ContextFuseMethods.LIST_STATIC` 定义。（默认值："PYRAMID"） |
| `freenoise`              | BOOLEAN · 布尔 | true / false                                            | 是否应用 FreeNoise 噪声混洗，可改善窗口融合效果。（默认值：True）                               |
| `retain_first_frame`     | BOOLEAN · 布尔 | true / false                                            | 在每个上下文窗口中保留第一个潜空间帧（可能有助于保留初始参考）。（默认值：False）                            |
| `split_conds_to_windows` | BOOLEAN · 布尔 | true / false                                            | 是否根据区域索引将多个条件（由 ConditionCombine 创建）拆分到各个窗口。（默认值：False）                |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`context_length`（145）、`context_overlap`（40） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![LTXVContextWindows 端口与连线示意](/svg/LTXVContextWindows.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [缩放ROPE](/nodes/01/ScaleROPE.md) · [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)
