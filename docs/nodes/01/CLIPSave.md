---
title: "ClipSave（CLIPSave）"
description: "工作流终点：把结果写盘并回传前端预览。"
sidebar: false
---

<div class="node-meta"><code>CLIPSave</code><span>model/merging</span><span>角色：输出落盘</span></div>

`CLIPSave` 节点将 CLIP 文本编码器模型以 SafeTensors 格式保存到磁盘。它专为高级模型合并工作流而设计，会根据模型的内部结构自动将 CLIP 模型拆分为其组成部分（如 CLIP-L、CLIP-G 或 T5XXL），并将每个组件保存为单独的文件。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `clip` | CLIP · 文本编码器 | —（连线输入） | 要保存的 CLIP 模型。 |
| `filename_prefix` | STRING | 文本 | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「ClipSave」是链路末端节点，本身不再向下游输出。从 `clip`、`filename_prefix`（clip/ComfyUI） 开始填就能跑起来。典型上游是 `CheckpointLoaderSimple`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![CLIPSave 端口与连线示意](/svg/CLIPSave.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[ClipMergeSimple](/nodes/01/CLIPMergeSimple) · [保存Checkpoint](/nodes/01/CheckpointSave) · [模型相加](/nodes/01/ModelMergeAdd) · [模型融合（分块）](/nodes/01/ModelMergeBlocks) · [模型融合（简易）](/nodes/01/ModelMergeSimple) · [模型相减](/nodes/01/ModelMergeSubtract) · [保存模型](/nodes/01/ModelSave) · [保存VAE](/nodes/01/VAESave) · [CLIP相加](/nodes/01/CLIPMergeAdd) · [CLIP相减](/nodes/01/CLIPMergeSubtract) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave) · [保存 LoRA](/nodes/01/SaveLoRA)

