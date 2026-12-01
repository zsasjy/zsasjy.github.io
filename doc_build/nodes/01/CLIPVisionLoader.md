> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载CLIP视觉（CLIPVisionLoader）

<div class="node-meta"><code>CLIPVisionLoader</code><span>model/loaders</span><span>角色：视觉编码器加载</span><span class="star">★ 常用节点</span></div>

此节点会自动检测位于 `ComfyUI/models/clip_vision` 文件夹中的模型，以及 `extra_model_paths.yaml` 文件中配置的任何额外模型路径。如果在启动 ComfyUI 后添加了模型，请**刷新 ComfyUI 界面**，以确保列出最新的模型文件。

## 参数

| 参数          | 类型    | 默认 / 范围      | 说明                                                      |
| ----------- | ----- | ------------ | ------------------------------------------------------- |
| `clip_name` | COMBO | 文件/选项（运行时列出） | 从 models/text_encoders 选择，如 t5xxl_fp16、clip_l、umt5_xxl。 |

## 输出

| 输出    | 类型          | 说明    |
| ----- | ----------- | ----- |
| 视觉编码器 | CLIP_VISION | 视觉编码器 |

## 怎么接

- **上游**：—（读 models/clip_vision）
- **下游**：CLIPVisionEncode
- **接线**：输出 CLIP_VISION 接 CLIPVisionEncode 的 `clip_vision`，再喂参考图做图像提示。

## 使用案例

属于「视觉编码器加载」类节点，向下游提供视觉编码器。从 `clip_name`（文件/选项（运行时列出）） 开始填就能跑起来。输出通常接 `CLIPVisionEncode`。输出类型是 CLIP_VISION，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPVisionLoader 端口与连线示意](/svg/CLIPVisionLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md) · [加载风格模型](/nodes/01/StyleModelLoader.md)
