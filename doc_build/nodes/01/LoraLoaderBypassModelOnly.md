> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载LoRA（旁路，仅模型）（用于调试）（LoraLoaderBypassModelOnly）

<div class="node-meta"><code>LoraLoaderBypassModelOnly</code><span>model/loaders</span><span>角色：模型补丁</span></div>

此节点对模型应用 LoRA（低秩适配）以修改其行为，但仅影响模型组件本身。它会加载指定的 LoRA 文件，并按给定强度调整模型权重，而 CLIP 文本编码器等其他组件保持不变。

## 参数

| 参数               | 类型           | 默认 / 范围                 | 说明                                                     |
| ---------------- | ------------ | ----------------------- | ------------------------------------------------------ |
| `model`          | MODEL · 扩散模型 | —（连线输入）                 | 已对其权重应用 LoRA 调整的修改后模型。                                 |
| `lora_name`      | COMBO        | 文件/选项（运行时列出）            | 要加载并应用的 LoRA 文件名。选项来自 `loras` 目录中的文件。                  |
| `strength_model` | FLOAT        | -100.0 \~ 100.0，步长 0.01 | LoRA 对模型权重的影响强度。正值应用 LoRA，负值应用反向效果，值为 0 时无效果（默认值：1.0）。 |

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

![LoraLoaderBypassModelOnly 端口与连线示意](/svg/LoraLoaderBypassModelOnly.svg)

## 实战提示

- 多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
