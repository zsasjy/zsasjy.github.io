> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# AddLayer（AddLayer）

<div class="node-meta"><code>AddLayer</code><span>image</span><span>角色：图层组</span></div>

The Add Layer 节点将输入图像转换为图层并将其放置在画布上，可以开始新的图层堆栈，或将图层追加到现有堆栈。您可以设置图层的名称、位置、大小、旋转、不透明度、混合模式、堆叠顺序以及水平或垂直翻转。此节点标记为实验性。

## 参数

| 参数               | 类型           | 默认 / 范围                                | 说明                                           |
| ---------------- | ------------ | -------------------------------------- | -------------------------------------------- |
| `image`          | IMAGE · 图像   | —（连线输入）                                | RGB 图像输入；尺寸不一致会被缩放或裁切。                       |
| `layers`（选填）     | LAYERS       | —（连线输入）                                | 追加此图层后的图层堆栈。                                 |
| `mask`（选填）       | MASK · 遮罩    | —（连线输入）                                | 白色区域参与运算。                                    |
| `name`（选填）       | STRING       | 文本                                     | —                                            |
| `x`（选填）          | INT          | -16384 \~ 16384                        | 在画布上的初始水平位置。（默认值：0）                          |
| `y`（选填）          | INT          | -16384 \~ 16384                        | 在画布上的初始垂直位置。（默认值：0）                          |
| `opacity`（选填）    | FLOAT        | 0.0 \~ 1.0，步长 0.01                     | 0-1，作为图层叠加时的透明度。                             |
| `blend_mode`（选填） | COMBO        | normal、multiply、screen、overlay …共 26 项 | normal/multiply/screen/overlay 等，等价 PS 图层模式。 |
| `rotation`（选填）   | FLOAT        | -360.0 \~ 360.0，步长 1.0                 | 顺时针为正，单位度。                                   |
| `width`（选填）      | INT          | 0 \~ 16384                             | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`（选填）     | INT          | 0 \~ 16384                             | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `z_index`（选填）    | INT          | -1000 \~ 1000                          | —                                            |
| `flip_h`（选填）     | BOOLEAN · 布尔 | true / false                           | horizontal / vertical / xy。                  |
| `flip_v`（选填）     | BOOLEAN · 布尔 | true / false                           | horizontal / vertical / xy。                  |

## 输出

| 输出     | 类型     | 说明     |
| ------ | ------ | ------ |
| LAYERS | LAYERS | LAYERS |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：ImageCompositor / 图层输出
- **接线**：输出图层对象，接 ImageCompositor 合成或 ImageCompositor 的图层输出，做非破坏式排版。

## 使用案例

从 `image` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `ImageCompositor`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![AddLayer 端口与连线示意](/svg/AddLayer.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)
