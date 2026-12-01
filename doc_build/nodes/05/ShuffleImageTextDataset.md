> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 打乱图像文本数据集（ShuffleImageTextDataset）

<div class="node-meta"><code>ShuffleImageTextDataset</code><span>image/batch</span><span>角色：图像处理</span></div>

此节点将图像列表和文本列表一起打乱，保持它们的配对关系不变。它使用随机种子来确定打乱顺序，确保相同的输入列表在重复使用相同种子时以相同方式打乱。

## 参数

| 参数       | 类型         | 默认 / 范围 | 说明                                      |
| -------- | ---------- | ------- | --------------------------------------- |
| `images` | IMAGE · 图像 | —（连线输入） | IMAGE 张量批次，可一次处理多张。                     |
| `texts`  | STRING     | 文本      | —                                       |
| `seed`   | INT        | ≥ 0     | 决定初始噪声。同种子 + 同参数可完全复现；换种子换构图。上限 2^64-1。 |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| images | IMAGE  | 图像 |
| texts  | STRING | 文本 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`texts`（文本）、`seed`（0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 端口与连线示意

![ShuffleImageTextDataset 端口与连线示意](/svg/ShuffleImageTextDataset.svg)

## 实战提示

- 种子决定可复现性：固定种子便于调参，批量出图时把「生成后控制」设为 randomize。

## 同类节点

[组合图像批次](/nodes/05/ImageBatch.md) · [从批次获取图像](/nodes/05/ImageFromBatch.md) · [复制图像批次](/nodes/05/RepeatImageBatch.md) · [批量图像](/nodes/05/BatchImagesNode.md) · [图像去重](/nodes/05/ImageDeduplication.md) · [图像表格](/nodes/05/ImageGrid.md) · [将图块列表合并为图像](/nodes/05/ImageMergeTileList.md) · [融合图像序列](/nodes/05/MergeImageLists.md) · [重设图像批次](/nodes/05/RebatchImages.md) · [打乱图像数据集](/nodes/05/ShuffleDataset.md) · [将图像拆分为图块列表](/nodes/05/SplitImageToTileList.md)
