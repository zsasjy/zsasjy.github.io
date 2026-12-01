> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载风格模型（StyleModelLoader）

<div class="node-meta"><code>StyleModelLoader</code><span>model/loaders</span><span>角色：风格模型加载</span><span class="star">★ 常用节点</span></div>

此节点将检测位于 `ComfyUI/models/style_models` 文件夹中的模型，同时也会读取 extra_model_paths.yaml 文件中配置的其他路径下的模型。有时，您可能需要**刷新 ComfyUI 界面**，以便它能够从相应文件夹中读取模型文件。 StyleModelLoader 节点设计用于从指定路径加载风格模型。其核心功能是检索并初始化风格模型，这些模型可用于为图像应用特定的艺术风格，从而根据加载的风格模型实现视觉输出的定制化。

## 参数

| 参数                 | 类型    | 默认 / 范围      | 说明                     |
| ------------------ | ----- | ------------ | ---------------------- |
| `style_model_name` | COMBO | 文件/选项（运行时列出） | 放 models/style_models。 |

## 输出

| 输出          | 类型          | 说明          |
| ----------- | ----------- | ----------- |
| STYLE_MODEL | STYLE_MODEL | STYLE_MODEL |

## 怎么接

- **上游**：—（读 models/style_models）
- **下游**：StyleModelApply
- **接线**：输出 STYLE_MODEL 接 StyleModelApply 的 `style_model`，配合参考图就能迁移画风。

## 使用案例

从 `style_model_name`（文件/选项（运行时列出）） 开始填就能跑起来。输出通常接 `StyleModelApply`。输出类型是 STYLE_MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![StyleModelLoader 端口与连线示意](/svg/StyleModelLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
