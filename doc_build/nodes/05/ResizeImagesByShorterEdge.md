> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Resize Images by Shorter Edge（ResizeImagesByShorterEdge）

<div class="node-meta"><code>ResizeImagesByShorterEdge</code><span>image/transform</span><span>角色：图像处理</span></div>

此节点用于调整图像大小，使较短边匹配指定长度，同时保持原始宽高比。它根据较短边的目标长度计算新尺寸，并返回调整后的图像。

## 参数

| 参数             | 类型         | 默认 / 范围   | 说明                  |
| -------------- | ---------- | --------- | ------------------- |
| `images`       | IMAGE · 图像 | —（连线输入）   | IMAGE 张量批次，可一次处理多张。 |
| `shorter_edge` | INT        | 1 \~ 8192 | 按较短边缩放到指定像素。        |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`shorter_edge`（512） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ResizeImagesByShorterEdge 端口与连线示意](/svg/ResizeImagesByShorterEdge.svg)

## 同类节点

[裁剪图像](/nodes/05/ImageCrop.md) · [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) · [图像翻转](/nodes/05/ImageFlip.md) · [外补画板](/nodes/05/ImagePadForOutpaint.md) · [图像旋转](/nodes/05/ImageRotate.md) · [图像拼接](/nodes/05/ImageStitch.md) · [裁剪图像（中心）](/nodes/05/CenterCropImages.md) · [CropByBBoxes](/nodes/05/CropByBBoxes.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [裁剪图像（随机）](/nodes/05/RandomCropImages.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md)
