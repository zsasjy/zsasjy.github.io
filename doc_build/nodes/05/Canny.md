> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Canny边缘检测（Canny）

<div class="node-meta"><code>Canny</code><span>image/filters</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

从照片中提取所有边缘线，就像用笔勾勒照片一样，描绘出物体的轮廓和细节边界。 想象你是一位艺术家，需要用笔勾勒一张照片。Canny 节点就像一个智能助手，帮助你决定在哪里画线（边缘），以及在哪里不画。 这个过程就像一次筛选工作： - **高阈值**是“必须画线的标准”：只有非常明显、清晰的轮廓线才会被绘制，例如人物面部轮廓和建筑框架 - **低阈值**是“绝对不画线的标准”：过于微弱的边缘会被忽略，以避免绘制噪点和无意义的线条 - **中间区域**：介于两个标准之间的边缘，如果连接到“必须画线”的边缘，就会一起被绘制；如果孤立存在，则不会被绘制 最终输出是一张黑白图像，其中白色部分是被检测到的边缘线，黑色部分是没有边缘的区域。

## 参数

| 参数               | 类型         | 默认 / 范围              | 说明                            |
| ---------------- | ---------- | -------------------- | ----------------------------- |
| `image`          | IMAGE · 图像 | —（连线输入）              | 黑白边缘图像，白线是检测到的边缘，黑色区域是没有边缘的部分 |
| `low_threshold`  | FLOAT      | 0.01 \~ 0.99，步长 0.01 | —                             |
| `high_threshold` | FLOAT      | 0.01 \~ 0.99，步长 0.01 | —                             |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`low_threshold`（0.4）、`high_threshold`（0.8） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Canny 端口与连线示意](/svg/Canny.svg)

## 同类节点

[ColorTransfer](/nodes/05/ColorTransfer.md) · [图像添加噪声](/nodes/05/ImageAddNoise.md) · [混合图像](/nodes/05/ImageBlend.md) · [模糊图像](/nodes/05/ImageBlur.md) · [量化图像](/nodes/05/ImageQuantize.md) · [锐化图像](/nodes/05/ImageSharpen.md) · [图像形态学](/nodes/05/Morphology.md)
