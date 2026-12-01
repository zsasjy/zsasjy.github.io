> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ClipMergeSimple（CLIPMergeSimple）

<div class="node-meta"><code>CLIPMergeSimple</code><span>model/merging</span><span>角色：CLIP 处理</span><span class="star">★ 常用节点</span></div>

`CLIPMergeSimple` 是一个模型合并节点，可根据指定比例合并两个 CLIP 文本编码器模型。它会克隆第一个 CLIP 模型，并应用来自第二个 CLIP 模型的加权补丁（跳过 position IDs 和 logit scale 组件），从而生成融合了两种来源特征的混合模型。

- 1. **模型风格融合**：组合在不同数据上训练的 CLIP 模型的特征
- 2. **性能优化**：平衡不同模型的优缺点
- 3. **实验研究**：探索不同 CLIP 编码器的组合

## 参数

| 参数      | 类型           | 默认 / 范围            | 说明                                                                   |
| ------- | ------------ | ------------------ | -------------------------------------------------------------------- |
| `clip1` | CLIP · 文本编码器 | —（连线输入）            | 要合并的第一个 CLIP 模型。它用作合并过程的基础模型。                                        |
| `clip2` | CLIP · 文本编码器 | —（连线输入）            | 要合并的第二个 CLIP 模型。除 position IDs 和 logit scale 外，其关键补丁会根据指定比例应用到第一个模型。 |
| `ratio` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | —                                                                    |

## 输出

| 输出    | 类型   | 说明    |
| ----- | ---- | ----- |
| 文本编码器 | CLIP | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode
- **接线**：夹在 CLIP 与 CLIPTextEncode 之间，用来改层数、权重或挂钩子；输出仍接 `clip`。

## 使用案例

属于「CLIP 处理」类节点，向下游提供文本编码器。从 `clip1`、`clip2`、`ratio`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPMergeSimple 端口与连线示意](/svg/CLIPMergeSimple.svg)

## 同类节点

[保存Checkpoint](/nodes/01/CheckpointSave.md) · [模型相加](/nodes/01/ModelMergeAdd.md) · [模型融合（分块）](/nodes/01/ModelMergeBlocks.md) · [模型融合（简易）](/nodes/01/ModelMergeSimple.md) · [模型相减](/nodes/01/ModelMergeSubtract.md) · [保存模型](/nodes/01/ModelSave.md) · [保存VAE](/nodes/01/VAESave.md) · [CLIP相加](/nodes/01/CLIPMergeAdd.md) · [CLIP相减](/nodes/01/CLIPMergeSubtract.md) · [ClipSave](/nodes/01/CLIPSave.md) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave.md) · [保存 LoRA](/nodes/01/SaveLoRA.md)
