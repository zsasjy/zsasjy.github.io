> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 融合图像序列（MergeImageLists）

<div class="node-meta"><code>MergeImageLists</code><span>image/batch</span><span>角色：图像处理</span></div>

合并图像列表节点将多个独立的图像列表合并为一个连续的列表。其工作原理是获取每个已连接输入中的所有图像，并按照接收顺序将它们依次拼接在一起。这对于整理或批量处理来自不同来源的图像以进行后续处理非常有用。

## 参数

| 参数       | 类型         | 默认 / 范围 | 说明                  |
| -------- | ---------- | ------- | ------------------- |
| `images` | IMAGE · 图像 | —（连线输入） | IMAGE 张量批次，可一次处理多张。 |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MergeImageLists 端口与连线示意](/svg/MergeImageLists.svg)

## 同类节点

[组合图像批次](/nodes/05/ImageBatch.md) · [从批次获取图像](/nodes/05/ImageFromBatch.md) · [复制图像批次](/nodes/05/RepeatImageBatch.md) · [批量图像](/nodes/05/BatchImagesNode.md) · [图像去重](/nodes/05/ImageDeduplication.md) · [图像表格](/nodes/05/ImageGrid.md) · [将图块列表合并为图像](/nodes/05/ImageMergeTileList.md) · [重设图像批次](/nodes/05/RebatchImages.md) · [打乱图像数据集](/nodes/05/ShuffleDataset.md) · [打乱图像文本数据集](/nodes/05/ShuffleImageTextDataset.md) · [将图像拆分为图块列表](/nodes/05/SplitImageToTileList.md)
