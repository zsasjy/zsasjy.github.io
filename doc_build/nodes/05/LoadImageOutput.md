> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载图像（来自输出）（LoadImageOutput）

<div class="node-meta"><code>LoadImageOutput</code><span>image</span><span>角色：图像处理</span></div>

LoadImageOutput 节点用于从输出文件夹加载图像。当您点击刷新按钮时，它会更新可用图像列表并自动选择第一张图像，方便您快速浏览生成的图像。

## 参数

| 参数      | 类型    | 默认 / 范围      | 说明                     |
| ------- | ----- | ------------ | ---------------------- |
| `image` | COMBO | 文件/选项（运行时列出） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 图像 | IMAGE | 图像 |
| 遮罩 | MASK  | 遮罩 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadImageOutput 端口与连线示意](/svg/LoadImageOutput.svg)

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)
