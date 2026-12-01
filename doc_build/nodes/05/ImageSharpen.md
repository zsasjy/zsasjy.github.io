> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 锐化图像（ImageSharpen）

<div class="node-meta"><code>ImageSharpen</code><span>image/filters</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

ImageSharpen 节点通过突出图像的边缘和细节来增强其清晰度。它对图像应用锐化滤镜，可调节强度和半径，从而使图像看起来更清晰、更鲜明。

## 参数

| 参数               | 类型         | 默认 / 范围             | 说明                                                |
| ---------------- | ---------- | ------------------- | ------------------------------------------------- |
| `image`          | IMAGE · 图像 | —（连线输入）             | RGB 图像输入；尺寸不一致会被缩放或裁切。                            |
| `sharpen_radius` | INT        | 1 \~ 31             | —                                                 |
| `sigma`          | FLOAT      | 0.1 \~ 10.0，步长 0.01 | 控制锐化效果的扩散程度。sigma 值越高，边缘过渡越平滑；sigma 值越低，锐化效果越局部化。 |
| `alpha`          | FLOAT      | 0.0 \~ 5.0，步长 0.01  | 调整锐化效果的强度。alpha 值越高，锐化效果越强。                       |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`sharpen_radius`（1）、`sigma`（1.0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageSharpen 端口与连线示意](/svg/ImageSharpen.svg)

## 同类节点

[Canny边缘检测](/nodes/05/Canny.md) · [ColorTransfer](/nodes/05/ColorTransfer.md) · [图像添加噪声](/nodes/05/ImageAddNoise.md) · [混合图像](/nodes/05/ImageBlend.md) · [模糊图像](/nodes/05/ImageBlur.md) · [量化图像](/nodes/05/ImageQuantize.md) · [图像形态学](/nodes/05/Morphology.md)
