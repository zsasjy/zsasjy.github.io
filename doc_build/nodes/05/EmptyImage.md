> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空图像（EmptyImage）

<div class="node-meta"><code>EmptyImage</code><span>image</span><span>角色：图像处理</span></div>

EmptyImage 节点用于创建具有指定尺寸和颜色的空白图像。它可以生成纯色背景图像，通常用作图像处理工作流的起点或背景图像。 就像画家在开始创作前准备一块空白画布一样，EmptyImage 节点为您提供了一块“数字画布”。您可以指定画布尺寸（宽度和高度），选择画布的底色，甚至可以一次性准备多块相同规格的画布。此节点就像一个智能美术用品商店，能够创建完全符合您尺寸和颜色要求的标准化画布。

## 参数

| 参数           | 类型  | 默认 / 范围       | 说明                                           |
| ------------ | --- | ------------- | -------------------------------------------- |
| `width`      | INT | 1 \~ 16384    | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`     | INT | 1 \~ 16384    | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `batch_size` | INT | 1 \~ 4096     | 一次生成的图片数量，显存占用线性增长。                          |
| `color`      | INT | 0 \~ 16777215 | 支持十六进制或预设色名。                                 |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 图像 | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `width`（512）、`height`（512）、`batch_size`（1） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![EmptyImage 端口与连线示意](/svg/EmptyImage.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)
