> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LoRA加载器（仅模型）（LoraLoaderModelOnly）

<div class="node-meta"><code>LoraLoaderModelOnly</code><span>model/loaders</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

此节点将检测位于 `ComfyUI/models/loras` 文件夹中的模型，同时也会读取在 extra_model_paths.yaml 文件中配置的其他路径中的模型。有时，您可能需要**刷新 ComfyUI 界面**，以便它能够从相应文件夹中读取模型文件。 该节点专门用于加载无需 CLIP 模型的 LoRA 模型，专注于根据 LoRA 参数增强或修改给定的模型。它允许通过 LoRA 参数动态调整模型的强度，从而实现对模型行为的精细控制。

## 参数

| 参数               | 类型           | 默认 / 范围                 | 说明                                                       |
| ---------------- | ------------ | ----------------------- | -------------------------------------------------------- |
| `model`          | MODEL · 扩散模型 | —（连线输入）                 | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `lora_name`      | COMBO        | 文件/选项（运行时列出）            | 放 models/loras；文件名即风格/角色名。                               |
| `strength_model` | FLOAT        | -100.0 \~ 100.0，步长 0.01 | 作用在扩散模型上的权重。                                             |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`lora_name`（文件/选项（运行时列出））、`strength_model`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 端口与连线示意

![LoraLoaderModelOnly 端口与连线示意](/svg/LoraLoaderModelOnly.svg)

## 实战提示

- 多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [加载风格模型](/nodes/01/StyleModelLoader.md)
