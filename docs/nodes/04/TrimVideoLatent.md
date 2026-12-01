---
title: "修剪视频Latent（TrimVideoLatent）"
description: "对 LATENT 做缩放、拼接、裁剪、混合等操作，位于采样前后。"
sidebar: false
---

<div class="node-meta"><code>TrimVideoLatent</code><span>model/latent</span><span>角色：潜空间处理</span></div>

TrimVideoLatent 节点从视频潜空间表示的开头移除帧。它接收一个潜空间视频样本，从开头修剪掉指定数量的帧，然后返回视频的剩余部分。这使您能够通过移除初始帧来缩短视频序列。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `samples` | LATENT · 潜空间 | —（连线输入） | LATENT。采样器的输入/输出，需 VAE 解码才能看图。 |
| `trim_amount` | INT | 0 ~ 99999 | 按时间或帧号截取片段。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：VAEDecode / 下一段采样
- **接线**：接在 EmptyLatentImage / VAEEncode / 上一次采样之后，输出接着进 KSampler 或 VAEDecode；潜空间操作比像素空间快得多，放大和拼接优先在这一层做。

## 使用案例

属于「潜空间处理」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `samples`、`trim_amount`（0） 开始填就能跑起来。典型接法：`EmptyLatentImage` → 本节点 → `VAEDecode`。输出类型是 LATENT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TrimVideoLatent 端口与连线示意](/svg/TrimVideoLatent.svg)

## 同类节点

[空Latent图像](/nodes/04/EmptyLatentImage) · [合成Latent](/nodes/04/LatentComposite) · [合成Latent遮罩](/nodes/04/LatentCompositeMasked) · [缩放Latent](/nodes/04/LatentUpscale) · [缩放Latent（比例）](/nodes/04/LatentUpscaleBy) · [加载Latent](/nodes/04/LoadLatent) · [保存Latent](/nodes/04/SaveLatent) · [设置Latent噪波遮罩](/nodes/04/SetLatentNoiseMask) · [VAE解码](/nodes/04/VAEDecode) · [VAE解码（分块）](/nodes/04/VAEDecodeTiled) · [VAE编码](/nodes/04/VAEEncode) · [VAE编码（局部重绘）](/nodes/04/VAEEncodeForInpaint)

