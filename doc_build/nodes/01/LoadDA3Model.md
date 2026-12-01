> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Load Depth Anything 3（LoadDA3Model）

<div class="node-meta"><code>LoadDA3Model</code><span>model/loaders</span><span>角色：功能节点</span></div>

此节点从文件加载 Depth Anything 3 模型，为深度估计任务做好准备。它允许您选择模型文件，并可选择指定模型权重的数值精度（数据类型）。

## 参数

| 参数             | 类型    | 默认 / 范围                | 说明                                                                                                         |
| -------------- | ----- | ---------------------- | ---------------------------------------------------------------------------------------------------------- |
| `model_name`   | COMBO | 文件/选项（运行时列出）           | 要加载的 Depth Anything 3 模型文件名。                                                                               |
| `weight_dtype` | COMBO | default、fp16、bf16、fp32 | 模型权重的数值精度（数据类型）。"default" 使用模型的原始精度，"fp16" 使用 16 位浮点数，"bf16" 使用 bfloat16，"fp32" 使用 32 位浮点数。（默认值："default"） |

## 输出

| 输出        | 类型        | 说明        |
| --------- | --------- | --------- |
| DA3_MODEL | DA3_MODEL | DA3_MODEL |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `DA3_MODEL` 供下游使用。

## 使用案例

从 `model_name`（文件/选项（运行时列出））、`weight_dtype`（default） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 DA3_MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadDA3Model 端口与连线示意](/svg/LoadDA3Model.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
