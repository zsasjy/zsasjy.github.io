> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 将图像拆分为图块列表（SplitImageToTileList）

<div class="node-meta"><code>SplitImageToTileList</code><span>image/batch</span><span>角色：图像处理</span></div>

将图像分割为图块列表节点可将单个输入图像划分为一系列较小的、重叠的矩形区域（称为图块）。它会创建这些图块的批处理列表，以便其他节点单独处理。可以指定每个图块的大小以及它们之间的重叠量。

## 参数

| 参数            | 类型         | 默认 / 范围     | 说明                      |
| ------------- | ---------- | ----------- | ----------------------- |
| `image`       | IMAGE · 图像 | —（连线输入）     | 包含所有单个图像图块的批处理列表。       |
| `tile_width`  | INT        | 64 \~ 16384 | 每个输出图块的宽度（像素），默认值：1024。 |
| `tile_height` | INT        | 64 \~ 16384 | 每个输出图块的高度（像素），默认值：1024。 |
| `overlap`     | INT        | 0 \~ 4096   | 相邻图块之间重叠的像素数，默认值：128。   |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`tile_width`（1024）、`tile_height`（1024） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SplitImageToTileList 端口与连线示意](/svg/SplitImageToTileList.svg)

## 同类节点

[组合图像批次](/nodes/05/ImageBatch.md) · [从批次获取图像](/nodes/05/ImageFromBatch.md) · [复制图像批次](/nodes/05/RepeatImageBatch.md) · [批量图像](/nodes/05/BatchImagesNode.md) · [图像去重](/nodes/05/ImageDeduplication.md) · [图像表格](/nodes/05/ImageGrid.md) · [将图块列表合并为图像](/nodes/05/ImageMergeTileList.md) · [融合图像序列](/nodes/05/MergeImageLists.md) · [重设图像批次](/nodes/05/RebatchImages.md) · [打乱图像数据集](/nodes/05/ShuffleDataset.md) · [打乱图像文本数据集](/nodes/05/ShuffleImageTextDataset.md)
