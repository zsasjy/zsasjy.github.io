> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 超网络加载器（HypernetworkLoader）

<div class="node-meta"><code>HypernetworkLoader</code><span>model/loaders</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

此节点将检测位于 `ComfyUI/models/hypernetworks` 文件夹中的模型，同时也会读取 extra_model_paths.yaml 文件中配置的额外路径中的模型。有时，您可能需要**刷新 ComfyUI 界面**，以便它能够从相应文件夹中读取模型文件。 HypernetworkLoader 节点旨在通过应用超网络来增强或修改给定模型的能力。它加载指定的超网络并将其应用于模型，根据强度参数可能改变模型的行为或性能。此过程允许对模型架构或参数进行动态调整，从而实现更灵活、更具适应性的 AI 系统。

## 参数

| 参数                  | 类型           | 默认 / 范围               | 说明                                                       |
| ------------------- | ------------ | --------------------- | -------------------------------------------------------- |
| `model`             | MODEL · 扩散模型 | —（连线输入）               | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `hypernetwork_name` | COMBO        | 文件/选项（运行时列出）          | —                                                        |
| `strength`          | FLOAT        | -10.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                              |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`hypernetwork_name`（文件/选项（运行时列出））、`strength`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![HypernetworkLoader 端口与连线示意](/svg/HypernetworkLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md) · [加载风格模型](/nodes/01/StyleModelLoader.md)
