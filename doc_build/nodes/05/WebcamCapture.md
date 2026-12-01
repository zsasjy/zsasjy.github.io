> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 网络摄像头捕获（WebcamCapture）

<div class="node-meta"><code>WebcamCapture</code><span>image</span><span>角色：图像处理</span></div>

WebcamCapture 节点用于从摄像头设备捕获图像，并将其转换为可在 ComfyUI 工作流中使用的格式。该节点继承自 LoadImage 节点，并提供控制捕获尺寸和时机的选项。启用后，每次处理工作流队列时，节点都会捕获新图像。

## 参数

| 参数                 | 类型           | 默认 / 范围      | 说明                                           |
| ------------------ | ------------ | ------------ | -------------------------------------------- |
| `image`            | WEBCAM       | —（连线输入）      | 捕获的摄像头图像，已转换为 ComfyUI 的图像格式                  |
| `width`            | INT          | 0 \~ 16384   | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`           | INT          | 0 \~ 16384   | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `capture_on_queue` | BOOLEAN · 布尔 | true / false | —                                            |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 图像 | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`width`（0）、`height`（0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![WebcamCapture 端口与连线示意](/svg/WebcamCapture.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md)
