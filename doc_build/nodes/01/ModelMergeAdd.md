> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型相加（ModelMergeAdd）

<div class="node-meta"><code>ModelMergeAdd</code><span>model/merging</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

ModelMergeAdd 节点用于通过将一个模型的关键补丁添加到另一个模型来合并两个模型。此过程涉及克隆第一个模型，然后应用第二个模型的补丁，从而能够组合两个模型的特征或行为。

## 参数

| 参数       | 类型           | 默认 / 范围 | 说明 |
| -------- | ------------ | ------- | -- |
| `model1` | MODEL · 扩散模型 | —（连线输入） | —  |
| `model2` | MODEL · 扩散模型 | —（连线输入） | —  |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeAdd 端口与连线示意](/svg/ModelMergeAdd.svg)

## 同类节点

[ClipMergeSimple](/nodes/01/CLIPMergeSimple.md) · [保存Checkpoint](/nodes/01/CheckpointSave.md) · [模型融合（分块）](/nodes/01/ModelMergeBlocks.md) · [模型融合（简易）](/nodes/01/ModelMergeSimple.md) · [模型相减](/nodes/01/ModelMergeSubtract.md) · [保存模型](/nodes/01/ModelSave.md) · [保存VAE](/nodes/01/VAESave.md) · [CLIP相加](/nodes/01/CLIPMergeAdd.md) · [CLIP相减](/nodes/01/CLIPMergeSubtract.md) · [ClipSave](/nodes/01/CLIPSave.md) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave.md) · [保存 LoRA](/nodes/01/SaveLoRA.md)
