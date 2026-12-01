---
title: "加载图像数据集（LoadImageDataSetFromFolder）"
description: "对 IMAGE 做缩放、裁剪、合成、滤镜、检测等，可多级串联。"
sidebar: false
---

<div class="node-meta"><code>LoadImageDataSetFromFolder</code><span>image</span><span>角色：图像处理</span></div>

此节点从 ComfyUI 主输入目录中选定的子文件夹加载多张图像，并以列表形式返回。它会扫描所选文件夹中 PNG、JPG、JPEG 或 WEBP 格式的图像文件，因此非常适合用于批处理或准备图像数据集。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `folder` | COMBO | 3d | — |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `folder`（3d） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadImageDataSetFromFolder 端口与连线示意](/svg/LoadImageDataSetFromFolder.svg)

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize) · [加载图像](/nodes/05/LoadImage) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask) · [预览图像](/nodes/05/PreviewImage) · [保存图像](/nodes/05/SaveImage) · [AddLayer](/nodes/05/AddLayer) · [空图像](/nodes/05/EmptyImage) · [图像对比](/nodes/05/ImageCompare) · [创建分层图像](/nodes/05/ImageCompositor) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes) · [加载图像（来自输出）](/nodes/05/LoadImageOutput) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder)

