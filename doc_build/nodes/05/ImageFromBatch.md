> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 从批次获取图像（ImageFromBatch）

<div class="node-meta"><code>ImageFromBatch</code><span>image/batch</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

`ImageFromBatch` 节点用于根据指定的索引和长度从批次中提取特定图像片段。它允许对批次图像进行更精细的控制，从而能够对较大批次中的单个或子集图像执行操作。

## 参数

| 参数            | 类型         | 默认 / 范围         | 说明                            |
| ------------- | ---------- | --------------- | ----------------------------- |
| `image`       | IMAGE · 图像 | —（连线输入）         | RGB 图像输入；尺寸不一致会被缩放或裁切。        |
| `batch_index` | INT        | -16384 \~ 16384 | —                             |
| `length`      | INT        | 1 \~ 4096       | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `image`、`batch_index`（0）、`length`（1） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ImageFromBatch 端口与连线示意](/svg/ImageFromBatch.svg)

## 同类节点

[组合图像批次](/nodes/05/ImageBatch.md) · [复制图像批次](/nodes/05/RepeatImageBatch.md) · [批量图像](/nodes/05/BatchImagesNode.md) · [图像去重](/nodes/05/ImageDeduplication.md) · [图像表格](/nodes/05/ImageGrid.md) · [将图块列表合并为图像](/nodes/05/ImageMergeTileList.md) · [融合图像序列](/nodes/05/MergeImageLists.md) · [重设图像批次](/nodes/05/RebatchImages.md) · [打乱图像数据集](/nodes/05/ShuffleDataset.md) · [打乱图像文本数据集](/nodes/05/ShuffleImageTextDataset.md) · [将图像拆分为图块列表](/nodes/05/SplitImageToTileList.md)
