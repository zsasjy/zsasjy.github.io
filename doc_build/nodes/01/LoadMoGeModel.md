> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载 MoGe 模型（LoadMoGeModel）

<div class="node-meta"><code>LoadMoGeModel</code><span>model/loaders</span><span>角色：功能节点</span></div>

从文件中加载 MoGe（单目几何）模型，并使其可用于几何估计任务。此节点会从 `geometry_estimation` 文件夹中读取所选的模型文件，并使用其中存储的权重初始化 MoGe 模型。

## 参数

| 参数           | 类型    | 默认 / 范围      | 说明                                                                       |
| ------------ | ----- | ------------ | ------------------------------------------------------------------------ |
| `model_name` | COMBO | 文件/选项（运行时列出） | 要加载的 MoGe 模型文件的名称。可从 ComfyUI 安装目录下 `geometry_estimation` 文件夹中可用的模型文件里选择。 |

## 输出

| 输出         | 类型         | 说明         |
| ---------- | ---------- | ---------- |
| MOGE_MODEL | MOGE_MODEL | MOGE_MODEL |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `MOGE_MODEL` 供下游使用。

## 使用案例

从 `model_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 MOGE_MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadMoGeModel 端口与连线示意](/svg/LoadMoGeModel.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
