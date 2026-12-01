> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CropByBBoxes（CropByBBoxes）

<div class="node-meta"><code>CropByBBoxes</code><span>image/transform</span><span>角色：图像处理</span></div>

CropByBBoxes 节点从输入图像批次中提取并调整特定矩形区域的大小。它使用提供的边界框坐标来定义每个图像的裁剪区域。裁剪后的区域会被调整到指定的输出尺寸，并可以选择拉伸裁剪区域或填充以保持其原始宽高比。

## 参数

| 参数              | 类型                 | 默认 / 范围         | 说明                          |
| --------------- | ------------------ | --------------- | --------------------------- |
| `image`         | IMAGE · 图像         | —（连线输入）         | 所有裁剪并调整大小后的区域，堆叠成一个图像批次。    |
| `bboxes`        | BOUNDING_BOX · 包围盒 | —（连线输入）         | 定义裁剪区域的边界框列表。此输入为强制连接，必须连接。 |
| `output_width`  | INT                | 64 \~ 4096，步长 8 | 每个裁剪区域调整后的宽度（默认值：512）。      |
| `output_height` | INT                | 64 \~ 4096，步长 8 | 每个裁剪区域调整后的高度（默认值：512）。      |
| `padding`       | INT                | 0 \~ 1024       | 裁剪前在边界框每侧添加的额外像素填充（默认值：0）。  |
| `keep_aspect`   | COMBO              | stretch、pad     | —                           |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`bboxes`（\{'x': 0, 'y': 0, 'width': 512, 'height': 512}）、`output_width`（512） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CropByBBoxes 端口与连线示意](/svg/CropByBBoxes.svg)

## 同类节点

[裁剪图像](/nodes/05/ImageCrop.md) · [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) · [图像翻转](/nodes/05/ImageFlip.md) · [外补画板](/nodes/05/ImagePadForOutpaint.md) · [图像旋转](/nodes/05/ImageRotate.md) · [图像拼接](/nodes/05/ImageStitch.md) · [裁剪图像（中心）](/nodes/05/CenterCropImages.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [裁剪图像（随机）](/nodes/05/RandomCropImages.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md) · [缩放图像（长边）](/nodes/05/ResizeImagesByLongerEdge.md)
