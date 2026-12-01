---
title: "Checkpoint加载器（简易）（CheckpointLoaderSimple）"
description: "模型链的起点：把磁盘权重读进显存，向下游供应 MODEL（可同时供应 CLIP、VAE）。"
sidebar: false
---

<div class="node-meta"><code>CheckpointLoaderSimple</code><span>model/loaders</span><span>角色：模型加载</span><span class="star">★ 常用节点</span></div>

加载扩散模型 checkpoint 文件，并将其拆分为三个核心组件：用于对潜变量去噪的主模型、CLIP 文本编码器，以及 VAE 图像编码器/解码器。该节点会自动检测 `ComfyUI/models/checkpoints` 文件夹中的所有模型文件，以及 `extra_model_paths.yaml` 文件中配置的任何其他路径。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `ckpt_name` | COMBO | 文件/选项（运行时列出） | 整合包（UNet+CLIP+VAE）文件名，放 models/checkpoints。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| 扩散模型 | MODEL | 扩散模型 |
| 文本编码器 | CLIP | 文本编码器 |
| 自编码器 | VAE | 自编码器 |

## 怎么接

- **上游**：—
- **下游**：KSampler / 下一个补丁节点
- **接线**：输出 `MODEL` 接 KSampler 的 `model`（中间可插入 LoRA / 补丁节点）；模型家族必须与后面用的 CLIP、VAE、ControlNet 一致。

## 使用案例

一次给出 MODEL / CLIP / VAE 三路输出，是所有 SD1.5、SDXL 类工作流的起点。三路都要接，少一路后面就断：

- `MODEL` → `KSampler.model`（中间可插 LoRA）
- `CLIP` → `CLIPTextEncode.clip`（正反向两个都要接）
- `VAE` → `VAEDecode.vae`，图生图时还要接 `VAEEncode.vae`

只加载框里的 `.safetensors`（放在 `models/checkpoints`），这条链路就通了。

## 端口与连线示意

![CheckpointLoaderSimple 端口与连线示意](/svg/CheckpointLoaderSimple.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader) · [加载ControlNet模型](/nodes/01/ControlNetLoader) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader) · [Diffusers加载器](/nodes/01/DiffusersLoader) · [双CLIP加载器](/nodes/01/DualCLIPLoader) · [超网络加载器](/nodes/01/HypernetworkLoader) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader) · [加载LoRA](/nodes/01/LoraLoader) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly) · [加载风格模型](/nodes/01/StyleModelLoader)

