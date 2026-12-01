> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载图像（LoadImage）

<div class="node-meta"><code>LoadImage</code><span>image</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

LoadImage 节点用于从指定路径加载并预处理图像。它处理包含多帧的图像格式，根据 EXIF 数据应用必要的变换（如旋转），归一化像素值，并可选择为包含 Alpha 通道的图像生成遮罩。该节点是准备图像以供后续处理或分析的关键组件。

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

从 `input/` 目录选一张图，这是所有「以图为主」的工作流的起点。三种典型接法：

- 接 `VAEEncode` 做图生图，`denoise` 决定改动幅度；
- 接 `VAEEncodeForInpaint` 做局部重绘，同时用它的 MASK 输出框住要改的区域；
- 接 `ImageScale` 或 `ControlNet` 预处理器，把图片转成控制条件。

同一个节点有两个输出：`IMAGE` 给图像链路，`MASK` 只有在图片带 alpha 通道时才有内容。

## 端口与连线示意

![LoadImage 端口与连线示意](/svg/LoadImage.svg)

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)
