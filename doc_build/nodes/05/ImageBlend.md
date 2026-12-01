> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 混合图像（ImageBlend）

<div class="node-meta"><code>ImageBlend</code><span>image/filters</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

`ImageBlend` 节点用于根据指定的混合模式和混合因子将两张图像混合在一起。它支持多种混合模式，例如正常、正片叠底、滤色、叠加、柔光和差值，可实现多样化的图像处理与合成技术。此节点通过调整两个图像层之间的视觉交互，是创建合成图像的核心工具。

## 参数

| 参数             | 类型         | 默认 / 范围                               | 说明                                           |
| -------------- | ---------- | ------------------------------------- | -------------------------------------------- |
| `image1`       | IMAGE · 图像 | —（连线输入）                               | 第一张图。                                        |
| `image2`       | IMAGE · 图像 | —（连线输入）                               | 第二张图。                                        |
| `blend_factor` | FLOAT      | 0.0 \~ 1.0，步长 0.01                    | 0 = 全 A，1 = 全 B。                             |
| `blend_mode`   | COMBO      | normal、multiply、screen、overlay …共 6 项 | normal/multiply/screen/overlay 等，等价 PS 图层模式。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image1`、`image2`、`blend_factor`（0.5） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageBlend 端口与连线示意](/svg/ImageBlend.svg)

## 同类节点

[Canny边缘检测](/nodes/05/Canny.md) · [ColorTransfer](/nodes/05/ColorTransfer.md) · [图像添加噪声](/nodes/05/ImageAddNoise.md) · [模糊图像](/nodes/05/ImageBlur.md) · [量化图像](/nodes/05/ImageQuantize.md) · [锐化图像](/nodes/05/ImageSharpen.md) · [图像形态学](/nodes/05/Morphology.md)
