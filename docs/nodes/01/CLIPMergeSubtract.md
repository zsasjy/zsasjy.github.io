---
title: "CLIP相减（CLIPMergeSubtract）"
description: "修改文本塔行为（层数、权重、钩子），串在 CLIP → CLIPTextEncode 之间。"
sidebar: false
---

<div class="node-meta"><code>CLIPMergeSubtract</code><span>model/merging</span><span>角色：CLIP 处理</span></div>

CLIPMergeSubtract 节点通过将一个 CLIP 模型的权重与另一个 CLIP 模型相减来执行模型合并。它会先克隆第一个模型，然后从第二个模型中减去其关键补丁，并通过可调的乘数来控制减法强度。这样可以通过从基础模型中移除特定特征来实现精细的模型混合。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `clip1` | CLIP · 文本编码器 | —（连线输入） | 将被克隆并修改的基础 CLIP 模型 |
| `clip2` | CLIP · 文本编码器 | —（连线输入） | 其关键补丁将从基础模型中减去的 CLIP 模型 |
| `multiplier` | FLOAT | -10.0 ~ 10.0，步长 0.01 | 倍数放大/缩小系数。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| 文本编码器 | CLIP | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode
- **接线**：夹在 CLIP 与 CLIPTextEncode 之间，用来改层数、权重或挂钩子；输出仍接 `clip`。

## 使用案例

属于「CLIP 处理」类节点，向下游提供文本编码器。从 `clip1`、`clip2`、`multiplier`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPMergeSubtract 端口与连线示意](/svg/CLIPMergeSubtract.svg)

## 同类节点

[ClipMergeSimple](/nodes/01/CLIPMergeSimple) · [保存Checkpoint](/nodes/01/CheckpointSave) · [模型相加](/nodes/01/ModelMergeAdd) · [模型融合（分块）](/nodes/01/ModelMergeBlocks) · [模型融合（简易）](/nodes/01/ModelMergeSimple) · [模型相减](/nodes/01/ModelMergeSubtract) · [保存模型](/nodes/01/ModelSave) · [保存VAE](/nodes/01/VAESave) · [CLIP相加](/nodes/01/CLIPMergeAdd) · [ClipSave](/nodes/01/CLIPSave) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave) · [保存 LoRA](/nodes/01/SaveLoRA)

