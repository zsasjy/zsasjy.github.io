> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 将图块列表合并为图像（ImageMergeTileList）

<div class="node-meta"><code>ImageMergeTileList</code><span>image/batch</span><span>角色：图像处理</span></div>

此节点接收一个图像瓦片列表，并将其合并回一张更大的完整图像。它旨在重建之前被分割成重叠瓦片网格的图像，通过加权混合技术实现无缝的最终效果。

## 参数

| 参数             | 类型         | 默认 / 范围     | 说明                                          |
| -------------- | ---------- | ----------- | ------------------------------------------- |
| `image_list`   | IMAGE · 图像 | —（连线输入）     | 待合并的图像瓦片列表。列表中的第一个瓦片用于确定整个处理过程的瓦片尺寸和数据类型。   |
| `final_width`  | INT        | 64 \~ 32768 | 最终合并图像的宽度（像素），默认值：1024。                     |
| `final_height` | INT        | 64 \~ 32768 | 最终合并图像的高度（像素），默认值：1024。                     |
| `overlap`      | INT        | 0 \~ 4096   | 相邻瓦片之间的重叠像素量。值大于 0 可在瓦片接缝处实现平滑混合效果，默认值：128。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image_list`、`final_width`（1024）、`final_height`（1024） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageMergeTileList 端口与连线示意](/svg/ImageMergeTileList.svg)

## 同类节点

[组合图像批次](/nodes/05/ImageBatch.md) · [从批次获取图像](/nodes/05/ImageFromBatch.md) · [复制图像批次](/nodes/05/RepeatImageBatch.md) · [批量图像](/nodes/05/BatchImagesNode.md) · [图像去重](/nodes/05/ImageDeduplication.md) · [图像表格](/nodes/05/ImageGrid.md) · [融合图像序列](/nodes/05/MergeImageLists.md) · [重设图像批次](/nodes/05/RebatchImages.md) · [打乱图像数据集](/nodes/05/ShuffleDataset.md) · [打乱图像文本数据集](/nodes/05/ShuffleImageTextDataset.md) · [将图像拆分为图块列表](/nodes/05/SplitImageToTileList.md)
