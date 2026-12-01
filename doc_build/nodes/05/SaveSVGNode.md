> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存SVG（SaveSVGNode）

<div class="node-meta"><code>SaveSVGNode</code><span>image</span><span>角色：输出落盘</span></div>

将 SVG 文件保存到磁盘。此节点将 SVG 数据作为输入，并将其写入 ComfyUI 输出目录，自动使用计数器后缀处理文件命名。当工作流提示信息可用时，它会直接作为元数据元素嵌入到 SVG 文件中。

## 参数

| 参数                | 类型     | 默认 / 范围 | 说明                              |
| ----------------- | ------ | ------- | ------------------------------- |
| `svg`             | SVG    | —（连线输入） | 保存后传递的原始 SVG 数据                 |
| `filename_prefix` | STRING | 文本      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |

## 输出

| 输出  | 类型  | 说明  |
| --- | --- | --- |
| svg | SVG | SVG |

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `svg` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

从 `svg`、`filename_prefix`（svg/ComfyUI） 开始填就能跑起来。典型上游是 `VAEDecode`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveSVGNode 端口与连线示意](/svg/SaveSVGNode.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md)
