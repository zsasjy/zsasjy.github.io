> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（LTXV）（ModelMergeLTXV）

<div class="node-meta"><code>ModelMergeLTXV</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

ModelMergeLTXV 节点通过混合两个 LTXV 模型的匹配组件来合并它们。每个模型部分——例如 transformer 块、投影层和 scale shift 表——都可以使用各自的权重单独混合，从而精细控制两个模型的组合方式。

## 参数

| 参数                       | 类型           | 默认 / 范围            | 说明                              |
| ------------------------ | ------------ | ------------------ | ------------------------------- |
| `model1`                 | MODEL · 扩散模型 | —（连线输入）            | —                               |
| `model2`                 | MODEL · 扩散模型 | —（连线输入）            | —                               |
| `patchify_proj.`         | FLOAT        | 0.0 \~ 1.0，步长 0.01 | patchify 投影层的插值权重（默认值：1.0）      |
| `adaln_single.`          | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 自适应层归一化单层的插值权重（默认值：1.0）         |
| `caption_projection.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | caption 投影层的插值权重（默认值：1.0）       |
| `transformer_blocks.0.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 0 的插值权重（默认值：1.0）  |
| `transformer_blocks.1.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 1 的插值权重（默认值：1.0）  |
| `transformer_blocks.2.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 2 的插值权重（默认值：1.0）  |
| `transformer_blocks.3.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 3 的插值权重（默认值：1.0）  |
| `transformer_blocks.4.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 4 的插值权重（默认值：1.0）  |
| `transformer_blocks.5.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 5 的插值权重（默认值：1.0）  |
| `transformer_blocks.6.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 6 的插值权重（默认值：1.0）  |
| `transformer_blocks.7.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 7 的插值权重（默认值：1.0）  |
| `transformer_blocks.8.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 8 的插值权重（默认值：1.0）  |
| `transformer_blocks.9.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 9 的插值权重（默认值：1.0）  |
| `transformer_blocks.10.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 10 的插值权重（默认值：1.0） |
| `transformer_blocks.11.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 11 的插值权重（默认值：1.0） |
| `transformer_blocks.12.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 12 的插值权重（默认值：1.0） |
| `transformer_blocks.13.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 13 的插值权重（默认值：1.0） |
| `transformer_blocks.14.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 14 的插值权重（默认值：1.0） |
| `transformer_blocks.15.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 15 的插值权重（默认值：1.0） |
| `transformer_blocks.16.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 16 的插值权重（默认值：1.0） |
| `transformer_blocks.17.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 17 的插值权重（默认值：1.0） |
| `transformer_blocks.18.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 18 的插值权重（默认值：1.0） |
| `transformer_blocks.19.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 19 的插值权重（默认值：1.0） |
| `transformer_blocks.20.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 20 的插值权重（默认值：1.0） |
| `transformer_blocks.21.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 21 的插值权重（默认值：1.0） |
| `transformer_blocks.22.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 22 的插值权重（默认值：1.0） |
| `transformer_blocks.23.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 23 的插值权重（默认值：1.0） |
| `transformer_blocks.24.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 24 的插值权重（默认值：1.0） |
| `transformer_blocks.25.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 25 的插值权重（默认值：1.0） |
| `transformer_blocks.26.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 26 的插值权重（默认值：1.0） |
| `transformer_blocks.27.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | transformer 块 27 的插值权重（默认值：1.0） |
| `scale_shift_table`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | scale shift 表的插值权重（默认值：1.0）     |
| `proj_out.`              | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 投影输出层的插值权重（默认值：1.0）             |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`patchify_proj.`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeLTXV 端口与连线示意](/svg/ModelMergeLTXV.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md) · [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)
