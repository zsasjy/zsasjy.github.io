---
title: "四重CLIP加载器（QuadrupleCLIPLoader）"
description: "为提示词编码准备文本塔，单独加载时输出 CLIP 给 CLIPTextEncode 使用。"
sidebar: false
---

<div class="node-meta"><code>QuadrupleCLIPLoader</code><span>model/loaders</span><span>角色：文本编码器加载</span></div>

四重 CLIP 加载器（QuadrupleCLIPLoader）是 ComfyUI 的核心节点之一，最初为支持 HiDream I1 版本模型而添加。如果发现此节点缺失，请尝试将 ComfyUI 更新至最新版本以确保节点支持。 该节点需要 4 个 CLIP 模型，分别对应参数 `clip_name1`、`clip_name2`、`clip_name3` 和 `clip_name4`，并将输出一个 CLIP 模型供后续节点使用。 此节点会检测位于 `ComfyUI/models/text_encoders` 文件夹中的模型，同时也会读取 extra_model_paths.yaml 文件中配置的其他路径下的模型。有时，在添加模型后，您可能需要**重新加载 ComfyUI 界面**，以便其读取相应文件夹中的模型文件。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `clip_name1` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 双文本塔模型的第一个塔（如 clip_l）。 |
| `clip_name2` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 双文本塔模型的第二个塔（如 t5xxl）。 |
| `clip_name3` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 三文本塔模型的第三个塔（SD3.5 等）。 |
| `clip_name4` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 把提示词编码成条件的文本塔，必须与模型家族匹配。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| CLIP | CLIP | 文本编码器 |

## 怎么接

- **上游**：—
- **下游**：CLIPTextEncode
- **接线**：输出 CLIP 接 CLIPTextEncode（或 DualCLIPLoader）的 `clip`；选错文本塔会直接报维度不匹配。

## 使用案例

属于「文本编码器加载」类节点，向下游提供文本编码器。从 `clip_name1`（qwen3vl_4b_int8_convrot.safetensors）、`clip_name2`（qwen3vl_4b_int8_convrot.safetensors）、`clip_name3`（qwen3vl_4b_int8_convrot.safetensors） 开始填就能跑起来。输出通常接 `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![QuadrupleCLIPLoader 端口与连线示意](/svg/QuadrupleCLIPLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple) · [加载ControlNet模型](/nodes/01/ControlNetLoader) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader) · [Diffusers加载器](/nodes/01/DiffusersLoader) · [双CLIP加载器](/nodes/01/DualCLIPLoader) · [超网络加载器](/nodes/01/HypernetworkLoader) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader) · [加载LoRA](/nodes/01/LoraLoader) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly)

