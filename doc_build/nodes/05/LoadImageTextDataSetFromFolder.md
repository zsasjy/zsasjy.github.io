> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载图像和文本数据集（LoadImageTextDataSetFromFolder）

<div class="node-meta"><code>LoadImageTextDataSetFromFolder</code><span>image</span><span>角色：图像处理</span></div>

此节点从选定文件夹加载图像-文本描述对数据集，并以列表形式返回。它支持 PNG、JPG、JPEG 和 WEBP 图像，并且对于每张图像，它会在具有相同基本名称的 `.txt` 文件中查找描述。该节点还支持 kohya-ss/sd-scripts 文件夹结构，其中以数字开头的子文件夹名称（例如 `10_cats`）会将该子文件夹中的图像在输出中重复对应的次数。

## 参数

| 参数       | 类型    | 默认 / 范围 | 说明 |
| -------- | ----- | ------- | -- |
| `folder` | COMBO | 3d      | —  |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| images | IMAGE  | 图像 |
| texts  | STRING | 文本 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `folder`（3d） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadImageTextDataSetFromFolder 端口与连线示意](/svg/LoadImageTextDataSetFromFolder.svg)

## 同类节点

[获取图像尺寸](/nodes/05/GetImageSize.md) · [加载图像](/nodes/05/LoadImage.md) · [加载图像（作为遮罩）](/nodes/05/LoadImageMask.md) · [预览图像](/nodes/05/PreviewImage.md) · [保存图像](/nodes/05/SaveImage.md) · [AddLayer](/nodes/05/AddLayer.md) · [空图像](/nodes/05/EmptyImage.md) · [图像对比](/nodes/05/ImageCompare.md) · [创建分层图像](/nodes/05/ImageCompositor.md) · [LayersFromBoundingBoxes](/nodes/05/LayersFromBoundingBoxes.md) · [加载图像数据集](/nodes/05/LoadImageDataSetFromFolder.md) · [加载图像（来自输出）](/nodes/05/LoadImageOutput.md)
