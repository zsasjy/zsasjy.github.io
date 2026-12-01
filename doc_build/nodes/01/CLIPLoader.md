> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ClipLoader（CLIPLoader）

<div class="node-meta"><code>CLIPLoader</code><span>model/loaders</span><span>角色：文本编码器加载</span><span class="star">★ 常用节点</span></div>

CLIPLoader 节点从文件加载文本编码器模型（CLIP、T5 或类似模型），使其可供其他需要将文本提示转换为数值表示的节点使用。它支持多种模型架构，每种架构都需要特定的编码器类型。

## 参数

| 参数           | 类型    | 默认 / 范围                                                  | 说明                                                      |
| ------------ | ----- | -------------------------------------------------------- | ------------------------------------------------------- |
| `clip_name`  | COMBO | qwen3vl_4b_int8_convrot.safetensors                      | 从 models/text_encoders 选择，如 t5xxl_fp16、clip_l、umt5_xxl。 |
| `type`       | COMBO | stable_diffusion、stable_cascade、sd3、stable_audio …共 31 项 | 告诉节点用哪种模型结构解析权重（flux / sd3 / stable_diffusion 等），选错会报错。 |
| `device`（选填） | COMBO | default、cpu                                              | —                                                       |

## 输出

| 输出    | 类型   | 说明    |
| ----- | ---- | ----- |
| 文本编码器 | CLIP | 文本编码器 |

## 怎么接

- **上游**：—
- **下游**：CLIPTextEncode
- **接线**：输出 CLIP 接 CLIPTextEncode（或 DualCLIPLoader）的 `clip`；选错文本塔会直接报维度不匹配。

## 使用案例

加载独立的文本编码器，配合 `UNETLoader` 使用。

关键是 `type` 参数：不同模型家族对应不同的文本编码器类型（t5、flux、wan、hunyuan 等），选错会直接加载失败或语义完全错乱。

加载的文件放 `models/text_encoders`，Flux 通常是 `t5xxl` + `clip_l` 两份，看模型说明。

## 端口与连线示意

![CLIPLoader 端口与连线示意](/svg/CLIPLoader.svg)

## 同类节点

[加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md) · [加载风格模型](/nodes/01/StyleModelLoader.md)
