> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（Cosmos14B）（ModelMergeCosmos14B）

<div class="node-meta"><code>ModelMergeCosmos14B</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

**ModelMergeCosmos14B** 节点使用专为 Cosmos 14B 模型架构设计的基于 block 的方法合并两个 AI 模型。它允许你通过为每个模型 block 和嵌入层调整 0.0 到 1.0 之间的权重值，来混合模型的不同组件。

## 参数

| 参数                    | 类型           | 默认 / 范围            | 说明                    |
| --------------------- | ------------ | ------------------ | --------------------- |
| `model1`              | MODEL · 扩散模型 | —（连线输入）            | —                     |
| `model2`              | MODEL · 扩散模型 | —（连线输入）            | —                     |
| `pos_embedder.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 位置嵌入器组件的权重（默认值：1.0）   |
| `extra_pos_embedder.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 额外位置嵌入器组件的权重（默认值：1.0） |
| `x_embedder.`         | FLOAT        | 0.0 \~ 1.0，步长 0.01 | x 嵌入器组件的权重（默认值：1.0）   |
| `t_embedder.`         | FLOAT        | 0.0 \~ 1.0，步长 0.01 | t 嵌入器组件的权重（默认值：1.0）   |
| `affline_norm.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 仿射归一化组件的权重（默认值：1.0）   |
| `blocks.block0.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 0 的权重（默认值：1.0）  |
| `blocks.block1.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 1 的权重（默认值：1.0）  |
| `blocks.block2.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 2 的权重（默认值：1.0）  |
| `blocks.block3.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 3 的权重（默认值：1.0）  |
| `blocks.block4.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 4 的权重（默认值：1.0）  |
| `blocks.block5.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 5 的权重（默认值：1.0）  |
| `blocks.block6.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 6 的权重（默认值：1.0）  |
| `blocks.block7.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 7 的权重（默认值：1.0）  |
| `blocks.block8.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 8 的权重（默认值：1.0）  |
| `blocks.block9.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 9 的权重（默认值：1.0）  |
| `blocks.block10.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 10 的权重（默认值：1.0） |
| `blocks.block11.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 11 的权重（默认值：1.0） |
| `blocks.block12.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 12 的权重（默认值：1.0） |
| `blocks.block13.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 13 的权重（默认值：1.0） |
| `blocks.block14.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 14 的权重（默认值：1.0） |
| `blocks.block15.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 15 的权重（默认值：1.0） |
| `blocks.block16.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 16 的权重（默认值：1.0） |
| `blocks.block17.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 17 的权重（默认值：1.0） |
| `blocks.block18.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 18 的权重（默认值：1.0） |
| `blocks.block19.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 19 的权重（默认值：1.0） |
| `blocks.block20.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 20 的权重（默认值：1.0） |
| `blocks.block21.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 21 的权重（默认值：1.0） |
| `blocks.block22.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 22 的权重（默认值：1.0） |
| `blocks.block23.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 23 的权重（默认值：1.0） |
| `blocks.block24.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 24 的权重（默认值：1.0） |
| `blocks.block25.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 25 的权重（默认值：1.0） |
| `blocks.block26.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 26 的权重（默认值：1.0） |
| `blocks.block27.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 27 的权重（默认值：1.0） |
| `blocks.block28.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 28 的权重（默认值：1.0） |
| `blocks.block29.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 29 的权重（默认值：1.0） |
| `blocks.block30.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 30 的权重（默认值：1.0） |
| `blocks.block31.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 31 的权重（默认值：1.0） |
| `blocks.block32.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 32 的权重（默认值：1.0） |
| `blocks.block33.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 33 的权重（默认值：1.0） |
| `blocks.block34.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 34 的权重（默认值：1.0） |
| `blocks.block35.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | block 35 的权重（默认值：1.0） |
| `final_layer.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 最终层的权重（默认值：1.0）       |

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

![ModelMergeCosmos14B 端口与连线示意](/svg/ModelMergeCosmos14B.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md) · [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)
