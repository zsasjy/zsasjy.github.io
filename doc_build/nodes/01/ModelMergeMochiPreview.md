> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（Mochi预览）（ModelMergeMochiPreview）

<div class="node-meta"><code>ModelMergeMochiPreview</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

此节点使用基于块的方法合并两个 Mochi AI 模型，可对不同模型组件进行精细控制。它允许您通过调整特定部分的插值权重来混合模型，包括位置频率、嵌入层以及全部 48 个独立的 Transformer 块。合并过程根据指定的权重值，结合两个输入模型的架构和参数。

## 参数

| 参数                 | 类型           | 默认 / 范围            | 说明                     |
| ------------------ | ------------ | ------------------ | ---------------------- |
| `model1`           | MODEL · 扩散模型 | —（连线输入）            | —                      |
| `model2`           | MODEL · 扩散模型 | —（连线输入）            | —                      |
| `pos_frequencies.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 位置频率插值的权重（默认值：1.0）     |
| `t_embedder.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 时间嵌入器插值的权重（默认值：1.0）    |
| `t5_y_embedder.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | T5-Y 嵌入器插值的权重（默认值：1.0） |
| `t5_yproj.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | T5-Y 投影插值的权重（默认值：1.0）  |
| `blocks.0.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 0 插值的权重（默认值：1.0）     |
| `blocks.1.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 1 插值的权重（默认值：1.0）     |
| `blocks.2.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 2 插值的权重（默认值：1.0）     |
| `blocks.3.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 3 插值的权重（默认值：1.0）     |
| `blocks.4.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 4 插值的权重（默认值：1.0）     |
| `blocks.5.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 5 插值的权重（默认值：1.0）     |
| `blocks.6.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 6 插值的权重（默认值：1.0）     |
| `blocks.7.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 7 插值的权重（默认值：1.0）     |
| `blocks.8.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 8 插值的权重（默认值：1.0）     |
| `blocks.9.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 9 插值的权重（默认值：1.0）     |
| `blocks.10.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 10 插值的权重（默认值：1.0）    |
| `blocks.11.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 11 插值的权重（默认值：1.0）    |
| `blocks.12.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 12 插值的权重（默认值：1.0）    |
| `blocks.13.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 13 插值的权重（默认值：1.0）    |
| `blocks.14.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 14 插值的权重（默认值：1.0）    |
| `blocks.15.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 15 插值的权重（默认值：1.0）    |
| `blocks.16.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 16 插值的权重（默认值：1.0）    |
| `blocks.17.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 17 插值的权重（默认值：1.0）    |
| `blocks.18.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 18 插值的权重（默认值：1.0）    |
| `blocks.19.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 19 插值的权重（默认值：1.0）    |
| `blocks.20.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 20 插值的权重（默认值：1.0）    |
| `blocks.21.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 21 插值的权重（默认值：1.0）    |
| `blocks.22.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 22 插值的权重（默认值：1.0）    |
| `blocks.23.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 23 插值的权重（默认值：1.0）    |
| `blocks.24.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 24 插值的权重（默认值：1.0）    |
| `blocks.25.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 25 插值的权重（默认值：1.0）    |
| `blocks.26.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 26 插值的权重（默认值：1.0）    |
| `blocks.27.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 27 插值的权重（默认值：1.0）    |
| `blocks.28.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 28 插值的权重（默认值：1.0）    |
| `blocks.29.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 29 插值的权重（默认值：1.0）    |
| `blocks.30.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 30 插值的权重（默认值：1.0）    |
| `blocks.31.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 31 插值的权重（默认值：1.0）    |
| `blocks.32.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 32 插值的权重（默认值：1.0）    |
| `blocks.33.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 33 插值的权重（默认值：1.0）    |
| `blocks.34.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 34 插值的权重（默认值：1.0）    |
| `blocks.35.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 35 插值的权重（默认值：1.0）    |
| `blocks.36.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 36 插值的权重（默认值：1.0）    |
| `blocks.37.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 37 插值的权重（默认值：1.0）    |
| `blocks.38.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 38 插值的权重（默认值：1.0）    |
| `blocks.39.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 39 插值的权重（默认值：1.0）    |
| `blocks.40.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 40 插值的权重（默认值：1.0）    |
| `blocks.41.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 41 插值的权重（默认值：1.0）    |
| `blocks.42.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 42 插值的权重（默认值：1.0）    |
| `blocks.43.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 43 插值的权重（默认值：1.0）    |
| `blocks.44.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 44 插值的权重（默认值：1.0）    |
| `blocks.45.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 45 插值的权重（默认值：1.0）    |
| `blocks.46.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 46 插值的权重（默认值：1.0）    |
| `blocks.47.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 块 47 插值的权重（默认值：1.0）    |
| `final_layer.`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 最终层插值的权重（默认值：1.0）      |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`pos_frequencies.`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeMochiPreview 端口与连线示意](/svg/ModelMergeMochiPreview.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md) · [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)
