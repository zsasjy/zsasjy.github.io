> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存图像（高级）（SaveImageAdvanced）

<div class="node-meta"><code>SaveImageAdvanced</code><span>image</span><span>角色：输出落盘</span></div>

**Save Image (Advanced)** 节点将输入图像保存到你的 ComfyUI 输出目录，并提供对文件格式、位深度和色彩空间的高级控制。它支持保存为 PNG、EXR 或 AVIF 文件（包括动画 AVIF），并可将工作流元数据嵌入保存的文件中。 ### 通用输入

## 参数

| 参数                | 类型                    | 默认 / 范围 | 说明                                                                                                   |
| ----------------- | --------------------- | ------- | ---------------------------------------------------------------------------------------------------- |
| `images`          | IMAGE · 图像            | —（连线输入） | 输入图像，原样传递。节点的 UI 输出提供已保存图像结果的列表，每个结果包含文件名、子文件夹和类型（"output"）。对于包含多个图像的动画 AVIF，UI 输出还包含 `animated` 标志。 |
| `filename_prefix` | STRING                | 文本      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。                                                                      |
| `format`          | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | 编码容器与编码器组合，如 mp4/h264。                                                                               |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供图像数据。从 `images`、`filename_prefix`（ComfyUI）、`format` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveImageAdvanced 端口与连线示意](/svg/SaveImageAdvanced.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md)
