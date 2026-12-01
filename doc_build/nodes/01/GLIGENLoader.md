> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# GLIGEN加载器（GLIGENLoader）

<div class="node-meta"><code>GLIGENLoader</code><span>model/loaders</span><span>角色：功能节点</span></div>

此节点将检测位于 `ComfyUI/models/gligen` 文件夹中的模型，同时也会读取 extra_model_paths.yaml 文件中配置的其他路径中的模型。有时，您可能需要**刷新 ComfyUI 界面**，以便它能够从相应文件夹中读取模型文件。 `GLIGENLoader` 节点专为加载 GLIGEN 模型而设计，这些模型是专门的生成式模型。它简化了从指定路径检索和初始化这些模型的过程，使其可用于后续的生成任务。

## 参数

| 参数            | 类型    | 默认 / 范围      | 说明 |
| ------------- | ----- | ------------ | -- |
| `gligen_name` | COMBO | 文件/选项（运行时列出） | —  |

## 输出

| 输出     | 类型     | 说明     |
| ------ | ------ | ------ |
| GLIGEN | GLIGEN | GLIGEN |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `GLIGEN` 供下游使用。

## 使用案例

从 `gligen_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 GLIGEN，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![GLIGENLoader 端口与连线示意](/svg/GLIGENLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
