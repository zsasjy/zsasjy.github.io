> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存图像（SaveImage）

<div class="node-meta"><code>SaveImage</code><span>image</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

SaveImage 节点将输入的图像以 PNG 文件的形式保存到你的 ComfyUI 输出目录中。它可以将工作流元数据（例如提示词）嵌入到每个保存的文件中，并原样返回图像，以便其他节点仍可继续使用这些图像。

## 参数

| 参数                | 类型         | 默认 / 范围 | 说明                              |
| ----------------- | ---------- | ------- | ------------------------------- |
| `images`          | IMAGE · 图像 | —（连线输入） | 原始的输入图像，在保存到磁盘后原样返回。            |
| `filename_prefix` | STRING     | 文本      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

把 IMAGE 落盘到 `output/` 目录，`filename_prefix` 决定文件名前缀，比如填 `case/text2img` 会存到 `output/case/` 下。

工作流里可以放多个 SaveImage 做分叉输出（原图 + 放大图各存一份），互不影响。

它没有输出端口，是链路的终点。只想预览不落盘的话，用 `PreviewImage` 更省磁盘。

## 端口与连线示意

![SaveImage 端口与连线示意](/svg/SaveImage.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)
