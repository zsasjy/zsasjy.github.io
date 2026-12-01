> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存VAE（VAESave）

<div class="node-meta"><code>VAESave</code><span>model/merging</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

VAESave 节点用于将 VAE 模型及其元数据（包括提示词和额外的 PNG 信息）保存到指定的输出目录。它封装了将模型状态和相关关联信息序列化到文件中的功能，便于保存和共享训练好的模型。

## 参数

| 参数                | 类型         | 默认 / 范围 | 说明                                       |
| ----------------- | ---------- | ------- | ---------------------------------------- |
| `vae`             | VAE · 自编码器 | —（连线输入） | 要保存的 VAE 模型。此参数至关重要，因为它代表需要序列化和存储其状态的模型。 |
| `filename_prefix` | STRING     | 文本      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。          |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：VAELoader / CheckpointLoaderSimple
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「保存VAE」是链路末端节点，本身不再向下游输出。从 `vae`、`filename_prefix`（vae/ComfyUI_vae） 开始填就能跑起来。典型上游是 `VAELoader`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![VAESave 端口与连线示意](/svg/VAESave.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[ClipMergeSimple](/nodes/01/CLIPMergeSimple.md) · [保存Checkpoint](/nodes/01/CheckpointSave.md) · [模型相加](/nodes/01/ModelMergeAdd.md) · [模型融合（分块）](/nodes/01/ModelMergeBlocks.md) · [模型融合（简易）](/nodes/01/ModelMergeSimple.md) · [模型相减](/nodes/01/ModelMergeSubtract.md) · [保存模型](/nodes/01/ModelSave.md) · [CLIP相加](/nodes/01/CLIPMergeAdd.md) · [CLIP相减](/nodes/01/CLIPMergeSubtract.md) · [ClipSave](/nodes/01/CLIPSave.md) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave.md) · [保存 LoRA](/nodes/01/SaveLoRA.md)
