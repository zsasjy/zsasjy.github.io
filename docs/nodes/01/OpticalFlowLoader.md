---
title: "加载光流模型（OpticalFlowLoader）"
description: "按端口类型接入对应数据，完成自身的转换或计算。"
sidebar: false
---

<div class="node-meta"><code>OpticalFlowLoader</code><span>model/loaders</span><span>角色：功能节点</span></div>

从 `models/optical_flow/` 文件夹加载光流模型。目前仅支持 torchvision 的 RAFT-large 格式，该格式是 VOIDWarpedNoise 节点所使用的模型。ComfyUI 不会自动下载光流权重；您必须手动将检查点文件放置在 `models/optical_flow/` 目录中。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `model_name` | COMBO | 文件/选项（运行时列出） | 要加载的光流模型。文件必须放置在 `optical_flow` 文件夹中。目前仅支持 torchvision 的 `raft_large.pth`。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| OPTICAL_FLOW | OPTICAL_FLOW | OPTICAL_FLOW |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `OPTICAL_FLOW` 供下游使用。

## 使用案例

从 `model_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 OPTICAL_FLOW，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![OpticalFlowLoader 端口与连线示意](/svg/OpticalFlowLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple) · [加载ControlNet模型](/nodes/01/ControlNetLoader) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader) · [Diffusers加载器](/nodes/01/DiffusersLoader) · [双CLIP加载器](/nodes/01/DualCLIPLoader) · [超网络加载器](/nodes/01/HypernetworkLoader) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader) · [加载LoRA](/nodes/01/LoraLoader) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly)

