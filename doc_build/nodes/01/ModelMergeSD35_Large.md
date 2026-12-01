> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（SD35_大）（ModelMergeSD35_Large）

<div class="node-meta"><code>ModelMergeSD35_Large</code><span>model/merging/model specific</span><span>角色：模型补丁</span></div>

ModelMergeSD35_Large 节点通过将第二个 Stable Diffusion 3.5 Large 模型中的特定内部组件混合到第一个模型中，实现两个模型的合并。每个组件都具有独立的混合值，可精细控制该组件对最终合并模型的影响程度。

## 参数

| 参数                  | 类型           | 默认 / 范围            | 说明                                      |
| ------------------- | ------------ | ------------------ | --------------------------------------- |
| `model1`            | MODEL · 扩散模型 | —（连线输入）            | —                                       |
| `model2`            | MODEL · 扩散模型 | —（连线输入）            | —                                       |
| `pos_embed.`        | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的位置嵌入混合到合并模型中的程度（默认值：1.0）    |
| `x_embedder.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的 x 嵌入器混合到合并模型中的程度（默认值：1.0）  |
| `context_embedder.` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的上下文嵌入器混合到合并模型中的程度（默认值：1.0）  |
| `y_embedder.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的 y 嵌入器混合到合并模型中的程度（默认值：1.0）  |
| `t_embedder.`       | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的 t 嵌入器混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.0.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 0 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.1.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 1 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.2.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 2 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.3.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 3 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.4.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 4 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.5.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 5 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.6.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 6 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.7.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 7 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.8.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 8 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.9.`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 9 混合到合并模型中的程度（默认值：1.0）  |
| `joint_blocks.10.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 10 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.11.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 11 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.12.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 12 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.13.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 13 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.14.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 14 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.15.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 15 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.16.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 16 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.17.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 17 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.18.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 18 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.19.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 19 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.20.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 20 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.21.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 21 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.22.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 22 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.23.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 23 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.24.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 24 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.25.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 25 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.26.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 26 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.27.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 27 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.28.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 28 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.29.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 29 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.30.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 30 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.31.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 31 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.32.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 32 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.33.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 33 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.34.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 34 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.35.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 35 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.36.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 36 混合到合并模型中的程度（默认值：1.0） |
| `joint_blocks.37.`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的联合块 37 混合到合并模型中的程度（默认值：1.0） |
| `final_layer.`      | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 控制将 model2 的最终层混合到合并模型中的程度（默认值：1.0）     |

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

![ModelMergeSD35_Large 端口与连线示意](/svg/ModelMergeSD35_Large.svg)

## 同类节点

[模型融合（Auraflow ）](/nodes/01/ModelMergeAuraflow.md) · [模型融合（Cosmos14B）](/nodes/01/ModelMergeCosmos14B.md) · [模型融合（COsmos7B）](/nodes/01/ModelMergeCosmos7B.md) · [模型融合（CosmosPredict2_14B）](/nodes/01/ModelMergeCosmosPredict2_14B.md) · [模型融合（CosmosPredict2_2B）](/nodes/01/ModelMergeCosmosPredict2_2B.md) · [模型融合（Flux1）](/nodes/01/ModelMergeFlux1.md) · [ModelMergeKrea2](/nodes/01/ModelMergeKrea2.md) · [模型融合（LTXV）](/nodes/01/ModelMergeLTXV.md) · [模型融合（Mochi预览）](/nodes/01/ModelMergeMochiPreview.md) · [模型融合Qwen图像](/nodes/01/ModelMergeQwenImage.md) · [模型融合（SD1）](/nodes/01/ModelMergeSD1.md) · [模型合并 SD2](/nodes/01/ModelMergeSD2.md)
