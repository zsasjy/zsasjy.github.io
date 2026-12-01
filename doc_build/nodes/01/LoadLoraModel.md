> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Load LoRA (Model)（LoadLoraModel）

<div class="node-meta"><code>LoadLoraModel</code><span>model/loaders</span><span>角色：模型补丁</span></div>

在单个节点中把一组 LoRA 应用到扩散模型上。`loras` 的每一行保存一个 LoRA 文件、其强度以及一个开关，各行按从上到下的顺序应用，因此每一行都会在上方一行结果的基础上进行修改。当工作流需要向同一个模型应用一长串 LoRA 时，使用此节点，而不是串联多个单 LoRA 加载器。

## 参数

| 参数      | 类型                    | 默认 / 范围 | 说明                                                                                |
| ------- | --------------------- | ------- | --------------------------------------------------------------------------------- |
| `model` | MODEL · 扩散模型          | —（连线输入） | 已应用所有未被跳过的 LoRA 行后的扩散模型。                                                          |
| `loras` | COMFY_DYNAMICGROUP_V3 | —（连线输入） | 可增长的 LoRA 分组，按行顺序应用到模型（`loras.0`、`loras.1`，依此类推）。每个 LoRA 添加一行；每行包含一个文件、一个强度和一个开关。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`loras` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadLoraModel 端口与连线示意](/svg/LoadLoraModel.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
