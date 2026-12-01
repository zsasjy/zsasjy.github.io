> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 绘制损失图（LossGraphNode）

<div class="node-meta"><code>LossGraphNode</code><span>model/training</span><span>角色：输出落盘</span></div>

LossGraphNode 创建训练损失值随训练步数变化的折线图，并将其显示为预览图像。它从训练节点读取损失值，将其绘制到带有轴标签以及最小/最大损失值的图表上，并在 UI 中返回该图表作为图像预览。此节点被标记为实验性节点，并且是一个输出节点。

## 参数

| 参数                | 类型       | 默认 / 范围 | 说明                              |
| ----------------- | -------- | ------- | ------------------------------- |
| `loss`            | LOSS_MAP | —（连线输入） | —                               |
| `filename_prefix` | STRING   | 文本      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「绘制损失图」是链路末端节点，本身不再向下游输出。从 `loss`、`filename_prefix`（loss_graph） 开始填就能跑起来。典型上游是 `VAEDecode`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![LossGraphNode 端口与连线示意](/svg/LossGraphNode.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[加载训练数据集](/nodes/01/LoadTrainingDataset.md) · [制作训练数据集](/nodes/01/MakeTrainingDataset.md) · [分辨率 Bucket](/nodes/01/ResolutionBucket.md) · [保存训练数据集](/nodes/01/SaveTrainingDataset.md) · [训练 LoRA](/nodes/01/TrainLoraNode.md)
