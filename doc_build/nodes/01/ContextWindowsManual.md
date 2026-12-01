> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 上下文窗口（手动）（ContextWindowsManual）

<div class="node-meta"><code>ContextWindowsManual</code><span>model/patch</span><span>角色：模型补丁</span></div>

Context Windows (Manual) 节点允许你在采样过程中为模型手动配置上下文窗口，创建具有指定长度、重叠大小和调度模式的重叠上下文片段，以便将数据划分为可管理的数据块进行处理，同时保持各片段之间的连续性。它提供了用于控制上下文窗口应用方式的高级选项，包括噪声重排、条件保留和因果窗口修复。此节点为实验性节点。

## 参数

| 参数                         | 类型           | 默认 / 范围                                                 | 说明                                                                                                                                                                           |
| -------------------------- | ------------ | ------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `model`                    | MODEL · 扩散模型 | —（连线输入）                                                 | 采样过程中应用了上下文窗口的模型。                                                                                                                                                            |
| `context_length`           | INT          | ≥ 1                                                     | —                                                                                                                                                                            |
| `context_overlap`          | INT          | ≥ 0                                                     | —                                                                                                                                                                            |
| `context_schedule`         | COMBO        | standard_static、standard_uniform、looped_uniform、batched | —                                                                                                                                                                            |
| `context_stride`           | INT          | ≥ 1                                                     | —                                                                                                                                                                            |
| `closed_loop`              | BOOLEAN · 布尔 | true / false                                            | —                                                                                                                                                                            |
| `fuse_method`              | COMBO        | pyramid、relative、flat、overlap-linear                    | —                                                                                                                                                                            |
| `dim`                      | INT          | 0 \~ 5                                                  | —                                                                                                                                                                            |
| `freenoise`                | BOOLEAN · 布尔 | true / false                                            | 是否应用 FreeNoise 噪声重排，以改善窗口混合（默认值：False）。                                                                                                                                      |
| `cond_retain_index_list`   | STRING       | 文本                                                      | 要在每个窗口的条件张量中保留的潜变量索引列表。对于拼接式（concat-style）I2V 模型（例如 Wan I2V、HunyuanVideo I2V、Cosmos I2V、SVD），编码后的起始图像位于 `c_concat` 条件通道中；将此参数设置为 `'0'` 会在每个窗口的 sub-pos 0 处保留该起始图像内容（默认值：""）。 |
| `split_conds_to_windows`   | BOOLEAN · 布尔 | true / false                                            | 是否根据区域索引将多个条件（由 ConditionCombine 创建）拆分到各个窗口（默认值：False）。                                                                                                                      |
| `latent_retain_index_list` | STRING       | 文本                                                      | 要在每个窗口的噪声潜变量本身中保留的潜变量索引列表。适用于参考内容（例如起始图像）直接位于噪声潜变量中而不是单独条件通道中的工作流（例如 LTXV、AnimateDiff 等 inplace 风格 I2V）。与 `cond_retain_index_list` 相互独立（默认值：""）。                             |
| `causal_window_fix`        | BOOLEAN · 布尔 | true / false                                            | 是否向非 0 索引的上下文窗口添加因果修复帧（默认值：True）。                                                                                                                                            |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`context_length`（16）、`context_overlap`（4） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![ContextWindowsManual 端口与连线示意](/svg/ContextWindowsManual.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [模型稀疏注意力](/nodes/01/BlockSparseAttention.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [缩放ROPE](/nodes/01/ScaleROPE.md) · [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)
