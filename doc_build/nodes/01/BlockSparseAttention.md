> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型稀疏注意力（BlockSparseAttention）

<div class="node-meta"><code>BlockSparseAttention</code><span>model/patch</span><span>角色：模型补丁</span></div>

**Block Sparse Attention** 节点会修改模型，使其注意力层仅关注输入中最相关的部分，而不是一次性处理所有内容，从而减少长序列所需的计算量。序列越长，节省越多，因为短序列通常使用普通（稠密）注意力更快。 ### 通用输入

## 参数

| 参数                  | 类型                    | 默认 / 范围                        | 说明                                                                                                                                                                                                                                                                                       |
| ------------------- | --------------------- | ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `model`             | MODEL · 扩散模型          | —（连线输入）                        | 已应用块稀疏注意力的模型。                                                                                                                                                                                                                                                                            |
| `selection`         | COMFY_DYNAMICCOMBO_V3 | —（连线输入）                        | 用于为完整 token 级注意力选择关键块的方法（显示为 `method`）。<br>`sol-attn`：稀疏在线注意力（Sparsifying Online Attention）为每个注意力头和查询块使用免训练的自适应阈值。<br>`sla`：稀疏线性注意力（Sparse-Linear Attention）保留固定百分比的最高分关键块；仅与为此模式训练的模型权重一起使用。<br>`vsa`：视频稀疏注意力（Video Sparse Attention，FastVideo）使用 3D 视频立方体分块和学习到的粗注意力分支；需要 FastH3 模型权重。 |
| `start_percent`     | FLOAT                 | 0.0 \~ 1.0，步长 0.01             | 稀疏注意力开始的百分比位置。在此点之前，注意力保持稠密。默认值：0.2。                                                                                                                                                                                                                                                     |
| `end_percent`       | FLOAT                 | 0.0 \~ 1.0，步长 0.01             | 稀疏注意力结束的百分比位置。在此点之后，注意力恢复为稠密。默认值：1.0。                                                                                                                                                                                                                                                    |
| `dense_blocks`      | STRING                | 文本                             | 始终以稠密方式运行的 Transformer 块，例如 '0, 1, 47-49'。默认值：""（空）。高级输入。                                                                                                                                                                                                                                |
| `min_tokens`        | INT                   | 0 \~ 1048576，步长 512            | 短于此长度的序列保持稠密。默认值：12288。高级输入。                                                                                                                                                                                                                                                             |
| `extra_tokens`      | INT                   | 0 \~ 256，步长 64                 | 每个查询块在其选定块之外额外关注的高分 token 数。值越接近稠密，注意力时间越长；推荐 256，0 表示禁用。对 VSA 忽略。默认值：256。高级输入。                                                                                                                                                                                                          |
| `sink_conditioning` | COMBO                 | exact_kv、exact_kv_and_rows、off | 仅适用于 MiniMax-H3。`exact_kv`：每个查询精确关注打包的文本/音频/参考行（约 3% 开销）。`exact_kv_and_rows`：额外将目标音频查询行以稠密方式运行（保持生成的音频完整）。`off` 禁用此行为。默认值："exact_kv_and_rows"。高级输入。                                                                                                                                      |
| `verbose`           | BOOLEAN · 布尔          | true / false                   | 记录每个注意力形状是使用了稀疏注意力，还是为何保持稠密。默认值：False。高级输入。                                                                                                                                                                                                                                              |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| model | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`selection`、`start_percent`（0.2） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![BlockSparseAttention 端口与连线示意](/svg/BlockSparseAttention.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（AuraFlow）](/nodes/01/ModelSamplingAuraFlow.md) · [采样算法（连续EDM）](/nodes/01/ModelSamplingContinuousEDM.md) · [采样算法（离散）](/nodes/01/ModelSamplingDiscrete.md) · [缩放CFG](/nodes/01/RescaleCFG.md) · [上下文窗口（手动）](/nodes/01/ContextWindowsManual.md) · [LTXV上下文窗口](/nodes/01/LTXVContextWindows.md) · [模型注意力后端](/nodes/01/ModelAttentionBackend.md) · [模型噪声尺度](/nodes/01/ModelNoiseScale.md) · [采样算法（连续V）](/nodes/01/ModelSamplingContinuousV.md) · [RenormCFG](/nodes/01/RenormCFG.md) · [缩放ROPE](/nodes/01/ScaleROPE.md) · [WAN上下文窗口（手动）](/nodes/01/WanContextWindowsManual.md)
