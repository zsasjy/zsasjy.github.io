> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ColorTransfer（ColorTransfer）

<div class="node-meta"><code>ColorTransfer</code><span>image/filters</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

ColorTransfer 节点用于调整目标图像的调色板，使其与参考图像的颜色相匹配。它采用不同的数学算法，分析并将参考图像的色彩特征（如亮度、对比度和色调分布）迁移至目标图像。此功能有助于在多张图像之间实现视觉一致性，或应用特定的色彩分级效果。

## 参数

| 参数             | 类型                    | 默认 / 范围                        | 说明                                              |
| -------------- | --------------------- | ------------------------------ | ----------------------------------------------- |
| `image_target` | IMAGE · 图像            | —（连线输入）                        | 需要应用色彩变换的图像。                                    |
| `image_ref`    | IMAGE · 图像            | —（连线输入）                        | 用于匹配颜色的参考图像。                                    |
| `method`       | COMBO                 | reinhard_lab、mkl_lab、histogram | 使用的色彩迁移算法。                                      |
| `source_stats` | COMFY_DYNAMICCOMBO_V3 | —（连线输入）                        | 确定如何从源（目标）图像计算色彩统计信息。                           |
| `strength`     | FLOAT                 | 0.0 \~ 10.0，步长 0.01            | 色彩迁移效果的强度。值为 1.0 时应用完整变换，值为 0.0 时返回原始图像。默认值：1.0 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| image | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image_target`、`image_ref`、`method`（reinhard_lab、mkl_lab、histogram） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ColorTransfer 端口与连线示意](/svg/ColorTransfer.svg)

## 同类节点

[Canny边缘检测](/nodes/05/Canny.md) · [图像添加噪声](/nodes/05/ImageAddNoise.md) · [混合图像](/nodes/05/ImageBlend.md) · [模糊图像](/nodes/05/ImageBlur.md) · [量化图像](/nodes/05/ImageQuantize.md) · [锐化图像](/nodes/05/ImageSharpen.md) · [图像形态学](/nodes/05/Morphology.md)
