> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 缩放图像（长边）（ResizeImagesByLongerEdge）

<div class="node-meta"><code>ResizeImagesByLongerEdge</code><span>image/transform</span><span>角色：图像处理</span></div>

按较长边调整图像大小节点可调整一个或多个图像的尺寸，使其最长边与指定的目标长度匹配。它会自动判断宽度或高度中哪一边更长，并按比例缩放另一边，以保持原始宽高比。这对于根据图像的最大维度标准化图像尺寸非常有用。

## 参数

| 参数            | 类型         | 默认 / 范围   | 说明                  |
| ------------- | ---------- | --------- | ------------------- |
| `images`      | IMAGE · 图像 | —（连线输入）   | IMAGE 张量批次，可一次处理多张。 |
| `longer_edge` | INT        | 1 \~ 8192 | 按较长边缩放到指定像素。        |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`longer_edge`（1024） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ResizeImagesByLongerEdge 端口与连线示意](/svg/ResizeImagesByLongerEdge.svg)

## 同类节点

[裁剪图像](/nodes/05/ImageCrop.md) · [按遮罩裁剪图像](/nodes/05/ImageCropToMask.md) · [图像翻转](/nodes/05/ImageFlip.md) · [外补画板](/nodes/05/ImagePadForOutpaint.md) · [图像旋转](/nodes/05/ImageRotate.md) · [图像拼接](/nodes/05/ImageStitch.md) · [裁剪图像（中心）](/nodes/05/CenterCropImages.md) · [CropByBBoxes](/nodes/05/CropByBBoxes.md) · [图像裁剪](/nodes/05/ImageCropV2.md) · [裁剪图像（随机）](/nodes/05/RandomCropImages.md) · [调整尺寸并填充图像](/nodes/05/ResizeAndPadImage.md) · [调整图像/掩码大小](/nodes/05/ResizeImageMaskNode.md)
