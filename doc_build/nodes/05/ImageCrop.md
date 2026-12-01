> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 裁剪图像（ImageCrop）

<div class="node-meta"><code>ImageCrop</code><span>image/transform</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

`ImageCrop` 节点用于将图像从指定的 x 和 y 坐标开始裁剪为指定的宽度和高度。此功能对于聚焦图像的特定区域或调整图像大小以满足特定要求至关重要。

## 参数

| 参数       | 类型         | 默认 / 范围    | 说明                                           |
| -------- | ---------- | ---------- | -------------------------------------------- |
| `image`  | IMAGE · 图像 | —（连线输入）    | RGB 图像输入；尺寸不一致会被缩放或裁切。                       |
| `width`  | INT        | 1 \~ 16384 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height` | INT        | 1 \~ 16384 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `x`      | INT        | 0 \~ 16384 | 裁剪区域左上角的 x 坐标。此参数设置了裁剪宽度维度的起始点。              |
| `y`      | INT        | 0 \~ 16384 | 裁剪区域左上角的 y 坐标。此参数设置了裁剪高度维度的起始点。              |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`width`（512）、`height`（512） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![ImageCrop 端口与连线示意](/svg/ImageCrop.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) · [图像翻转](/nodes/05/ImageFlip.md) · [外补画板](/nodes/05/ImagePadForOutpaint.md) · [图像旋转](/nodes/05/ImageRotate.md) · [图像拼接](/nodes/05/ImageStitch.md) · [裁剪图像（中心）](/nodes/05/CenterCropImages.md) · [CropByBBoxes](/nodes/05/CropByBBoxes.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [裁剪图像（随机）](/nodes/05/RandomCropImages.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md) · [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)
