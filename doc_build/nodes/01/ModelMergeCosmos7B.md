> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（COsmos7B）（ModelMergeCosmos7B）

<div class="node-meta"><code>ModelMergeCosmos7B</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

ModelMergeCosmos7B 节点通过特定组件的加权混合将两个 AI 模型合并在一起。它允许通过调整位置嵌入、Transformer 块和最后层的各个权重，对模型不同部分的组合方式进行细粒度控制。

## 参数

| 参数                    | 类型           | 默认 / 范围            | 说明                           |
| --------------------- | ------------ | ------------------ | ---------------------------- |
| `model1`              | MODEL · 扩散模型 | —（连线输入）            | —                            |
| `model2`              | MODEL · 扩散模型 | —（连线输入）            | —                            |
| `pos_embedder.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 位置嵌入器组件的权重（默认：1.0）           |
| `extra_pos_embedder.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 额外位置嵌入器组件的权重（默认：1.0）         |
| `x_embedder.`         | FLOAT        | 0.0 \~ 1.0，步长 0.01 | x 嵌入器组件的权重（默认：1.0）           |
| `t_embedder.`         | FLOAT        | 0.0 \~ 1.0，步长 0.01 | t 嵌入器组件的权重（默认：1.0）           |
| `affline_norm.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 仿射归一化组件的权重（默认：1.0）           |
| `blocks.block0.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 0 的权重（默认：1.0）  |
| `blocks.block1.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 1 的权重（默认：1.0）  |
| `blocks.block2.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 2 的权重（默认：1.0）  |
| `blocks.block3.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 3 的权重（默认：1.0）  |
| `blocks.block4.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 4 的权重（默认：1.0）  |
| `blocks.block5.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 5 的权重（默认：1.0）  |
| `blocks.block6.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 6 的权重（默认：1.0）  |
| `blocks.block7.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 7 的权重（默认：1.0）  |
| `blocks.block8.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 8 的权重（默认：1.0）  |
| `blocks.block9.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 9 的权重（默认：1.0）  |
| `blocks.block10.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 10 的权重（默认：1.0） |
| `blocks.block11.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 11 的权重（默认：1.0） |
| `blocks.block12.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 12 的权重（默认：1.0） |
| `blocks.block13.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 13 的权重（默认：1.0） |
| `blocks.block14.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 14 的权重（默认：1.0） |
| `blocks.block15.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 15 的权重（默认：1.0） |
| `blocks.block16.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 16 的权重（默认：1.0） |
| `blocks.block17.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 17 的权重（默认：1.0） |
| `blocks.block18.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 18 的权重（默认：1.0） |
| `blocks.block19.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 19 的权重（默认：1.0） |
| `blocks.block20.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 20 的权重（默认：1.0） |
| `blocks.block21.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 21 的权重（默认：1.0） |
| `blocks.block22.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 22 的权重（默认：1.0） |
| `blocks.block23.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 23 的权重（默认：1.0） |
| `blocks.block24.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 24 的权重（默认：1.0） |
| `blocks.block25.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 25 的权重（默认：1.0） |
| `blocks.block26.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 26 的权重（默认：1.0） |
| `blocks.block27.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Transformer 块 27 的权重（默认：1.0） |
| `final_layer.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 最后层组件的权重（默认：1.0）             |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`pos_embedder.`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeCosmos7B 端口与连线示意](/svg/ModelMergeCosmos7B.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md) · [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)
