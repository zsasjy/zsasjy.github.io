> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 模糊图像（ImageBlur）

<div class="node-meta"><code>ImageBlur</code><span>image/filters</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

`ImageBlur` 节点对图像应用高斯模糊，可柔化边缘、减少细节和噪点。通过参数可控制模糊的强度和扩散范围。

## 参数

| 参数            | 类型         | 默认 / 范围            | 说明                     |
| ------------- | ---------- | ------------------ | ---------------------- |
| `image`       | IMAGE · 图像 | —（连线输入）            | RGB 图像输入；尺寸不一致会被缩放或裁切。 |
| `blur_radius` | INT        | 1 \~ 31            | —                      |
| `sigma`       | FLOAT      | 0.1 \~ 10.0，步长 0.1 | 高斯模糊的扩散范围，越大越糊。        |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`blur_radius`（1）、`sigma`（1.0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageBlur 端口与连线示意](/svg/ImageBlur.svg)

## 同类节点

[Canny边缘检测](/nodes/05/Canny.md) · [ColorTransfer](/nodes/05/ColorTransfer.md) · [图像添加噪声](/nodes/05/ImageAddNoise.md) · [混合图像](/nodes/05/ImageBlend.md) · [量化图像](/nodes/05/ImageQuantize.md) · [锐化图像](/nodes/05/ImageSharpen.md) · [图像形态学](/nodes/05/Morphology.md)
