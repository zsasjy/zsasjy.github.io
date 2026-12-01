> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Painter（Painter）

<div class="node-meta"><code>Painter</code><span>image</span><span>角色：图像处理</span></div>

Painter 节点提供了一个交互式画布，用于直接在 ComfyUI 中创建或编辑图像和遮罩。它允许您从空白画布或现有图像开始，使用画笔工具进行绘制，并输出最终图像和相应的 Alpha 遮罩。遮罩定义了绘制区域，这些区域随后会合成到基础图像或背景颜色之上。

## 参数

| 参数          | 类型         | 默认 / 范围          | 说明                                                 |
| ----------- | ---------- | ---------------- | -------------------------------------------------- |
| `mask`      | STRING     | 文本               | 从绘图中提取的 Alpha 通道（透明度）遮罩。白色区域代表绘制的区域，黑色区域代表未触及的背景。  |
| `width`     | INT        | 64 \~ 4096，步长 64 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。       |
| `height`    | INT        | 64 \~ 4096，步长 64 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。               |
| `bg_color`  | COLOR      | —（连线输入）          | —                                                  |
| `image`（选填） | IMAGE · 图像 | —（连线输入）          | 最终的合成图像。这是将绘制区域（来自 `mask`）混合到提供的基础 `图像` 或彩色背景上的结果。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |
| MASK  | MASK  | 遮罩 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `mask`（文本）、`width`（512）、`height`（512） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![Painter 端口与连线示意](/svg/Painter.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md)
