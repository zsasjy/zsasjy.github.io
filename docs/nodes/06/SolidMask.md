---
title: "纯块遮罩（SolidMask）"
description: "生成或修整 MASK（膨胀、羽化、反转、通道提取），供局部重绘和合成使用。"
sidebar: false
---

<div class="node-meta"><code>SolidMask</code><span>image/mask</span><span>角色：遮罩处理</span><span class="star">★ 常用节点</span></div>

SolidMask 节点用于生成一个在整个区域内具有指定值的均匀遮罩。它旨在创建具有特定尺寸和强度的遮罩，适用于各种图像处理和遮罩任务。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `value` | FLOAT | 0.0 ~ 1.0，步长 0.01 | 常量值输出。 |
| `width` | INT | 1 ~ 16384 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height` | INT | 1 ~ 16384 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| MASK | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / SAM3_Detect
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `value`（1.0）、`width`（512）、`height`（512） 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![SolidMask 端口与连线示意](/svg/SolidMask.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[裁剪遮罩](/nodes/06/CropMask) · [羽化遮罩](/nodes/06/FeatherMask) · [扩展遮罩](/nodes/06/GrowMask) · [图像颜色到遮罩](/nodes/06/ImageColorToMask) · [图像转换为遮罩](/nodes/06/ImageToMask) · [反转遮罩](/nodes/06/InvertMask) · [合成遮罩](/nodes/06/MaskComposite) · [预览遮罩](/nodes/06/MaskPreview) · [遮罩转换为图像](/nodes/06/MaskToImage) · [遮罩阈值](/nodes/06/ThresholdMask) · [批量mask](/nodes/06/BatchMasksNode) · [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess)

