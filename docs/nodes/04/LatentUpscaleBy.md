---
title: "缩放Latent（比例）（LatentUpscaleBy）"
description: "对 LATENT 做缩放、拼接、裁剪、混合等操作，位于采样前后。"
sidebar: false
---

<div class="node-meta"><code>LatentUpscaleBy</code><span>model/latent</span><span>角色：潜空间处理</span><span class="star">★ 常用节点</span></div>

LatentUpscaleBy 节点用于对图像的潜在表示进行放大。它允许调整缩放因子和放大方法，从而灵活提升潜在样本的分辨率。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `samples` | LATENT · 潜空间 | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `upscale_method` | COMBO | nearest-exact、bilinear、area、bicubic …共 5 项 | nearest-exact 最快、lanczos 最锐、bicubic 最均衡。 |
| `scale_by` | FLOAT | 0.01 ~ 8.0，步长 0.01 | 整体缩放比例。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| 潜空间 | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`upscale_method`（nearest-exact、bilinear、area、bicubic …共 5 项）、`scale_by`（1.5） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentUpscaleBy 端口与连线示意](/svg/LatentUpscaleBy.svg)

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage) · [合成Latent](/nodes/04/LatentComposite) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked) · [缩放Latent](/nodes/04/LatentUpscale) · [加载Latent](/nodes/04/LoadLatent) · [保存Latent](/nodes/04/SaveLatent) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask) · [VAE解码](/nodes/04/VAEDecode) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled) · [VAE编码](/nodes/04/VAEEncode) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint) · [空Latent音频](/nodes/04/EmptyLatentAudio)

