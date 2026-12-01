> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型合并 SD2（ModelMergeSD2）

<div class="node-meta"><code>ModelMergeSD2</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

针对 Stable Diffusion 2.x 结构的分层合并节点，可对 UNet 各层单独设定混合比例。

## 参数

| 参数                  | 类型           | 默认 / 范围            | 说明        |
| ------------------- | ------------ | ------------------ | --------- |
| `model1`            | MODEL · 扩散模型 | —（连线输入）            | —         |
| `model2`            | MODEL · 扩散模型 | —（连线输入）            | —         |
| `time_embed.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —         |
| `label_emb.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —         |
| `input_blocks.0.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.1.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.2.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.3.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.4.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.5.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.6.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.7.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.8.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.9.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.10.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `input_blocks.11.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `middle_block.0.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —         |
| `middle_block.1.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —         |
| `middle_block.2.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —         |
| `output_blocks.0.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.1.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.2.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.3.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.4.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.5.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.6.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.7.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.8.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.9.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.10.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `output_blocks.11.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输出值。 |
| `out.`              | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —         |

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

![ModelMergeSD2 端口与连线示意](/svg/ModelMergeSD2.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)
