> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 反转图像（ImageInvert）

<div class="node-meta"><code>ImageInvert</code><span>image/color</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

`ImageInvert` 节点用于反转图像的颜色，将每个像素的颜色值转换为其在色轮上的互补色。此操作适用于创建负片图像或需要颜色反转的视觉效果。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明                     |
| ------- | ---------- | ------- | ---------------------- |
| `image` | IMAGE · 图像 | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 图像 | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageInvert 端口与连线示意](/svg/ImageInvert.svg)

## 同类节点

[转换图像色彩空间](/nodes/05/ImageColorSpace.md) · [图像RGB到YUV](/nodes/05/ImageRGBToYUV.md) · [SDR 转 HDR 图像](/nodes/05/ImageSDRToHDR.md) · [图像YUV到RGB](/nodes/05/ImageYUVToRGB.md) · [规格化图像](/nodes/05/NormalizeImages.md)
