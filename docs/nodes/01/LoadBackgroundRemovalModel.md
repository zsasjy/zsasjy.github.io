---
title: "加载背景移除模型（LoadBackgroundRemovalModel）"
description: "按端口类型接入对应数据，完成自身的转换或计算。"
sidebar: false
---

<div class="node-meta"><code>LoadBackgroundRemovalModel</code><span>model/loaders</span><span>角色：功能节点</span></div>

从文件加载背景移除模型。此节点会准备好模型，以便其他节点使用它从图像中移除背景。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `bg_removal_name` | COMBO | 文件/选项（运行时列出） | — |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| bg_model | BACKGROUND_REMOVAL | BACKGROUND_REMOVAL |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `bg_model` 供下游使用。

## 使用案例

从 `bg_removal_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 BACKGROUND_REMOVAL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadBackgroundRemovalModel 端口与连线示意](/svg/LoadBackgroundRemovalModel.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple) · [加载ControlNet模型](/nodes/01/ControlNetLoader) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader) · [Diffusers加载器](/nodes/01/DiffusersLoader) · [双CLIP加载器](/nodes/01/DualCLIPLoader) · [超网络加载器](/nodes/01/HypernetworkLoader) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader) · [加载LoRA](/nodes/01/LoraLoader) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly)

