> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模型融合（分块）（ModelMergeBlocks）

<div class="node-meta"><code>ModelMergeBlocks</code><span>model/merging</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

ModelMergeBlocks 专为高级模型合并操作而设计，允许将两个模型进行整合，并可针对模型的不同部分自定义混合比例。此节点通过根据指定参数有选择地合并两个源模型的组件，从而便于创建混合模型。

## 参数

| 参数       | 类型           | 默认 / 范围            | 说明        |
| -------- | ------------ | ------------------ | --------- |
| `model1` | MODEL · 扩散模型 | —（连线输入）            | —         |
| `model2` | MODEL · 扩散模型 | —（连线输入）            | —         |
| `input`  | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 任意类型的输入值。 |
| `middle` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —         |
| `out`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —         |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model1`、`model2`、`input`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelMergeBlocks 端口与连线示意](/svg/ModelMergeBlocks.svg)

## 同类节点

[ClipMergeSimple](/nodes/01/CLIPMergeSimple.md) · [保存Checkpoint](/nodes/01/CheckpointSave.md) · [模型相加](/nodes/01/ModelMergeAdd.md) · [模型融合（简易）](/nodes/01/ModelMergeSimple.md) · [模型相减](/nodes/01/ModelMergeSubtract.md) · [保存模型](/nodes/01/ModelSave.md) · [保存VAE](/nodes/01/VAESave.md) · [CLIP相加](/nodes/01/CLIPMergeAdd.md) · [CLIP相减](/nodes/01/CLIPMergeSubtract.md) · [ClipSave](/nodes/01/CLIPSave.md) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave.md) · [保存 LoRA](/nodes/01/SaveLoRA.md)
