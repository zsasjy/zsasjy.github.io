---
title: "遮罩转换为图像（MaskToImage）"
description: "把 MASK 可视化成 IMAGE，便于预览或再处理。"
sidebar: false
---

<div class="node-meta"><code>MaskToImage</code><span>image/mask</span><span>角色：遮罩转图像</span><span class="star">★ 常用节点</span></div>

`MaskToImage` 节点旨在将遮罩转换为图像格式。此转换允许将遮罩可视化为图像并进行进一步处理，从而在基于遮罩的操作与基于图像的应用之间建立桥梁。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `mask` | MASK · 遮罩 | —（连线输入） | 白色区域参与运算。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / 分割检测
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把 `mask` 接入即可。

## 使用案例

把 MASK 转成 IMAGE，用来**可视化检查遮罩对不对**。

局部重绘调不通时，先接一个 MaskToImage + PreviewImage，确认遮罩区域是不是你想要的那块 —— 白是要改的，黑是保留的。

它不改变遮罩内容，只是换个类型方便查看。

## 端口与连线示意

![MaskToImage 端口与连线示意](/svg/MaskToImage.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[裁剪遮罩](/nodes/06/CropMask) · [羽化遮罩](/nodes/06/FeatherMask) · [扩展遮罩](/nodes/06/GrowMask) · [图像颜色到遮罩](/nodes/06/ImageColorToMask) · [图像转换为遮罩](/nodes/06/ImageToMask) · [反转遮罩](/nodes/06/InvertMask) · [合成遮罩](/nodes/06/MaskComposite) · [预览遮罩](/nodes/06/MaskPreview) · [纯块遮罩](/nodes/06/SolidMask) · [遮罩阈值](/nodes/06/ThresholdMask) · [批量mask](/nodes/06/BatchMasksNode) · [VOIDQuadmaskPreprocess](/nodes/06/VOIDQuadmaskPreprocess)

