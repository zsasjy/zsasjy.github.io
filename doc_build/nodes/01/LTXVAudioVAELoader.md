> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV音频VAE加载器（LTXVAudioVAELoader）

<div class="node-meta"><code>LTXVAudioVAELoader</code><span>model/loaders</span><span>角色：VAE 加载</span></div>

LTXV Audio VAE Loader 节点可从检查点文件中加载预训练的音频变分自编码器（VAE）模型。它会读取指定的检查点，仅保留音频 VAE 与声码器（vocoder）权重，并准备好该模型，以便在 ComfyUI 中的音频生成或处理工作流中使用。

## 参数

| 参数          | 类型    | 默认 / 范围      | 说明                                          |
| ----------- | ----- | ------------ | ------------------------------------------- |
| `ckpt_name` | COMBO | 文件/选项（运行时列出） | 整合包（UNet+CLIP+VAE）文件名，放 models/checkpoints。 |

## 输出

| 输出        | 类型  | 说明   |
| --------- | --- | ---- |
| Audio VAE | VAE | 自编码器 |

## 怎么接

- **上游**：—（读 models/vae）
- **下游**：VAEDecode / VAEEncode
- **接线**：输出 VAE 接 VAEDecode 的 `vae` 或 VAEEncode 的 `vae`；换 VAE 是最快的画质微调手段。

## 使用案例

属于「VAE 加载」类节点，向下游提供编码 / 解码器。从 `ckpt_name`（文件/选项（运行时列出）） 开始填就能跑起来。输出通常接 `VAEDecode`。输出类型是 VAE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVAudioVAELoader 端口与连线示意](/svg/LTXVAudioVAELoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
