> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载LoRA（旁路）（用于调试）（LoraLoaderBypass）

<div class="node-meta"><code>LoraLoaderBypass</code><span>model/loaders</span><span>角色：模型补丁</span></div>

LoraLoaderBypass 节点以特殊的“bypass”模式将 LoRA（低秩适应）应用于扩散模型和 CLIP 模型。与标准 LoRA 加载器不同，此方法不会永久修改基础模型的权重。相反，它通过将 LoRA 的贡献添加到模型正常的前向传播中来计算结果，这对于训练或处理权重被卸载的模型很有用。

## 参数

| 参数               | 类型           | 默认 / 范围                 | 说明                                   |
| ---------------- | ------------ | ----------------------- | ------------------------------------ |
| `model`          | MODEL · 扩散模型 | —（连线输入）                 | 修改后的扩散模型。                            |
| `clip`           | CLIP · 文本编码器 | —（连线输入）                 | 修改后的 CLIP 模型。                        |
| `lora_name`      | COMBO        | 文件/选项（运行时列出）            | LoRA 的名称。可用的 LoRA 文件从 `loras` 文件夹加载。 |
| `strength_model` | FLOAT        | -100.0 \~ 100.0，步长 0.01 | 修改扩散模型的强度。此值可以为负（默认值：1.0）。           |
| `strength_clip`  | FLOAT        | -100.0 \~ 100.0，步长 0.01 | 修改 CLIP 模型的强度。此值可以为负（默认值：1.0）。       |

## 输出

| 输出    | 类型    | 说明    |
| ----- | ----- | ----- |
| 扩散模型  | MODEL | 扩散模型  |
| 文本编码器 | CLIP  | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`clip`、`lora_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 端口与连线示意

![LoraLoaderBypass 端口与连线示意](/svg/LoraLoaderBypass.svg)

## 实战提示

- 多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
