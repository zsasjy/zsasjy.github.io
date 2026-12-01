> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV音频文本编码器加载器（LTXAVTextEncoderLoader）

<div class="node-meta"><code>LTXAVTextEncoderLoader</code><span>model/loaders</span><span>角色：文本编码器加载</span></div>

此节点为 LTXV 音频模型加载专用文本编码器。它将文本编码器文件与检查点文件组合，创建一个用于音频生成中文本条件化的 CLIP 模型。根据节点描述，文本编码器应为 Gemma 3 12B 或匹配的 Gemma 4 模型。

## 参数

| 参数             | 类型    | 默认 / 范围                             | 说明                                          |
| -------------- | ----- | ----------------------------------- | ------------------------------------------- |
| `text_encoder` | COMBO | qwen3vl_4b_int8_convrot.safetensors | 要叠加的文字内容。                                   |
| `ckpt_name`    | COMBO | 文件/选项（运行时列出）                        | 整合包（UNet+CLIP+VAE）文件名，放 models/checkpoints。 |
| `device`       | COMBO | default、cpu                         | —                                           |

## 输出

| 输出   | 类型   | 说明    |
| ---- | ---- | ----- |
| CLIP | CLIP | 文本编码器 |

## 怎么接

- **上游**：—
- **下游**：CLIPTextEncode
- **接线**：输出 CLIP 接 CLIPTextEncode（或 DualCLIPLoader）的 `clip`；选错文本塔会直接报维度不匹配。

## 使用案例

属于「文本编码器加载」类节点，向下游提供文本编码器。从 `text_encoder`（qwen3vl_4b_int8_convrot.safetensors）、`ckpt_name`（文件/选项（运行时列出））、`device`（default、cpu） 开始填就能跑起来。输出通常接 `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXAVTextEncoderLoader 端口与连线示意](/svg/LTXAVTextEncoderLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
