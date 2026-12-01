---
title: "保存Checkpoint（CheckpointSave）"
description: "工作流终点：把结果写盘并回传前端预览。"
sidebar: false
---

<div class="node-meta"><code>CheckpointSave</code><span>model/merging</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

`Save Checkpoint` 节点用于将完整的 Stable Diffusion 模型（包括 UNet、CLIP 和 VAE 组件）保存为 **.safetensors** 格式的检查点文件。 该节点主要用于模型合并工作流。在通过 `ModelMergeSimple`、`ModelMergeBlocks` 等节点创建新的合并模型后，您可以使用此节点将结果保存为可复用的检查点文件。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `model` | MODEL · 扩散模型 | —（连线输入） | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `clip` | CLIP · 文本编码器 | —（连线输入） | 此参数用于与主模型关联的 CLIP 模型，允许将其状态与主模型一同保存。 |
| `vae` | VAE · 自编码器 | —（连线输入） | 此参数用于变分自编码器（VAE）模型，允许将其状态与主模型和 CLIP 一同保存，以备将来使用或分析。 |
| `filename_prefix` | STRING | 文本 | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「保存Checkpoint」是链路末端节点，本身不再向下游输出。从 `model`、`clip`、`vae` 开始填就能跑起来。典型上游是 `CheckpointLoaderSimple`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![CheckpointSave 端口与连线示意](/svg/CheckpointSave.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[ClipMergeSimple](/nodes/01/CLIPMergeSimple) · [模型相加](/nodes/01/ModelMergeAdd) · [模型融合（分块）](/nodes/01/ModelMergeBlocks) · [模型融合（简易）](/nodes/01/ModelMergeSimple) · [模型相减](/nodes/01/ModelMergeSubtract) · [保存模型](/nodes/01/ModelSave) · [保存VAE](/nodes/01/VAESave) · [CLIP相加](/nodes/01/CLIPMergeAdd) · [CLIP相减](/nodes/01/CLIPMergeSubtract) · [ClipSave](/nodes/01/CLIPSave) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave) · [保存 LoRA](/nodes/01/SaveLoRA)

