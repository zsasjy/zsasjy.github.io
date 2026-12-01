> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 转换图像色彩空间（ImageColorSpace）

<div class="node-meta"><code>ImageColorSpace</code><span>image/color</span><span>角色：图像处理</span></div>

ImageColorSpace 节点可在 sRGB（Rec.709）、线性 Rec.709、HDR（Rec.2020 HLG）、HDR PQ（Rec.2020 PQ）、HDR LogC3 和 HDR ACEScct 色彩空间之间转换图像。LogC3 使用 EI 800 曲线、Rec.709 原色，并将码值钳制在 \[0, 1]；ACEScct 使用 AP1 原色和 D60 白点，并通过 Bradford 变换适应到 D65。当转换为 SDR 输出，或从 HDR PQ 转换为 HDR 时，它会在整个批次上对超出范围的亮度进行色调映射，并压缩超出色域的颜色；线性和 ACEScct 输出，以及线性到 HDR 的转换，会保留扩展值。HLG 和 PQ 输出会裁剪负通道。转换以 float32 计算，任何 alpha 通道都原样传递。

- - 线性 1.0 使用与 sRGB 相同的 203 尼特参考白；HLG 使用 1000 尼特参考显示。
- - 线性和 ACEScct 输出会保留扩展值；线性到 HDR 的转换会保留高光而不进行色调映射。
- - SDR 输出和 PQ 到 HLG 的转换会在整个批次上对超出范围的亮度进行色调映射（共享一个白点，因此曝光不会逐帧变化），并压缩超出色域的颜色。HLG 和 PQ 输出会裁剪负通道。
- - 转换以 float32 计算，并返回中间设备和 dtype。

## 参数

| 参数            | 类型         | 默认 / 范围                       | 说明                                                                                                  |
| ------------- | ---------- | ----------------------------- | --------------------------------------------------------------------------------------------------- |
| `image`       | IMAGE · 图像 | —（连线输入）                       | 转换后的图像，位于指定的目标色彩空间中。                                                                                |
| `source`      | COMBO      | sRGB、HDR、HDR PQ、linear …共 6 项 | 输入像素的色彩空间。默认值："sRGB"。                                                                               |
| `destination` | COMBO      | sRGB、HDR、HDR PQ、linear …共 6 项 | 输出像素的色彩空间。将保存节点设置为相同的色彩空间。在保存 EXR 之前将 LogC3 或 ACEScct 转换为线性，或在保存视频之前转换为 sRGB/HDR/HDR PQ。默认值："sRGB"。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`source`（sRGB）、`destination`（sRGB） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageColorSpace 端口与连线示意](/svg/ImageColorSpace.svg)

## 同类节点

[反转图像](/nodes/05/ImageInvert.md) · [图像RGB到YUV](/nodes/05/ImageRGBToYUV.md) · [SDR 转 HDR 图像](/nodes/05/ImageSDRToHDR.md) · [图像YUV到RGB](/nodes/05/ImageYUVToRGB.md) · [规格化图像](/nodes/05/NormalizeImages.md)
