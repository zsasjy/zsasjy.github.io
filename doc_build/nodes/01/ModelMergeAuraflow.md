> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（Auraflow ）（ModelMergeAuraflow）

<div class="node-meta"><code>ModelMergeAuraflow</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

ModelMergeAuraflow 节点通过为模型的每个部分（从初始层到最终输出）分别指定一个混合权重，将两个 Auraflow 模型混合在一起。每个权重控制该特定组件中第二个模型混入第一个模型的比例，从而实现对合并过程的精确控制。

## 参数

| 参数                    | 类型           | 默认 / 范围            | 说明                    |
| --------------------- | ------------ | ------------------ | --------------------- |
| `model1`              | MODEL · 扩散模型 | —（连线输入）            | —                     |
| `model2`              | MODEL · 扩散模型 | —（连线输入）            | —                     |
| `init_x_linear.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 初始线性变换的混合权重（默认值：1.0）  |
| `positional_encoding` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                     |
| `cond_seq_linear.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 条件序列线性层的混合权重（默认值：1.0） |
| `register_tokens`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                     |
| `t_embedder.`         | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 时间嵌入组件的混合权重（默认值：1.0）  |
| `double_layers.0.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双层组 0 的混合权重（默认值：1.0）  |
| `double_layers.1.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双层组 1 的混合权重（默认值：1.0）  |
| `double_layers.2.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双层组 2 的混合权重（默认值：1.0）  |
| `double_layers.3.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 双层组 3 的混合权重（默认值：1.0）  |
| `single_layers.0.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 0 的混合权重（默认值：1.0）   |
| `single_layers.1.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 1 的混合权重（默认值：1.0）   |
| `single_layers.2.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 2 的混合权重（默认值：1.0）   |
| `single_layers.3.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 3 的混合权重（默认值：1.0）   |
| `single_layers.4.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 4 的混合权重（默认值：1.0）   |
| `single_layers.5.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 5 的混合权重（默认值：1.0）   |
| `single_layers.6.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 6 的混合权重（默认值：1.0）   |
| `single_layers.7.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 7 的混合权重（默认值：1.0）   |
| `single_layers.8.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 8 的混合权重（默认值：1.0）   |
| `single_layers.9.`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 9 的混合权重（默认值：1.0）   |
| `single_layers.10.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 10 的混合权重（默认值：1.0）  |
| `single_layers.11.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 11 的混合权重（默认值：1.0）  |
| `single_layers.12.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 12 的混合权重（默认值：1.0）  |
| `single_layers.13.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 13 的混合权重（默认值：1.0）  |
| `single_layers.14.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 14 的混合权重（默认值：1.0）  |
| `single_layers.15.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 15 的混合权重（默认值：1.0）  |
| `single_layers.16.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 16 的混合权重（默认值：1.0）  |
| `single_layers.17.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 17 的混合权重（默认值：1.0）  |
| `single_layers.18.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 18 的混合权重（默认值：1.0）  |
| `single_layers.19.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 19 的混合权重（默认值：1.0）  |
| `single_layers.20.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 20 的混合权重（默认值：1.0）  |
| `single_layers.21.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 21 的混合权重（默认值：1.0）  |
| `single_layers.22.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 22 的混合权重（默认值：1.0）  |
| `single_layers.23.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 23 的混合权重（默认值：1.0）  |
| `single_layers.24.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 24 的混合权重（默认值：1.0）  |
| `single_layers.25.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 25 的混合权重（默认值：1.0）  |
| `single_layers.26.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 26 的混合权重（默认值：1.0）  |
| `single_layers.27.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 27 的混合权重（默认值：1.0）  |
| `single_layers.28.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 28 的混合权重（默认值：1.0）  |
| `single_layers.29.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 29 的混合权重（默认值：1.0）  |
| `single_layers.30.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 30 的混合权重（默认值：1.0）  |
| `single_layers.31.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 单层 31 的混合权重（默认值：1.0）  |
| `modF.`               | FLOAT        | 0.0 \~ 1.0，步长 0.01 | modF 组件的混合权重（默认值：1.0） |
| `final_linear.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 最终线性变换的混合权重（默认值：1.0）  |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`init_x_linear.`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeAuraflow 端口与连线示意](/svg/ModelMergeAuraflow.svg)

## 同类节点

[模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md) · [模型融合（SD35_大）](/nodes/01/ModelMergeSD35_Large.md)
