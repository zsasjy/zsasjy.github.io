---
title: "图像裁剪（ImageCropV2）"
description: "对 IMAGE 做缩放、裁剪、合成、滤镜、检测等，可多级串联。"
sidebar: false
---

<div class="node-meta"><code>ImageCropV2</code><span>image/transform</span><span>角色：图像处理</span></div>

图像裁剪节点从输入图像中提取一个矩形区域。您可以通过指定其左上角坐标以及宽度和高度来定义要保留的区域。该节点随后返回原始图像的裁剪部分。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `image` | IMAGE · 图像 | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |
| `crop_region` | BOUNDING_BOX · 包围盒 | —（连线输入） | disabled 拉伸变形；center 居中裁切保持比例。 |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`crop_region`（&#123;'x': 0, 'y': 0, 'width': 512, 'height': 512&#125;） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageCropV2 端口与连线示意](/svg/ImageCropV2.svg)

## 同类节点

[裁剪图像](/nodes/05/ImageCrop) · [按遮罩裁剪图像](/nodes/05/ImageCropToMask) · [图像翻转](/nodes/05/ImageFlip) · [外补画板](/nodes/05/ImagePadForOutpaint) · [图像旋转](/nodes/05/ImageRotate) · [图像拼接](/nodes/05/ImageStitch) · [裁剪图像（中心）](/nodes/05/CenterCropImages) · [CropByBBoxes](/nodes/05/CropByBBoxes) · [裁剪图像（随机）](/nodes/05/RandomCropImages) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode) · [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge)

