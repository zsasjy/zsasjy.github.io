> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（SD1）（ModelMergeSD1）

<div class="node-meta"><code>ModelMergeSD1</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

ModelMergeSD1 节点通过调整每个模型组件对结果的贡献程度，将两个 Stable Diffusion 1.x 模型混合在一起。它可以对时间嵌入、标签嵌入以及每个输入、中间和输出块进行单独控制，从而支持针对特定用例进行精细调优的模型合并。

## 参数

| 参数                  | 类型           | 默认 / 范围            | 说明                   |
| ------------------- | ------------ | ------------------ | -------------------- |
| `model1`            | MODEL · 扩散模型 | —（连线输入）            | —                    |
| `model2`            | MODEL · 扩散模型 | —（连线输入）            | —                    |
| `time_embed.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 时间嵌入层混合权重（默认值：1.0）   |
| `label_emb.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 标签嵌入层混合权重（默认值：1.0）   |
| `input_blocks.0.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 0 混合权重（默认值：1.0）  |
| `input_blocks.1.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 1 混合权重（默认值：1.0）  |
| `input_blocks.2.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 2 混合权重（默认值：1.0）  |
| `input_blocks.3.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 3 混合权重（默认值：1.0）  |
| `input_blocks.4.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 4 混合权重（默认值：1.0）  |
| `input_blocks.5.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 5 混合权重（默认值：1.0）  |
| `input_blocks.6.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 6 混合权重（默认值：1.0）  |
| `input_blocks.7.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 7 混合权重（默认值：1.0）  |
| `input_blocks.8.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 8 混合权重（默认值：1.0）  |
| `input_blocks.9.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 9 混合权重（默认值：1.0）  |
| `input_blocks.10.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 10 混合权重（默认值：1.0） |
| `input_blocks.11.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入块 11 混合权重（默认值：1.0） |
| `middle_block.0.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 中间块 0 混合权重（默认值：1.0）  |
| `middle_block.1.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 中间块 1 混合权重（默认值：1.0）  |
| `middle_block.2.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 中间块 2 混合权重（默认值：1.0）  |
| `output_blocks.0.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 0 混合权重（默认值：1.0）  |
| `output_blocks.1.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 1 混合权重（默认值：1.0）  |
| `output_blocks.2.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 2 混合权重（默认值：1.0）  |
| `output_blocks.3.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 3 混合权重（默认值：1.0）  |
| `output_blocks.4.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 4 混合权重（默认值：1.0）  |
| `output_blocks.5.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 5 混合权重（默认值：1.0）  |
| `output_blocks.6.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 6 混合权重（默认值：1.0）  |
| `output_blocks.7.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 7 混合权重（默认值：1.0）  |
| `output_blocks.8.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 8 混合权重（默认值：1.0）  |
| `output_blocks.9.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 9 混合权重（默认值：1.0）  |
| `output_blocks.10.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 10 混合权重（默认值：1.0） |
| `output_blocks.11.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输出块 11 混合权重（默认值：1.0） |
| `out.`              | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                    |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`time_embed.`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeSD1 端口与连线示意](/svg/ModelMergeSD1.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md) · [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)
