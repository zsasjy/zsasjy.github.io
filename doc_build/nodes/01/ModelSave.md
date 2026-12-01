> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存模型（ModelSave）

<div class="node-meta"><code>ModelSave</code><span>model/merging</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

The ModelSave 节点将 MODEL 保存到计算机存储中，作为 `.safetensors` checkpoint 文件。它会使用你提供的文件名前缀，将文件写入 ComfyUI 的输出目录，并在可用时将工作流提示信息和模型元数据嵌入到保存的文件中。

## 参数

| 参数                | 类型           | 默认 / 范围 | 说明                                                       |
| ----------------- | ------------ | ------- | -------------------------------------------------------- |
| `model`           | MODEL · 扩散模型 | —（连线输入） | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `filename_prefix` | STRING       | 文本      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。                          |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「保存模型」是链路末端节点，本身不再向下游输出。从 `model`、`filename_prefix`（diffusion_models/ComfyUI） 开始填就能跑起来。典型上游是 `CheckpointLoaderSimple`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![ModelSave 端口与连线示意](/svg/ModelSave.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[ClipMergeSimple](/nodes/01/CLIPMergeSimple.md) · [保存Checkpoint](/nodes/01/CheckpointSave.md) · [模型相加](/nodes/01/ModelMergeAdd.md) · [模型融合（分块）](/nodes/01/ModelMergeBlocks.md) · [模型融合（简易）](/nodes/01/ModelMergeSimple.md) · [模型相减](/nodes/01/ModelMergeSubtract.md) · [保存VAE](/nodes/01/VAESave.md) · [CLIP相加](/nodes/01/CLIPMergeAdd.md) · [CLIP相减](/nodes/01/CLIPMergeSubtract.md) · [ClipSave](/nodes/01/CLIPSave.md) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave.md) · [保存 LoRA](/nodes/01/SaveLoRA.md)
