> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载Latent放大模型（LatentUpscaleModelLoader）

<div class="node-meta"><code>LatentUpscaleModelLoader</code><span>model/loaders</span><span>角色：功能节点</span></div>

LatentUpscaleModelLoader 节点从存储在 ComfyUI 的 `latent_upscale_models` 文件夹中的文件加载一个专门用于放大潜空间表示的模型。它会自动从文件内容中检测模型架构（Hunyuan Video 720p、Hunyuan Video 1080p 或 Latent Upsampler），并配置匹配的内部模型，因此结果可直接供其他节点使用。

## 参数

| 参数           | 类型    | 默认 / 范围      | 说明                                            |
| ------------ | ----- | ------------ | --------------------------------------------- |
| `model_name` | COMBO | 文件/选项（运行时列出） | 从 models/unet 或 models/diffusion_models 目录选择。 |

## 输出

| 输出                   | 类型                   | 说明                   |
| -------------------- | -------------------- | -------------------- |
| LATENT_UPSCALE_MODEL | LATENT_UPSCALE_MODEL | LATENT_UPSCALE_MODEL |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `LATENT_UPSCALE_MODEL` 供下游使用。

## 使用案例

从 `model_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 LATENT_UPSCALE_MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LatentUpscaleModelLoader 端口与连线示意](/svg/LatentUpscaleModelLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
