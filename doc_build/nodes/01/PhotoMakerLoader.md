> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# PhotoMaker加载器（PhotoMakerLoader）

<div class="node-meta"><code>PhotoMakerLoader</code><span>model/loaders</span><span>角色：功能节点</span></div>

PhotoMakerLoader 节点从可用的模型文件中加载 PhotoMaker 模型。它会读取所选文件、加载其 ID 编码器权重，并准备好 PhotoMaker ID 编码器，以便用于基于身份的图像生成任务。此节点被标记为实验性节点，仅供测试用途。

## 参数

| 参数                      | 类型    | 默认 / 范围      | 说明 |
| ----------------------- | ----- | ------------ | -- |
| `photomaker_model_name` | COMBO | 文件/选项（运行时列出） | —  |

## 输出

| 输出         | 类型         | 说明         |
| ---------- | ---------- | ---------- |
| PHOTOMAKER | PHOTOMAKER | PHOTOMAKER |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `PHOTOMAKER` 供下游使用。

## 使用案例

从 `photomaker_model_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 PHOTOMAKER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![PhotoMakerLoader 端口与连线示意](/svg/PhotoMakerLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
