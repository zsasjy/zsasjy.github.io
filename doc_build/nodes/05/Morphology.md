> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像形态学（Morphology）

<div class="node-meta"><code>Morphology</code><span>image/filters</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

形态学节点对图像应用各种形态学运算，这些运算是一种用于处理和分析图像中形状的数学方法。该节点可执行腐蚀、膨胀、开运算、闭运算等操作，并通过可自定义的内核大小来控制效果强度。

## 参数

| 参数            | 类型         | 默认 / 范围                        | 说明                                     |
| ------------- | ---------- | ------------------------------ | -------------------------------------- |
| `image`       | IMAGE · 图像 | —（连线输入）                        | RGB 图像输入；尺寸不一致会被缩放或裁切。                 |
| `operation`   | COMBO      | erode、dilate、open、close …共 7 项 | add / subtract / and / or / xor 等布尔运算。 |
| `kernel_size` | INT        | 3 \~ 999                       | 模糊/锐化半径，必须为奇数。                         |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`operation`（erode、dilate、open、close …共 7 项）、`kernel_size`（3） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Morphology 端口与连线示意](/svg/Morphology.svg)

## 同类节点

[Canny边缘检测](/nodes/05/Canny.md) · [ColorTransfer](/nodes/05/ColorTransfer.md) · [图像添加噪声](/nodes/05/ImageAddNoise.md) · [混合图像](/nodes/05/ImageBlend.md) · [模糊图像](/nodes/05/ImageBlur.md) · [量化图像](/nodes/05/ImageQuantize.md) · [锐化图像](/nodes/05/ImageSharpen.md)
