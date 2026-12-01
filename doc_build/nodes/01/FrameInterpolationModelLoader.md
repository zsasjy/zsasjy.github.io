> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载帧插值模型（FrameInterpolationModelLoader）

<div class="node-meta"><code>FrameInterpolationModelLoader</code><span>model/loaders</span><span>角色：功能节点</span></div>

此节点加载帧插值模型文件，并准备好在工作流中使用。它会自动检测文件是 FILM 还是 RIFE 模型，并根据可用硬件配置该模型。

## 参数

| 参数           | 类型    | 默认 / 范围      | 说明                                            |
| ------------ | ----- | ------------ | --------------------------------------------- |
| `model_name` | COMBO | 文件/选项（运行时列出） | 从 models/unet 或 models/diffusion_models 目录选择。 |

## 输出

| 输出           | 类型           | 说明           |
| ------------ | ------------ | ------------ |
| INTERP_MODEL | INTERP_MODEL | INTERP_MODEL |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `INTERP_MODEL` 供下游使用。

## 使用案例

从 `model_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 INTERP_MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![FrameInterpolationModelLoader 端口与连线示意](/svg/FrameInterpolationModelLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
