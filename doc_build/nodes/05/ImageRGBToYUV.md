> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像RGB到YUV（ImageRGBToYUV）

<div class="node-meta"><code>ImageRGBToYUV</code><span>image/color</span><span>角色：图像处理</span></div>

ImageRGBToYUV 节点使用 RGB 到 YCbCr 的颜色转换，将 RGB 图像转换为 YUV 风格的色彩分量。它将结果拆分为三张独立的图像——Y（亮度）、U（蓝色差色度）和 V（红色差色度）——并以与输入相同的宽度和高度返回每个分量。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明                     |
| ------- | ---------- | ------- | ---------------------- |
| `image` | IMAGE · 图像 | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| Y  | IMAGE | 图像 |
| U  | IMAGE | 图像 |
| V  | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageRGBToYUV 端口与连线示意](/svg/ImageRGBToYUV.svg)

## 同类节点

[反转图像](/nodes/05/ImageInvert.md) · [转换图像色彩空间](/nodes/05/ImageColorSpace.md) · [SDR 转 HDR 图像](/nodes/05/ImageSDRToHDR.md) · [图像YUV到RGB](/nodes/05/ImageYUVToRGB.md) · [规格化图像](/nodes/05/NormalizeImages.md)
