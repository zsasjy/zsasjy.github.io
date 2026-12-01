> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 缩放图像（像素）（ImageScaleToTotalPixels）

<div class="node-meta"><code>ImageScaleToTotalPixels</code><span>image/upscaling</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

ImageScaleToTotalPixels 节点用于将图像调整至指定的总像素数，同时保持原始宽高比。它提供了多种放大方法，以实现所需的像素数量。

## 参数

| 参数                 | 类型         | 默认 / 范围                                    | 说明                                        |
| ------------------ | ---------- | ------------------------------------------ | ----------------------------------------- |
| `image`            | IMAGE · 图像 | —（连线输入）                                    | RGB 图像输入；尺寸不一致会被缩放或裁切。                    |
| `upscale_method`   | COMBO      | nearest-exact、bilinear、area、bicubic …共 5 项 | nearest-exact 最快、lanczos 最锐、bicubic 最均衡。  |
| `megapixels`       | FLOAT      | 0.01 \~ 16.0，步长 0.01                       | 按总像素缩放（如 1.0 = 约 1024×1024），比固定边长更适配不同比例。 |
| `resolution_steps` | INT        | 1 \~ 256                                   | —                                         |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`upscale_method`（nearest-exact、bilinear、area、bicubic …共 5 项）、`megapixels`（1.0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageScaleToTotalPixels 端口与连线示意](/svg/ImageScaleToTotalPixels.svg)

## 同类节点

[缩放图像](/nodes/05/ImageScale.md) · [缩放图像（比例）](/nodes/05/ImageScaleBy.md) · [使用模型放大图像](/nodes/05/ImageUpscaleWithModel.md) · [图像缩放到最大尺寸](/nodes/05/ImageScaleToMaxDimension.md)
