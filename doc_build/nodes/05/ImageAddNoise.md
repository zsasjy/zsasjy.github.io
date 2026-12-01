> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像添加噪声（ImageAddNoise）

<div class="node-meta"><code>ImageAddNoise</code><span>image/filters</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

ImageAddNoise 节点会向输入图像添加随机噪声。它使用指定的随机种子来生成一致的噪声图案，并允许控制噪声效果的强度。生成的图像保持与输入相同的尺寸，但会增加视觉纹理。

## 参数

| 参数         | 类型         | 默认 / 范围            | 说明                                      |
| ---------- | ---------- | ------------------ | --------------------------------------- |
| `image`    | IMAGE · 图像 | —（连线输入）            | 应用了添加噪声后的输出图像                           |
| `seed`     | INT        | ≥ 0                | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。 |
| `strength` | FLOAT      | 0.0 \~ 1.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。             |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`seed`（0）、`strength`（0.5） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![ImageAddNoise 端口与连线示意](/svg/ImageAddNoise.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[Canny边缘检测](/nodes/05/Canny.md) · [ColorTransfer](/nodes/05/ColorTransfer.md) · [混合图像](/nodes/05/ImageBlend.md) · [模糊图像](/nodes/05/ImageBlur.md) · [量化图像](/nodes/05/ImageQuantize.md) · [锐化图像](/nodes/05/ImageSharpen.md) · [图像形态学](/nodes/05/Morphology.md)
