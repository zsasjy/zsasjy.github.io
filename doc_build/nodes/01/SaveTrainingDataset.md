> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存训练数据集（SaveTrainingDataset）

<div class="node-meta"><code>SaveTrainingDataset</code><span>model/training</span><span>角色：输出落盘</span></div>

此节点将编码后的训练数据集保存到磁盘，以便在训练期间高效加载。它接收图像 latent 及其匹配的文本条件，将其分割成称为分片的较小文件，并将它们存储在 datasets 目录内的一个文件夹中。它还会写入一个描述该数据集的元数据文件。

## 参数

| 参数             | 类型                | 默认 / 范围     | 说明                      |
| -------------- | ----------------- | ----------- | ----------------------- |
| `latents`      | LATENT · 潜空间      | —（连线输入）     | —                       |
| `conditioning` | CONDITIONING · 条件 | —（连线输入）     | 文本/图像编码后的条件张量。          |
| `folder_name`  | STRING            | 文本          | —                       |
| `shard_size`   | INT               | 1 \~ 100000 | 每个分片文件中的样本数量。（默认值：1000） |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：EmptyLatentImage / VAEEncode / KSampler
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「保存训练数据集」是链路末端节点，本身不再向下游输出。从 `latents`、`conditioning`、`folder_name`（training_dataset） 开始填就能跑起来。典型上游是 `EmptyLatentImage`。

## 端口与连线示意

![SaveTrainingDataset 端口与连线示意](/svg/SaveTrainingDataset.svg)

## 同类节点

[加载训练数据集](/nodes/01/LoadTrainingDataset.md) · [绘制损失图](/nodes/01/LossGraphNode.md) · [制作训练数据集](/nodes/01/MakeTrainingDataset.md) · [分辨率 Bucket](/nodes/01/ResolutionBucket.md) · [训练 LoRA](/nodes/01/TrainLoraNode.md)
