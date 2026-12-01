> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 获取图像尺寸（GetImageSize）

<div class="node-meta"><code>GetImageSize</code><span>image</span><span>角色：数值读取</span><span class="star">★ 常用节点</span></div>

GetImageSize 节点读取输入图像，并返回其宽度、高度和批次大小。该节点还会直接在节点界面上显示这些测量值。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明                     |
| ------- | ---------- | ------- | ---------------------- |
| `image` | IMAGE · 图像 | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出         | 类型  | 说明 |
| ---------- | --- | -- |
| width      | INT | 整数 |
| height     | INT | 整数 |
| batch_size | INT | 整数 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `image` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `任何 INT 参数口`。输出类型是 INT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![GetImageSize 端口与连线示意](/svg/GetImageSize.svg)

## 同类节点

[加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md) · [加载图像和文本数据集](/nodes/05/LoadImageTextDataSetFromFolder.md)
