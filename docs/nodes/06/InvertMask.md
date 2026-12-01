---
title: "反转遮罩（InvertMask）"
description: "生成或修整 MASK（膨胀、羽化、反转、通道提取），供局部重绘和合成使用。"
sidebar: false
---

<div class="node-meta"><code>InvertMask</code><span>image/mask</span><span>角色：遮罩处理</span><span class="star">★ 常用节点</span></div>

InvertMask 节点用于反转给定蒙版的值，有效交换蒙版区域与非蒙版区域。此操作在需要切换前景与背景关注焦点的图像处理任务中至关重要。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `mask` | MASK · 遮罩 | —（连线输入） | 白色区域参与运算。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| MASK | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / 分割检测
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `mask` 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![InvertMask 端口与连线示意](/svg/InvertMask.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[裁剪遮罩](/nodes/06/CropMask) · [羽化遮罩](/nodes/06/FeatherMask) · [扩展遮罩](/nodes/06/GrowMask) · [图像颜色到遮罩](/nodes/06/ImageColorToMask) · [图像转换为遮罩](/nodes/06/ImageToMask) · [合成遮罩](/nodes/06/MaskComposite) · [预览遮罩](/nodes/06/MaskPreview) · [遮罩转换为图像](/nodes/06/MaskToImage) · [纯块遮罩](/nodes/06/SolidMask) · [遮罩阈值](/nodes/06/ThresholdMask) · [批量mask](/nodes/06/BatchMasksNode) · [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess)

