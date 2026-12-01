> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合Qwen图像（ModelMergeQwenImage）

<div class="node-meta"><code>ModelMergeQwenImage</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

此节点通过使用可调权重混合两个 Qwen 图像模型的各个组件来合并它们。每个权重控制第二个模型中对应部分对合并结果的贡献程度，让你可以分别混合位置嵌入、文本处理层、图像输入层、全部 60 个 transformer 块以及输出投影。最终结果是一个单一的 MODEL，可在任何需要普通模型的地方使用。

## 参数

| 参数                       | 类型           | 默认 / 范围            | 说明                      |
| ------------------------ | ------------ | ------------------ | ----------------------- |
| `model1`                 | MODEL · 扩散模型 | —（连线输入）            | —                       |
| `model2`                 | MODEL · 扩散模型 | —（连线输入）            | —                       |
| `pos_embeds.`            | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于混合位置嵌入的权重（默认值：1.0）    |
| `img_in.`                | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于混合图像输入处理的权重（默认值：1.0）  |
| `txt_norm.`              | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于混合文本归一化的权重（默认值：1.0）   |
| `txt_in.`                | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于混合文本输入处理的权重（默认值：1.0）  |
| `time_text_embed.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于混合时间与文本嵌入的权重（默认值：1.0） |
| `transformer_blocks.0.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.1.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.2.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.3.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.4.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.5.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.6.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.7.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.8.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.9.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.10.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.11.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.12.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.13.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.14.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.15.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.16.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.17.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.18.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.19.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.20.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.21.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.22.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.23.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.24.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.25.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.26.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.27.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.28.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.29.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.30.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.31.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.32.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.33.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.34.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.35.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.36.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.37.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.38.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.39.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.40.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.41.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.42.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.43.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.44.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.45.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.46.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.47.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.48.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.49.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.50.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.51.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.52.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.53.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.54.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.55.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.56.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.57.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.58.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `transformer_blocks.59.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                       |
| `proj_out.`              | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 用于混合输出投影的权重（默认值：1.0）    |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`pos_embeds.`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeQwenImage 端口与连线示意](/svg/ModelMergeQwenImage.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md) · [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)
