> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（Flux1）（ModelMergeFlux1）

<div class="node-meta"><code>ModelMergeFlux1</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

ModelMergeFlux1 节点通过使用加权插值混合两个扩散模型的组件来合并它们。它允许对模型不同部分的组合方式进行细粒度控制，包括图像处理块、时间嵌入层、引导机制、向量输入、文本编码器以及各种 Transformer 块。这样可以从两个源模型创建具有自定义特征的混合模型。

## 参数

| 参数                  | 类型           | 默认 / 范围            | 说明                              |
| ------------------- | ------------ | ------------------ | ------------------------------- |
| `model1`            | MODEL · 扩散模型 | —（连线输入）            | —                               |
| `model2`            | MODEL · 扩散模型 | —（连线输入）            | —                               |
| `img_in.`           | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 图像输入插值权重（默认值：1.0）               |
| `time_in.`          | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 时间嵌入插值权重（默认值：1.0）               |
| `guidance_in`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | Flux 专用，dev 模型 2.5-4.0，越高越贴提示词。 |
| `vector_in.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 向量输入插值权重（默认值：1.0）               |
| `txt_in.`           | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 文本编码器插值权重（默认值：1.0）              |
| `double_blocks.0.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 0 插值权重（默认值：1.0）              |
| `double_blocks.1.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 1 插值权重（默认值：1.0）              |
| `double_blocks.2.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 2 插值权重（默认值：1.0）              |
| `double_blocks.3.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 3 插值权重（默认值：1.0）              |
| `double_blocks.4.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 4 插值权重（默认值：1.0）              |
| `double_blocks.5.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 5 插值权重（默认值：1.0）              |
| `double_blocks.6.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 6 插值权重（默认值：1.0）              |
| `double_blocks.7.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 7 插值权重（默认值：1.0）              |
| `double_blocks.8.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 8 插值权重（默认值：1.0）              |
| `double_blocks.9.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 9 插值权重（默认值：1.0）              |
| `double_blocks.10.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 10 插值权重（默认值：1.0）             |
| `double_blocks.11.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 11 插值权重（默认值：1.0）             |
| `double_blocks.12.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 12 插值权重（默认值：1.0）             |
| `double_blocks.13.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 13 插值权重（默认值：1.0）             |
| `double_blocks.14.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 14 插值权重（默认值：1.0）             |
| `double_blocks.15.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 15 插值权重（默认值：1.0）             |
| `double_blocks.16.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 16 插值权重（默认值：1.0）             |
| `double_blocks.17.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 17 插值权重（默认值：1.0）             |
| `double_blocks.18.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双块 18 插值权重（默认值：1.0）             |
| `single_blocks.0.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 0 插值权重（默认值：1.0）              |
| `single_blocks.1.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 1 插值权重（默认值：1.0）              |
| `single_blocks.2.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 2 插值权重（默认值：1.0）              |
| `single_blocks.3.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 3 插值权重（默认值：1.0）              |
| `single_blocks.4.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 4 插值权重（默认值：1.0）              |
| `single_blocks.5.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 5 插值权重（默认值：1.0）              |
| `single_blocks.6.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 6 插值权重（默认值：1.0）              |
| `single_blocks.7.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 7 插值权重（默认值：1.0）              |
| `single_blocks.8.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 8 插值权重（默认值：1.0）              |
| `single_blocks.9.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 9 插值权重（默认值：1.0）              |
| `single_blocks.10.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 10 插值权重（默认值：1.0）             |
| `single_blocks.11.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 11 插值权重（默认值：1.0）             |
| `single_blocks.12.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 12 插值权重（默认值：1.0）             |
| `single_blocks.13.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 13 插值权重（默认值：1.0）             |
| `single_blocks.14.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 14 插值权重（默认值：1.0）             |
| `single_blocks.15.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 15 插值权重（默认值：1.0）             |
| `single_blocks.16.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 16 插值权重（默认值：1.0）             |
| `single_blocks.17.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 17 插值权重（默认值：1.0）             |
| `single_blocks.18.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 18 插值权重（默认值：1.0）             |
| `single_blocks.19.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 19 插值权重（默认值：1.0）             |
| `single_blocks.20.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 20 插值权重（默认值：1.0）             |
| `single_blocks.21.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 21 插值权重（默认值：1.0）             |
| `single_blocks.22.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 22 插值权重（默认值：1.0）             |
| `single_blocks.23.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 23 插值权重（默认值：1.0）             |
| `single_blocks.24.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 24 插值权重（默认值：1.0）             |
| `single_blocks.25.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 25 插值权重（默认值：1.0）             |
| `single_blocks.26.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 26 插值权重（默认值：1.0）             |
| `single_blocks.27.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 27 插值权重（默认值：1.0）             |
| `single_blocks.28.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 28 插值权重（默认值：1.0）             |
| `single_blocks.29.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 29 插值权重（默认值：1.0）             |
| `single_blocks.30.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 30 插值权重（默认值：1.0）             |
| `single_blocks.31.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 31 插值权重（默认值：1.0）             |
| `single_blocks.32.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 32 插值权重（默认值：1.0）             |
| `single_blocks.33.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 33 插值权重（默认值：1.0）             |
| `single_blocks.34.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 34 插值权重（默认值：1.0）             |
| `single_blocks.35.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 35 插值权重（默认值：1.0）             |
| `single_blocks.36.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 36 插值权重（默认值：1.0）             |
| `single_blocks.37.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单块 37 插值权重（默认值：1.0）             |
| `final_layer.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 最终层插值权重（默认值：1.0）                |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`img_in.`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeFlux1 端口与连线示意](/svg/ModelMergeFlux1.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md) · [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)
