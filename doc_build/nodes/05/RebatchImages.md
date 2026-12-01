> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 重设图像批次（RebatchImages）

<div class="node-meta"><code>RebatchImages</code><span>image/batch</span><span>角色：图像处理</span></div>

RebatchImages 节点旨在将一批图像重新组织为新的批次配置，并按指定调整批次大小。此过程对于管理和优化批量操作中的图像数据处理至关重要，可确保图像根据所需的批次大小进行分组，从而实现高效处理。

## 参数

| 参数           | 类型         | 默认 / 范围   | 说明                  |
| ------------ | ---------- | --------- | ------------------- |
| `images`     | IMAGE · 图像 | —（连线输入）   | IMAGE 张量批次，可一次处理多张。 |
| `batch_size` | INT        | 1 \~ 4096 | 一次生成的图片数量，显存占用线性增长。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`batch_size`（1） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![RebatchImages 端口与连线示意](/svg/RebatchImages.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[组合图像批次](/nodes/05/ImageBatch.md) · [从批次获取图像](/nodes/05/ImageFromBatch.md) · [复制图像批次](/nodes/05/RepeatImageBatch.md) · [批量图像](/nodes/05/BatchImagesNode.md) · [图像去重](/nodes/05/ImageDeduplication.md) · [图像表格](/nodes/05/ImageGrid.md) · [将图块列表合并为图像](/nodes/05/ImageMergeTileList.md) · [融合图像序列](/nodes/05/MergeImageLists.md) · [打乱图像数据集](/nodes/05/ShuffleDataset.md) · [打乱图像文本数据集](/nodes/05/ShuffleImageTextDataset.md) · [将图像拆分为图块列表](/nodes/05/SplitImageToTileList.md)
