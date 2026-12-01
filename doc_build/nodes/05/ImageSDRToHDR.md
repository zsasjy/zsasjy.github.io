> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SDR 转 HDR 图像（ImageSDRToHDR）

<div class="node-meta"><code>ImageSDRToHDR</code><span>image/color</span><span>角色：图像处理</span></div>

把 8 位 SDR 图像线性拓展为高动态范围数据，供 HDR 合成或后续色调映射使用。

## 参数

| 参数          | 类型                    | 默认 / 范围 | 说明                     |
| ----------- | --------------------- | ------- | ---------------------- |
| `image`     | IMAGE · 图像            | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |
| `algorithm` | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | —                      |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`algorithm` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageSDRToHDR 端口与连线示意](/svg/ImageSDRToHDR.svg)

## 同类节点

[反转图像](/nodes/05/ImageInvert.md) · [转换图像色彩空间](/nodes/05/ImageColorSpace.md) · [图像RGB到YUV](/nodes/05/ImageRGBToYUV.md) · [图像YUV到RGB](/nodes/05/ImageYUVToRGB.md) · [规格化图像](/nodes/05/NormalizeImages.md)
