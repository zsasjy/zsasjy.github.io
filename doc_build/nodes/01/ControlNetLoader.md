> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载ControlNet模型（ControlNetLoader）

<div class="node-meta"><code>ControlNetLoader</code><span>model/loaders</span><span>角色：ControlNet 加载</span><span class="star">★ 常用节点</span></div>

此节点将检测位于 `ComfyUI/models/controlnet` 文件夹中的模型，同时也会读取 extra_model_paths.yaml 文件中配置的其他路径中的模型。有时，您可能需要**刷新 ComfyUI 界面**，以便它能够读取相应文件夹中的模型文件。 ControlNetLoader 节点用于从指定路径加载 ControlNet 模型。它在初始化 ControlNet 模型方面发挥着关键作用，这些模型对于对生成内容应用控制机制或基于控制信号修改现有内容至关重要。

## 参数

| 参数                 | 类型    | 默认 / 范围      | 说明                                              |
| ------------------ | ----- | ------------ | ----------------------------------------------- |
| `control_net_name` | COMBO | 文件/选项（运行时列出） | 放 models/controlnet，需与主模型版本匹配（SD1.5/SDXL/Flux）。 |

## 输出

| 输出         | 类型          | 说明         |
| ---------- | ----------- | ---------- |
| ControlNet | CONTROL_NET | ControlNet |

## 怎么接

- **上游**：—（读 models/controlnet）
- **下游**：ControlNetApplyAdvanced
- **接线**：输出 CONTROL_NET 接 ControlNetApplyAdvanced 的 `control_net`，同时要把预处理图接到 `image`。

## 使用案例

加载 `models/controlnet` 里的控制模型，输出接 `ControlNetApplyAdvanced.control_net`。

控制模型和底模必须同家族：SD1.5 的 ControlNet 不能用在 SDXL 上，接错不会报错但完全无效果。

常见类型：canny（边缘）、depth（深度）、openpose（姿态）、lineart（线稿），选哪种取决于你手里的参考图是什么形式。

## 端口与连线示意

![ControlNetLoader 端口与连线示意](/svg/ControlNetLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md) · [加载风格模型](/nodes/01/StyleModelLoader.md)
