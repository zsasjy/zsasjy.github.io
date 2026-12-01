> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（WAN2.1）（ModelMergeWAN2_1）

<div class="node-meta"><code>ModelMergeWAN2_1</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

ModelMergeWAN2_1 节点通过使用加权平均融合两个 WAN2.1 模型的组件来合并它们。它支持不同的模型大小，包括具有 30 个块的 1.3B 模型和具有 40 个块的 14B 模型，并特别处理包含额外图像嵌入组件的图像转视频模型。每个组件都可以单独加权，以控制两个输入模型之间的融合比例。

## 参数

| 参数                 | 类型           | 默认 / 范围            | 说明                                |
| ------------------ | ------------ | ------------------ | --------------------------------- |
| `model1`           | MODEL · 扩散模型 | —（连线输入）            | —                                 |
| `model2`           | MODEL · 扩散模型 | —（连线输入）            | —                                 |
| `patch_embedding.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于 patch embedding 组件的权重（默认值：1.0） |
| `time_embedding.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于时间嵌入组件的权重（默认值：1.0）              |
| `time_projection.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于时间投影组件的权重（默认值：1.0）              |
| `text_embedding.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于文本嵌入组件的权重（默认值：1.0）              |
| `img_emb.`         | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于图像嵌入组件的权重，用于图像转视频模型（默认值：1.0）    |
| `blocks.0.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 0 的权重（默认值：1.0）                  |
| `blocks.1.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 1 的权重（默认值：1.0）                  |
| `blocks.2.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 2 的权重（默认值：1.0）                  |
| `blocks.3.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 3 的权重（默认值：1.0）                  |
| `blocks.4.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 4 的权重（默认值：1.0）                  |
| `blocks.5.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 5 的权重（默认值：1.0）                  |
| `blocks.6.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 6 的权重（默认值：1.0）                  |
| `blocks.7.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 7 的权重（默认值：1.0）                  |
| `blocks.8.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 8 的权重（默认值：1.0）                  |
| `blocks.9.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 9 的权重（默认值：1.0）                  |
| `blocks.10.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 10 的权重（默认值：1.0）                 |
| `blocks.11.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 11 的权重（默认值：1.0）                 |
| `blocks.12.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 12 的权重（默认值：1.0）                 |
| `blocks.13.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 13 的权重（默认值：1.0）                 |
| `blocks.14.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 14 的权重（默认值：1.0）                 |
| `blocks.15.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 15 的权重（默认值：1.0）                 |
| `blocks.16.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 16 的权重（默认值：1.0）                 |
| `blocks.17.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 17 的权重（默认值：1.0）                 |
| `blocks.18.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 18 的权重（默认值：1.0）                 |
| `blocks.19.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 19 的权重（默认值：1.0）                 |
| `blocks.20.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 20 的权重（默认值：1.0）                 |
| `blocks.21.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 21 的权重（默认值：1.0）                 |
| `blocks.22.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 22 的权重（默认值：1.0）                 |
| `blocks.23.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 23 的权重（默认值：1.0）                 |
| `blocks.24.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 24 的权重（默认值：1.0）                 |
| `blocks.25.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 25 的权重（默认值：1.0）                 |
| `blocks.26.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 26 的权重（默认值：1.0）                 |
| `blocks.27.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 27 的权重（默认值：1.0）                 |
| `blocks.28.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 28 的权重（默认值：1.0）                 |
| `blocks.29.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 29 的权重（默认值：1.0）                 |
| `blocks.30.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 30 的权重（默认值：1.0）                 |
| `blocks.31.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 31 的权重（默认值：1.0）                 |
| `blocks.32.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 32 的权重（默认值：1.0）                 |
| `blocks.33.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 33 的权重（默认值：1.0）                 |
| `blocks.34.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 34 的权重（默认值：1.0）                 |
| `blocks.35.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 35 的权重（默认值：1.0）                 |
| `blocks.36.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 36 的权重（默认值：1.0）                 |
| `blocks.37.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 37 的权重（默认值：1.0）                 |
| `blocks.38.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 38 的权重（默认值：1.0）                 |
| `blocks.39.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 39 的权重（默认值：1.0）                 |
| `head.`            | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于 head 组件的权重（默认值：1.0）            |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`patch_embedding.`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeWAN2_1 端口与连线示意](/svg/ModelMergeWAN2_1.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md)
