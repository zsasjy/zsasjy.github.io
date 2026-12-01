> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载音频编码器（AudioEncoderLoader）

<div class="node-meta"><code>AudioEncoderLoader</code><span>model/loaders</span><span>角色：功能节点</span></div>

AudioEncoderLoader 节点从存储在 `audio_encoders` 文件夹中的文件加载音频编码器模型。它接收音频编码器模型的文件名作为输入，并返回已加载的模型，随后可在工作流中用于音频处理任务。如果所选文件不包含有效的音频编码器模型，该节点会引发错误。

## 参数

| 参数                   | 类型    | 默认 / 范围      | 说明          |
| -------------------- | ----- | ------------ | ----------- |
| `audio_encoder_name` | COMBO | 文件/选项（运行时列出） | AUDIO 波形数据。 |

## 输出

| 输出            | 类型            | 说明            |
| ------------- | ------------- | ------------- |
| AUDIO_ENCODER | AUDIO_ENCODER | AUDIO_ENCODER |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `AUDIO_ENCODER` 供下游使用。

## 使用案例

从 `audio_encoder_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 AUDIO_ENCODER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![AudioEncoderLoader 端口与连线示意](/svg/AudioEncoderLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
