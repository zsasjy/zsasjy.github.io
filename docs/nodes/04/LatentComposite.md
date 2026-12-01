---
title: "合成Latent（LatentComposite）"
description: "对 LATENT 做缩放、拼接、裁剪、混合等操作，位于采样前后。"
sidebar: false
---

<div class="node-meta"><code>LatentComposite</code><span>model/latent</span><span>角色：潜空间处理</span><span class="star">★ 常用节点</span></div>

LatentComposite 节点旨在将两个潜在表示混合或合并为单个输出。此过程通过以受控方式结合输入潜在特征，对于创建复合图像或特征至关重要。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `samples_to` | LATENT · 潜空间 | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `samples_from` | LATENT · 潜空间 | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `x` | INT | 0 ~ 16384，步长 8 | `Latent从` 潜在将被放置在 `Latent到` 上的 x 坐标（水平位置）。它决定了合成的水平对齐方式。 |
| `y` | INT | 0 ~ 16384，步长 8 | `Latent从` 潜在将被放置在 `Latent到` 上的 y 坐标（垂直位置）。它决定了合成的垂直对齐方式。 |
| `feather` | INT | 0 ~ 16384，步长 8 | 遮罩边缘过渡宽度，避免硬边。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples_to`、`samples_from`、`x`（0） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentComposite 端口与连线示意](/svg/LatentComposite.svg)

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked) · [缩放Latent](/nodes/04/LatentUpscale) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy) · [加载Latent](/nodes/04/LoadLatent) · [保存Latent](/nodes/04/SaveLatent) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask) · [VAE解码](/nodes/04/VAEDecode) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled) · [VAE编码](/nodes/04/VAEEncode) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint) · [空Latent音频](/nodes/04/EmptyLatentAudio)

