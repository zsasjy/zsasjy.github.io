> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 裁剪图像（中心）（CenterCropImages）

<div class="node-meta"><code>CenterCropImages</code><span>image/transform</span><span>角色：图像处理</span></div>

中心裁剪图像节点从图像中心裁剪出指定宽度和高度的区域。它会计算输入图像的中心区域，并提取出定义尺寸的矩形区域。如果请求的裁剪尺寸大于图像本身，裁剪将被限制在图像的边界内。

## 参数

| 参数       | 类型         | 默认 / 范围   | 说明                                           |
| -------- | ---------- | --------- | -------------------------------------------- |
| `images` | IMAGE · 图像 | —（连线输入）   | IMAGE 张量批次，可一次处理多张。                          |
| `width`  | INT        | 1 \~ 8192 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height` | INT        | 1 \~ 8192 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`width`（512）、`height`（512） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![CenterCropImages 端口与连线示意](/svg/CenterCropImages.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[裁剪图像](/nodes/05/ImageCrop.md) · [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) · [图像翻转](/nodes/05/ImageFlip.md) · [外补画板](/nodes/05/ImagePadForOutpaint.md) · [图像旋转](/nodes/05/ImageRotate.md) · [图像拼接](/nodes/05/ImageStitch.md) · [CropByBBoxes](/nodes/05/CropByBBoxes.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [裁剪图像（随机）](/nodes/05/RandomCropImages.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md) · [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)
