---
title: "T5Tokenizer设置（T5TokenizerOptions）"
description: "修改文本塔行为（层数、权重、钩子），串在 CLIP → CLIPTextEncode 之间。"
sidebar: false
---

<div class="node-meta"><code>T5TokenizerOptions</code><span>model/conditioning</span><span>角色：CLIP 处理</span></div>

T5TokenizerOptions 节点为各种 T5 模型类型配置分词器设置。它为多个 T5 模型变体设置最小填充和最小长度参数，包括 t5xxl、pile_t5xl、t5base、mt5xl 和 umt5xxl。该节点接收一个 CLIP 输入，将设置应用到其副本，并返回修改后的 CLIP。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `clip` | CLIP · 文本编码器 | —（连线输入） | 要为其配置分词器选项的 CLIP 模型 |
| `min_padding` | INT | 0 ~ 10000 | 随机/限制范围下界。 |
| `min_length` | INT | 0 ~ 10000 | 随机/限制范围下界。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| CLIP | CLIP | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode
- **接线**：夹在 CLIP 与 CLIPTextEncode 之间，用来改层数、权重或挂钩子；输出仍接 `clip`。

## 使用案例

属于「CLIP 处理」类节点，向下游提供文本编码器。从 `clip`、`min_padding`（0）、`min_length`（0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![T5TokenizerOptions 端口与连线示意](/svg/T5TokenizerOptions.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer) · [ClipTextEncode](/nodes/03/CLIPTextEncode) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode) · [内补模型条件](/nodes/03/InpaintModelConditioning) · [参考Latent](/nodes/03/ReferenceLatent) · [应用风格模型](/nodes/03/StyleModelApply) · [音频编码器编码](/nodes/03/AudioEncoderEncode) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart) · [PiD 条件处理](/nodes/03/PiDConditioning) · [多参考潜空间](/nodes/03/ReferenceMultiLatent) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio)

