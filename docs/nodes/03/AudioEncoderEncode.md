---
title: "音频编码器编码（AudioEncoderEncode）"
description: "按端口类型接入对应数据，完成自身的转换或计算。"
sidebar: false
---

<div class="node-meta"><code>AudioEncoderEncode</code><span>model/conditioning</span><span>角色：功能节点</span></div>

AudioEncoderEncode 节点使用音频编码器模型将音频转换为编码表示。它接收音频编码器和音频输入，然后从音频中提取波形和采样率，并将它们传递给编码器以生成编码输出。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `audio_encoder` | AUDIO_ENCODER | —（连线输入） | AUDIO 波形数据。 |
| `audio` | AUDIO · 音频 | —（连线输入） | AUDIO 波形数据。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| AUDIO_ENCODER_OUTPUT | AUDIO_ENCODER_OUTPUT | AUDIO_ENCODER_OUTPUT |

## 怎么接

- **上游**：AudioEncoderLoader
- **下游**：同类型下游
- **接线**：上游由 AudioEncoderLoader 提供 `audio_encoder`，输出 `AUDIO_ENCODER_OUTPUT` 交给 同类型下游。

## 使用案例

从 `audio_encoder`、`audio` 开始填就能跑起来。典型接法：`AudioEncoderLoader` → 本节点 → `同类型下游`。输出类型是 AUDIO_ENCODER_OUTPUT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![AudioEncoderEncode 端口与连线示意](/svg/AudioEncoderEncode.svg)

## 同类节点

[ClipSetLastLayer](/nodes/03/CLIPSetLastLayer) · [ClipTextEncode](/nodes/03/CLIPTextEncode) · [CLIP视觉编码](/nodes/03/CLIPVisionEncode) · [内补模型条件](/nodes/03/InpaintModelConditioning) · [参考Latent](/nodes/03/ReferenceLatent) · [应用风格模型](/nodes/03/StyleModelApply) · [CLIP文本编码(ControlNet)](/nodes/03/CLIPTextEncodeControlnet) · [规格化视频Latent](/nodes/03/NormalizeVideoLatentStart) · [PiD 条件处理](/nodes/03/PiDConditioning) · [多参考潜空间](/nodes/03/ReferenceMultiLatent) · [ReferenceTimbreAudio](/nodes/03/ReferenceTimbreAudio) · [保存条件](/nodes/03/SaveConditioning)

