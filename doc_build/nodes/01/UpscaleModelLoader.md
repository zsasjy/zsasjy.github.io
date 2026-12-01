> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载放大模型（UpscaleModelLoader）

<div class="node-meta"><code>UpscaleModelLoader</code><span>model/loaders</span><span>角色：放大模型加载</span><span class="star">★ 常用节点</span></div>

此节点将检测位于 `ComfyUI/models/upscale_models` 文件夹中的模型，同时也会读取在 extra_model_paths.yaml 文件中配置的其他路径中的模型。有时，您可能需要**刷新 ComfyUI 界面**，以便它能够读取相应文件夹中的模型文件。 UpscaleModelLoader 节点用于从指定目录加载放大模型。它有助于检索和准备用于图像放大任务的放大模型，确保模型被正确加载并配置为评估状态。

## 参数

| 参数           | 类型    | 默认 / 范围      | 说明                                            |
| ------------ | ----- | ------------ | --------------------------------------------- |
| `model_name` | COMBO | 文件/选项（运行时列出） | 从 models/unet 或 models/diffusion_models 目录选择。 |

## 输出

| 输出            | 类型            | 说明            |
| ------------- | ------------- | ------------- |
| UPSCALE_MODEL | UPSCALE_MODEL | UPSCALE_MODEL |

## 怎么接

- **上游**：—（读 models/upscale_models）
- **下游**：ImageUpscaleWithModel
- **接线**：输出 UPSCALE_MODEL 接 ImageUpscaleWithModel 的 `upscale_model`，再做一次低降噪采样补细节。

## 使用案例

加载 `models/upscale_models` 里的放大模型（多为 `.pth`），输出接 `ImageUpscaleWithModel.upscale_model`。

模型文件名通常带倍率，比如 `4x-UltraSharp`、`RealESRGAN_x2`。4x 模型配合大图容易爆显存，小显存优先用 2x。

这个节点不处理图片，只负责把模型读进来。

## 端口与连线示意

![UpscaleModelLoader 端口与连线示意](/svg/UpscaleModelLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
