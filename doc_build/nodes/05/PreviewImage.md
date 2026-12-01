> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 预览图像（PreviewImage）

<div class="node-meta"><code>PreviewImage</code><span>image</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

PreviewImage 节点用于创建临时预览图像。它会自动为每张图像生成唯一的临时文件名，将图像压缩到指定级别，并保存到临时目录中。此功能特别适用于在处理过程中生成图像预览，而不会影响原始文件。

## 参数

| 参数       | 类型         | 默认 / 范围 | 说明                  |
| -------- | ---------- | ------- | ------------------- |
| `images` | IMAGE · 图像 | —（连线输入） | IMAGE 张量批次，可一次处理多张。 |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

在工作流里直接预览图片，不写入 output 目录。

和 `SaveImage` 的区别：它只是临时预览（存在 temp 目录），适合调参时反复看结果，跑完不占输出空间。

可以放多个在链路不同位置，用来确认中间结果 —— 比如 VAE 解码后、放大前后。

## 端口与连线示意

![PreviewImage 端口与连线示意](/svg/PreviewImage.svg)

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)
