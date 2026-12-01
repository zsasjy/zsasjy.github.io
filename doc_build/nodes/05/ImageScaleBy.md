> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 缩放图像（比例）（ImageScaleBy）

<div class="node-meta"><code>ImageScaleBy</code><span>image/upscaling</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

ImageScaleBy 节点旨在通过指定的缩放因子，使用多种插值方法对图像进行放大。它能够灵活调整图像尺寸，满足不同的放大需求。

## 参数

| 参数               | 类型         | 默认 / 范围                                    | 说明                                       |
| ---------------- | ---------- | ------------------------------------------ | ---------------------------------------- |
| `image`          | IMAGE · 图像 | —（连线输入）                                    | RGB 图像输入；尺寸不一致会被缩放或裁切。                   |
| `upscale_method` | COMBO      | nearest-exact、bilinear、area、bicubic …共 5 项 | nearest-exact 最快、lanczos 最锐、bicubic 最均衡。 |
| `scale_by`       | FLOAT      | 0.01 \~ 8.0，步长 0.01                        | 整体缩放比例。                                  |

## 输出

| 输出 | 类型    | 说明 |
| -- | ----- | -- |
| 图像 | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`upscale_method`（nearest-exact、bilinear、area、bicubic …共 5 项）、`scale_by`（1.0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageScaleBy 端口与连线示意](/svg/ImageScaleBy.svg)

## 同类节点

[缩放图像](/nodes/05/ImageScale.md) · [缩放图像（像素）](/nodes/05/ImageScaleToTotalPixels.md) · [使用模型放大图像](/nodes/05/ImageUpscaleWithModel.md) · [图像缩放到最大尺寸](/nodes/05/ImageScaleToMaxDimension.md)
