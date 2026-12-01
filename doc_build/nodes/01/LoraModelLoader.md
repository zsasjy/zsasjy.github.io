> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载 LoRA 模型（LoraModelLoader）

<div class="node-meta"><code>LoraModelLoader</code><span>model/loaders</span><span>角色：模型补丁</span></div>

LoraModelLoader 节点将训练好的 LoRA（低秩自适应）权重应用于扩散模型。它通过从训练好的 LoRA 模型加载权重并调整其影响强度来修改基础模型。这样无需从头重新训练即可自定义扩散模型的行为，还提供一种跳过模式，可保持基础模型权重不变。

## 参数

| 参数               | 类型           | 默认 / 范围         | 说明                                                       |
| ---------------- | ------------ | --------------- | -------------------------------------------------------- |
| `model`          | MODEL · 扩散模型 | —（连线输入）         | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `lora`           | LORA_MODEL   | —（连线输入）         | 要应用于扩散模型的 LoRA 模型。                                       |
| `strength_model` | FLOAT        | -100.0 \~ 100.0 | 作用在扩散模型上的权重。                                             |
| `bypass`         | BOOLEAN · 布尔 | true / false    | 启用后，以跳过模式应用 LoRA，不修改基础模型权重。适用于训练以及模型权重被卸载的情况（默认值：False）。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| model | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`lora`、`strength_model`（1.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoraModelLoader 端口与连线示意](/svg/LoraModelLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
