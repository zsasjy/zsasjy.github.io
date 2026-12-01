> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP相加（CLIPMergeAdd）

<div class="node-meta"><code>CLIPMergeAdd</code><span>model/merging</span><span>角色：CLIP 处理</span></div>

CLIPMergeAdd 节点通过将第二个模型的补丁添加到第一个模型中来组合两个 CLIP 模型。它会创建第一个 CLIP 模型的副本，并有选择地融入第二个模型中的关键补丁，同时排除位置 ID 和 logit scale 参数。这样，您就可以在保留基础模型结构的同时合并 CLIP 模型组件。

## 参数

| 参数      | 类型           | 默认 / 范围 | 说明                          |
| ------- | ------------ | ------- | --------------------------- |
| `clip1` | CLIP · 文本编码器 | —（连线输入） | 基础 CLIP 模型，将被克隆并作为合并的基础     |
| `clip2` | CLIP · 文本编码器 | —（连线输入） | 次要 CLIP 模型，提供要添加到基础模型中的关键补丁 |

## 输出

| 输出    | 类型   | 说明    |
| ----- | ---- | ----- |
| 文本编码器 | CLIP | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode
- **接线**：夹在 CLIP 与 CLIPTextEncode 之间，用来改层数、权重或挂钩子；输出仍接 `clip`。

## 使用案例

属于「CLIP 处理」类节点，向下游提供文本编码器。从 `clip1`、`clip2` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPMergeAdd 端口与连线示意](/svg/CLIPMergeAdd.svg)

## 同类节点

[ClipMergeSimple](/nodes/01/CLIPMergeSimple.md) · [保存Checkpoint](/nodes/01/CheckpointSave.md) · [模型相加](/nodes/01/ModelMergeAdd.md) · [模型融合（分块）](/nodes/01/ModelMergeBlocks.md) · [模型融合（简易）](/nodes/01/ModelMergeSimple.md) · [模型相减](/nodes/01/ModelMergeSubtract.md) · [保存模型](/nodes/01/ModelSave.md) · [保存VAE](/nodes/01/VAESave.md) · [CLIP相减](/nodes/01/CLIPMergeSubtract.md) · [ClipSave](/nodes/01/CLIPSave.md) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave.md) · [保存 LoRA](/nodes/01/SaveLoRA.md)
