> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载条件（ConditioningLoader）

<div class="node-meta"><code>ConditioningLoader</code><span>model/loaders</span><span>角色：条件编码</span></div>

此节点从 embeddings 文件夹中加载此前通过 Save Conditioning 节点保存的 conditioning，或任何包含 `conditioning` 张量的 safetensors 文件。它还会恢复随 conditioning 一同存储的所有额外选项和编号列表值。

## 参数

| 参数                  | 类型    | 默认 / 范围      | 说明                                             |
| ------------------- | ----- | ------------ | ---------------------------------------------- |
| `conditioning_name` | COMBO | 文件/选项（运行时列出） | 要从 embeddings 文件夹中加载的文件。可选列表由该文件夹中当前可用的文件构建而成。 |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIP / CLIP_VISION / 编码模型
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning_name`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`CLIP` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ConditioningLoader 端口与连线示意](/svg/ConditioningLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
