> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 规格化图像（NormalizeImages）

<div class="node-meta"><code>NormalizeImages</code><span>image/color</span><span>角色：图像处理</span></div>

此节点通过根据指定的均值和标准差调整输入图像的像素值来归一化其颜色。每个像素减去均值，然后除以标准差，这是在其它处理之前标准化图像数据的常见步骤。

## 参数

| 参数       | 类型         | 默认 / 范围      | 说明                  |
| -------- | ---------- | ------------ | ------------------- |
| `images` | IMAGE · 图像 | —（连线输入）      | IMAGE 张量批次，可一次处理多张。 |
| `mean`   | FLOAT      | 0.0 \~ 1.0   | —                   |
| `std`    | FLOAT      | 0.001 \~ 1.0 | —                   |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`mean`（0.5）、`std`（0.5） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![NormalizeImages 端口与连线示意](/svg/NormalizeImages.svg)

## 同类节点

[反转图像](/nodes/05/ImageInvert.md) · [转换图像色彩空间](/nodes/05/ImageColorSpace.md) · [图像RGB到YUV](/nodes/05/ImageRGBToYUV.md) · [SDR 转 HDR 图像](/nodes/05/ImageSDRToHDR.md) · [图像YUV到RGB](/nodes/05/ImageYUVToRGB.md)
