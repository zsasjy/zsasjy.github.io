> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存 LoRA（SaveLoRA）

<div class="node-meta"><code>SaveLoRA</code><span>model/merging</span><span>角色：输出落盘</span></div>

SaveLoRA 节点将 LoRA（低秩适应）模型保存到文件中。它接收一个 LoRA 模型作为输入，并将其写入输出目录中的 `.safetensors` 文件。你可以指定文件名前缀以及可选的步数，步数将包含在最终文件名中。

## 参数

| 参数          | 类型         | 默认 / 范围 | 说明                                                       |
| ----------- | ---------- | ------- | -------------------------------------------------------- |
| `lora`      | LORA_MODEL | —（连线输入） | 要保存的 LoRA 模型。不要使用带有 LoRA 层的模型。                           |
| `prefix`    | STRING     | 文本      | 拼接在前面的字符串。                                               |
| `steps`（选填） | INT        | 整数      | 去噪迭代次数。SD1.5 常用 20-30，SDXL 25-35，Flux/Qwen 20-30；过高收益递减。 |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「保存 LoRA」是链路末端节点，本身不再向下游输出。从 `lora`、`prefix`（loras/ComfyUI_trained_lora） 开始填就能跑起来。典型上游是 `VAEDecode`。

## 端口与连线示意

![SaveLoRA 端口与连线示意](/svg/SaveLoRA.svg)

## 同类节点

[ClipMergeSimple](/nodes/01/CLIPMergeSimple.md) · [保存Checkpoint](/nodes/01/CheckpointSave.md) · [模型相加](/nodes/01/ModelMergeAdd.md) · [模型融合（分块）](/nodes/01/ModelMergeBlocks.md) · [模型融合（简易）](/nodes/01/ModelMergeSimple.md) · [模型相减](/nodes/01/ModelMergeSubtract.md) · [保存模型](/nodes/01/ModelSave.md) · [保存VAE](/nodes/01/VAESave.md) · [CLIP相加](/nodes/01/CLIPMergeAdd.md) · [CLIP相减](/nodes/01/CLIPMergeSubtract.md) · [ClipSave](/nodes/01/CLIPSave.md) · [保存Checkpoint（仅图像）](/nodes/01/ImageOnlyCheckpointSave.md)
