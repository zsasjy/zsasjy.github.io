> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存图像数据集（SaveImageDataSetToFolder）

<div class="node-meta"><code>SaveImageDataSetToFolder</code><span>image</span><span>角色：输出落盘</span></div>

此节点将图像列表保存到 ComfyUI 输出目录内的指定文件夹中。它使用可配置的文件名前缀将每张图像作为 PNG 文件写入磁盘。此节点已弃用，并被现有的 Save Image 节点取代，在现有节点中可以在文件名前缀中指定目标文件夹。

## 参数

| 参数                | 类型         | 默认 / 范围             | 说明                              |
| ----------------- | ---------- | ------------------- | ------------------------------- |
| `images`          | IMAGE · 图像 | —（连线输入）             | IMAGE 张量批次，可一次处理多张。             |
| `folder_name`     | STRING     | 文本                  | —                               |
| `filename_prefix` | STRING     | 文本                  | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |
| `mode`            | COMBO      | overwrite、increment | —                               |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「保存图像数据集」是链路末端节点，本身不再向下游输出。从 `images`、`folder_name`（dataset）、`filename_prefix`（image） 开始填就能跑起来。典型上游是 `LoadImage`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveImageDataSetToFolder 端口与连线示意](/svg/SaveImageDataSetToFolder.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md)
