> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Load LoRA (Text Encoder)（LoadLoraTextEncoder）

<div class="node-meta"><code>LoadLoraTextEncoder</code><span>model/loaders</span><span>角色：CLIP 处理</span></div>

在一个节点中将一组 LoRA 堆叠应用到 CLIP 文本编码器。`loras` 的每一行包含一个 LoRA 文件、其强度以及一个开关，行会从上到下依次应用，因此每一行都会修补上一行的结果。更改文本编码器的 LoRA 文件通常也会应用到模型，因此此节点通常与 Load LoRA (Model) 搭配使用，并使用相同的行。

## 参数

| 参数      | 类型                    | 默认 / 范围 | 说明                                                                                |
| ------- | --------------------- | ------- | --------------------------------------------------------------------------------- |
| `clip`  | CLIP · 文本编码器          | —（连线输入） | 已应用所有未被跳过的 LoRA 行后的 CLIP 文本编码器。                                                   |
| `loras` | COMFY_DYNAMICGROUP_V3 | —（连线输入） | 可增长的一组 LoRA，按行顺序应用到文本编码器（`loras.0`、`loras.1` 等）。每个 LoRA 添加一行；每一行包含一个文件、一个强度和一个开关。 |

## 输出

| 输出   | 类型   | 说明    |
| ---- | ---- | ----- |
| CLIP | CLIP | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode
- **接线**：夹在 CLIP 与 CLIPTextEncode 之间，用来改层数、权重或挂钩子；输出仍接 `clip`。

## 使用案例

属于「CLIP 处理」类节点，向下游提供文本编码器。从 `clip`、`loras` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadLoraTextEncoder 端口与连线示意](/svg/LoadLoraTextEncoder.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
