> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载模型补丁（ModelPatchLoader）

<div class="node-meta"><code>ModelPatchLoader</code><span>model/loaders</span><span>角色：功能节点</span></div>

ModelPatchLoader 节点会从 `model_patches` 文件夹中加载模型补丁文件，并准备好供工作流使用。它会自动检测文件中包含的补丁类型，构建匹配的架构，加载保存的权重，并将所有内容封装到一个模型修补器中，以便可以应用到其他模型。它支持多种专用的补丁格式，包括额外的 ControlNet 分支、特征嵌入模型、适配器、动画/LLLite 引导模块以及类似模块。

## 参数

| 参数     | 类型    | 默认 / 范围      | 说明 |
| ------ | ----- | ------------ | -- |
| `name` | COMBO | 文件/选项（运行时列出） | —  |

## 输出

| 输出          | 类型          | 说明          |
| ----------- | ----------- | ----------- |
| MODEL_PATCH | MODEL_PATCH | MODEL_PATCH |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `MODEL_PATCH` 供下游使用。

## 使用案例

从 `name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 MODEL_PATCH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ModelPatchLoader 端口与连线示意](/svg/ModelPatchLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
