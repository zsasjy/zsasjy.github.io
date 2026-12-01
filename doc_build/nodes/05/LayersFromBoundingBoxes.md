> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LayersFromBoundingBoxes（LayersFromBoundingBoxes）

<div class="node-meta"><code>LayersFromBoundingBoxes</code><span>image</span><span>角色：图层组</span></div>

此节点将图像批次及其边界框转换为图层堆栈，为每一帧创建一个图层，并根据匹配的框放置每个图层。当某个节点以批次形式输出图层时，请使用此节点，因为批次仅为所有帧携带单一的放置信息，否则各个位置信息将会丢失。

## 参数

| 参数                    | 类型                        | 默认 / 范围      | 说明                                                                                                                                                                                                                                                                         |
| --------------------- | ------------------------- | ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `image`               | IMAGE · 图像                | —（连线输入）      | 图像批次；每一帧成为一个图层。                                                                                                                                                                                                                                                            |
| `bboxes`              | BOUNDING_BOX,ARRAY,STRING | —（连线输入）      | 放置框，与图像批次按索引对齐。接受边界框 (x, y, width, height)、归一化元素（带有 "bbox"——这些元素需要 `canvas_width`/`canvas_height` 才能解析为像素），或其中任意一种的 JSON 字符串。没有匹配框的帧将放置在原点。框的 width/height 会缩放图层以匹配该框。当存在 `metadata.name`（或 `desc`）和 `metadata.z_index` 时，会使用它们；`metadata.content_rect`（帧相对坐标）会将帧裁剪到其实际内容。 |
| `mask`（选填）            | MASK · 遮罩                 | —（连线输入）      | 逐帧透明度，与图像批次按索引对齐（1 = 透明，LoadImage 约定）。                                                                                                                                                                                                                                     |
| `layers`（选填）          | LAYERS                    | —（连线输入）      | 图层堆栈，可直接用于 Create Layered Image。                                                                                                                                                                                                                                           |
| `crop_to_content`（选填） | BOOLEAN · 布尔              | true / false | 当存在 `metadata.content_rect` 时，将每一帧裁剪到该矩形，并将内容放置在框的位置加上矩形偏移处。对于帧带有填充的批次，请保持开启——它只将实际内容保留在真实位置。（默认：true）                                                                                                                                                                     |
| `canvas_width`（选填）    | INT                       | 0 \~ 16384   | 文档画布宽度。0 表示从已放置的图层派生。（默认：0）                                                                                                                                                                                                                                                |
| `canvas_height`（选填）   | INT                       | 0 \~ 16384   | 文档画布高度。0 表示从已放置的图层派生。（默认：0）                                                                                                                                                                                                                                                |

## 输出

| 输出     | 类型     | 说明     |
| ------ | ------ | ------ |
| LAYERS | LAYERS | LAYERS |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：ImageCompositor / 图层输出
- **接线**：输出图层对象，接 ImageCompositor 合成或 ImageCompositor 的图层输出，做非破坏式排版。

## 使用案例

从 `image`、`bboxes` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `ImageCompositor`。注意：遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 端口与连线示意

![LayersFromBoundingBoxes 端口与连线示意](/svg/LayersFromBoundingBoxes.svg)

## 实战提示

- 遮罩白色为生效区、黑色为忽略区；边缘务必羽化 8-32px 避免硬边。

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)
