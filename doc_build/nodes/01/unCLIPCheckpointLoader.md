> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# unCLIPCheckpoint加载器（unCLIPCheckpointLoader）

<div class="node-meta"><code>unCLIPCheckpointLoader</code><span>model/loaders</span><span>角色：模型加载</span></div>

此节点将检测位于 `ComfyUI/models/checkpoints` 文件夹中的模型，同时也会读取 extra_model_paths.yaml 文件中配置的其他路径中的模型。有时，您可能需要**刷新 ComfyUI 界面**，以便它从相应文件夹中读取模型文件。 unCLIPCheckpointLoader 节点专为加载 unCLIP 模型量身定制的检查点而设计。它便于从指定检查点检索和初始化模型、CLIP 视觉模块以及 VAE，从而简化后续操作或分析的设置流程。

## 参数

| 参数          | 类型    | 默认 / 范围      | 说明                                          |
| ----------- | ----- | ------------ | ------------------------------------------- |
| `ckpt_name` | COMBO | 文件/选项（运行时列出） | 整合包（UNet+CLIP+VAE）文件名，放 models/checkpoints。 |

## 输出

| 输出    | 类型          | 说明    |
| ----- | ----------- | ----- |
| 扩散模型  | MODEL       | 扩散模型  |
| 文本编码器 | CLIP        | 文本编码器 |
| 自编码器  | VAE         | 自编码器  |
| 视觉编码器 | CLIP_VISION | 视觉编码器 |

## 怎么接

- **上游**：—
- **下游**：KSampler / 下一个补丁节点
- **接线**：输出 `MODEL` 接 KSampler 的 `model`（中间可插入 LoRA / 补丁节点）；模型家族必须与后面用的 CLIP、VAE、ControlNet 一致。

## 使用案例

属于「模型加载」类节点，向下游提供可采样的模型对象。从 `ckpt_name`（文件/选项（运行时列出）） 开始填就能跑起来。输出通常接 `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![unCLIPCheckpointLoader 端口与连线示意](/svg/unCLIPCheckpointLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
