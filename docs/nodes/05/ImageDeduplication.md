---
title: "图像去重（ImageDeduplication）"
description: "对 IMAGE 做缩放、裁剪、合成、滤镜、检测等，可多级串联。"
sidebar: false
---

<div class="node-meta"><code>ImageDeduplication</code><span>image/batch</span><span>角色：图像处理</span></div>

此节点用于从一批图像中移除重复或高度相似的图像。其工作原理是为每张图像创建感知哈希——一种基于视觉内容的简单数值指纹——然后进行比较。哈希值相似度超过设定阈值的图像将被视为重复项并过滤掉。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `images` | IMAGE · 图像 | —（连线输入） | IMAGE 张量批次，可一次处理多张。 |
| `similarity_threshold` | FLOAT | 0.0 ~ 1.0 | — |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`similarity_threshold`（0.95） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageDeduplication 端口与连线示意](/svg/ImageDeduplication.svg)

## 同类节点

[组合图像批次](/nodes/05/ImageBatch) · [从批次获取图像](/nodes/05/ImageFromBatch) · [复制图像批次](/nodes/05/RepeatImageBatch) · [批量图像](/nodes/05/BatchImagesNode) · [图像表格](/nodes/05/ImageGrid) · [将图块列表合并为图像](/nodes/05/ImageMergeTileList) · [融合图像序列](/nodes/05/MergeImageLists) · [重设图像批次](/nodes/05/RebatchImages) · [打乱图像数据集](/nodes/05/ShuffleDataset) · [打乱图像文本数据集](/nodes/05/ShuffleImageTextDataset) · [将图像拆分为图块列表](/nodes/05/SplitImageToTileList)

