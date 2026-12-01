> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像YUV到RGB（ImageYUVToRGB）

<div class="node-meta"><code>ImageYUVToRGB</code><span>image/color</span><span>角色：图像处理</span></div>

ImageYUVToRGB 节点将 YUV 色彩空间图像转换为 RGB 色彩空间。它接收三张独立的输入图像，分别表示 Y（亮度）、U（蓝色投影）和 V（红色投影）分量，并将它们合并为一张 RGB 图像。

## 参数

| 参数  | 类型         | 默认 / 范围 | 说明                                               |
| --- | ---------- | ------- | ------------------------------------------------ |
| `Y` | IMAGE · 图像 | —（连线输入） | Y（亮度）分量输入图像。如果图像通道数超过三个，则仅使用前三个通道，并将它们平均为单个通道。   |
| `U` | IMAGE · 图像 | —（连线输入） | U（蓝色投影）分量输入图像。如果图像通道数超过三个，则仅使用前三个通道，并将它们平均为单个通道。 |
| `V` | IMAGE · 图像 | —（连线输入） | V（红色投影）分量输入图像。如果图像通道数超过三个，则仅使用前三个通道，并将它们平均为单个通道。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `Y`、`U`、`V` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageYUVToRGB 端口与连线示意](/svg/ImageYUVToRGB.svg)

## 同类节点

[反转图像](/nodes/05/ImageInvert.md) · [转换图像色彩空间](/nodes/05/ImageColorSpace.md) · [图像RGB到YUV](/nodes/05/ImageRGBToYUV.md) · [SDR 转 HDR 图像](/nodes/05/ImageSDRToHDR.md) · [规格化图像](/nodes/05/NormalizeImages.md)
