> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 三重CLIP加载器（TripleCLIPLoader）

<div class="node-meta"><code>TripleCLIPLoader</code><span>model/loaders</span><span>角色：文本编码器加载</span><span class="star">★ 常用节点</span></div>

TripleCLIPLoader 同时加载三个文本编码器模型，并将它们组合成一个单一的 CLIP 模型。它用于需要多个文本编码器协同工作的工作流，例如 SD3，其使用 clip-l、clip-g 和 t5 模型。 SD3 的常见组合是：clip-l、clip-g、t5。

## 参数

| 参数           | 类型    | 默认 / 范围                             | 说明                     |
| ------------ | ----- | ----------------------------------- | ---------------------- |
| `clip_name1` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 双文本塔模型的第一个塔（如 clip_l）。 |
| `clip_name2` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 双文本塔模型的第二个塔（如 t5xxl）。  |
| `clip_name3` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 三文本塔模型的第三个塔（SD3.5 等）。  |

## 输出

| 输出   | 类型   | 说明    |
| ---- | ---- | ----- |
| CLIP | CLIP | 文本编码器 |

## 怎么接

- **上游**：—
- **下游**：CLIPTextEncode
- **接线**：输出 CLIP 接 CLIPTextEncode（或 DualCLIPLoader）的 `clip`；选错文本塔会直接报维度不匹配。

## 使用案例

属于「文本编码器加载」类节点，向下游提供文本编码器。从 `clip_name1`（qwen3vl_4b_int8_convrot.safetensors）、`clip_name2`（qwen3vl_4b_int8_convrot.safetensors）、`clip_name3`（qwen3vl_4b_int8_convrot.safetensors） 开始填就能跑起来。输出通常接 `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TripleCLIPLoader 端口与连线示意](/svg/TripleCLIPLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
