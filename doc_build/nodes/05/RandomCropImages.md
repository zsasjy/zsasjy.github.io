> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 裁剪图像（随机）（RandomCropImages）

<div class="node-meta"><code>RandomCropImages</code><span>image/transform</span><span>角色：图像处理</span></div>

随机裁剪图像节点从每张输入图像中随机选取一个矩形区域，并将其裁剪为指定的宽度和高度。该操作常用于数据增强，以生成训练图像的变体。裁剪的随机位置由种子值决定，确保相同的裁剪结果可以复现。

## 参数

| 参数       | 类型         | 默认 / 范围   | 说明                                           |
| -------- | ---------- | --------- | -------------------------------------------- |
| `images` | IMAGE · 图像 | —（连线输入）   | IMAGE 张量批次，可一次处理多张。                          |
| `width`  | INT        | 1 \~ 8192 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height` | INT        | 1 \~ 8192 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `seed`   | INT        | ≥ 0       | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。      |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`width`（512）、`height`（512） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![RandomCropImages 端口与连线示意](/svg/RandomCropImages.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。
- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[裁剪图像](/nodes/05/ImageCrop.md) · [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) · [图像翻转](/nodes/05/ImageFlip.md) · [外补画板](/nodes/05/ImagePadForOutpaint.md) · [图像旋转](/nodes/05/ImageRotate.md) · [图像拼接](/nodes/05/ImageStitch.md) · [裁剪图像（中心）](/nodes/05/CenterCropImages.md) · [CropByBBoxes](/nodes/05/CropByBBoxes.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md) · [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)
