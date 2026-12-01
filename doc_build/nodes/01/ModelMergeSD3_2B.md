> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（SD3_2B）（ModelMergeSD3_2B）

<div class="node-meta"><code>ModelMergeSD3_2B</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

ModelMergeSD3_2B 节点允许您通过可调整的权重混合两个 Stable Diffusion 3 2B 模型的组件来合并它们。它提供对嵌入层、Transformer 块和最终层的单独控制，从而实现两个模型的精细组合。

## 参数

| 参数                  | 类型           | 默认 / 范围            | 说明                   |
| ------------------- | ------------ | ------------------ | -------------------- |
| `model1`            | MODEL · 扩散模型 | —（连线输入）            | —                    |
| `model2`            | MODEL · 扩散模型 | —（连线输入）            | —                    |
| `pos_embed.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 位置嵌入插值权重（默认值：1.0）    |
| `x_embedder.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 输入嵌入插值权重（默认值：1.0）    |
| `context_embedder.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 上下文嵌入插值权重（默认值：1.0）   |
| `y_embedder.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Y 嵌入插值权重（默认值：1.0）    |
| `t_embedder.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 时间嵌入插值权重（默认值：1.0）    |
| `joint_blocks.0.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 0 插值权重（默认值：1.0）  |
| `joint_blocks.1.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 1 插值权重（默认值：1.0）  |
| `joint_blocks.2.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 2 插值权重（默认值：1.0）  |
| `joint_blocks.3.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 3 插值权重（默认值：1.0）  |
| `joint_blocks.4.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 4 插值权重（默认值：1.0）  |
| `joint_blocks.5.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 5 插值权重（默认值：1.0）  |
| `joint_blocks.6.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 6 插值权重（默认值：1.0）  |
| `joint_blocks.7.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 7 插值权重（默认值：1.0）  |
| `joint_blocks.8.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 8 插值权重（默认值：1.0）  |
| `joint_blocks.9.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 9 插值权重（默认值：1.0）  |
| `joint_blocks.10.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 10 插值权重（默认值：1.0） |
| `joint_blocks.11.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 11 插值权重（默认值：1.0） |
| `joint_blocks.12.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 12 插值权重（默认值：1.0） |
| `joint_blocks.13.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 13 插值权重（默认值：1.0） |
| `joint_blocks.14.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 14 插值权重（默认值：1.0） |
| `joint_blocks.15.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 15 插值权重（默认值：1.0） |
| `joint_blocks.16.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 16 插值权重（默认值：1.0） |
| `joint_blocks.17.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 17 插值权重（默认值：1.0） |
| `joint_blocks.18.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 18 插值权重（默认值：1.0） |
| `joint_blocks.19.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 19 插值权重（默认值：1.0） |
| `joint_blocks.20.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 20 插值权重（默认值：1.0） |
| `joint_blocks.21.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 21 插值权重（默认值：1.0） |
| `joint_blocks.22.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 22 插值权重（默认值：1.0） |
| `joint_blocks.23.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 联合块 23 插值权重（默认值：1.0） |
| `final_layer.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 最终层插值权重（默认值：1.0）     |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`pos_embed.`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeSD3_2B 端口与连线示意](/svg/ModelMergeSD3_2B.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md)
