> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 双CLIP加载器（DualCLIPLoader）

<div class="node-meta"><code>DualCLIPLoader</code><span>model/loaders</span><span>角色：文本编码器加载</span><span class="star">★ 常用节点</span></div>

DualCLIPLoader 节点专为同时加载两个 CLIP 模型而设计，便于执行需要整合或比较两个模型特征的操作。 此节点将检测位于 `ComfyUI/models/text_encoders` 文件夹中的模型。

## 参数

| 参数           | 类型    | 默认 / 范围                             | 说明                                                      |
| ------------ | ----- | ----------------------------------- | ------------------------------------------------------- |
| `clip_name1` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 双文本塔模型的第一个塔（如 clip_l）。                                  |
| `clip_name2` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 双文本塔模型的第二个塔（如 t5xxl）。                                   |
| `type`       | COMBO | sdxl、sd3、flux、hunyuan_video …共 12 项 | 告诉节点用哪种模型结构解析权重（flux / sd3 / stable_diffusion 等），选错会报错。 |
| `device`（选填） | COMBO | default、cpu                         | —                                                       |

## 输出

| 输出    | 类型   | 说明    |
| ----- | ---- | ----- |
| 文本编码器 | CLIP | 文本编码器 |

## 怎么接

- **上游**：—
- **下游**：CLIPTextEncode
- **接线**：输出 CLIP 接 CLIPTextEncode（或 DualCLIPLoader）的 `clip`；选错文本塔会直接报维度不匹配。

## 使用案例

属于「文本编码器加载」类节点，向下游提供文本编码器。从 `clip_name1`（qwen3vl_4b_int8_convrot.safetensors）、`clip_name2`（qwen3vl_4b_int8_convrot.safetensors）、`type`（sdxl、sd3、flux、hunyuan_video …共 12 项） 开始填就能跑起来。输出通常接 `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![DualCLIPLoader 端口与连线示意](/svg/DualCLIPLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md) · [加载风格模型](/nodes/01/StyleModelLoader.md)
