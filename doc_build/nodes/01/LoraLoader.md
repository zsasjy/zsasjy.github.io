> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载LoRA（LoraLoader）

<div class="node-meta"><code>LoraLoader</code><span>model/loaders</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

此节点会自动检测 LoRA 文件夹（包括子文件夹）中的模型，对应的模型路径为 `ComfyUI\models\loras`。更多信息请参考《安装 LoRA 模型》。 LoRA 加载器节点主要用于加载 LoRA 模型。你可以将 LoRA 模型视为滤镜，能够为图像赋予特定的风格、内容和细节： - 应用特定的艺术风格（如水墨画） - 添加特定角色的特征（如游戏角色） - 为图像添加特定细节 所有这些都可以通过 LoRA 实现。 如果需要加载多个 LoRA 模型，可以直接将多个节点串联起来，如下所示：

## 参数

| 参数               | 类型           | 默认 / 范围                 | 说明                                                       |
| ---------------- | ------------ | ----------------------- | -------------------------------------------------------- |
| `model`          | MODEL · 扩散模型 | —（连线输入）                 | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `clip`           | CLIP · 文本编码器 | —（连线输入）                 | 应用了 LoRA 调整后的 CLIP 实例                                    |
| `lora_name`      | COMBO        | 文件/选项（运行时列出）            | 放 models/loras；文件名即风格/角色名。                               |
| `strength_model` | FLOAT        | -100.0 \~ 100.0，步长 0.01 | 作用在扩散模型上的权重。                                             |
| `strength_clip`  | FLOAT        | -100.0 \~ 100.0，步长 0.01 | 作用在文本编码器上的权重。                                            |

## 输出

| 输出    | 类型    | 说明    |
| ----- | ----- | ----- |
| 扩散模型  | MODEL | 扩散模型  |
| 文本编码器 | CLIP  | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

LoRA 的标准挂法：夹在模型加载器和采样器之间，**两路都要接**。

- `model` 进 `model` 出，接 `KSampler.model`
- `clip` 进 `clip` 出，接 `CLIPTextEncode.clip`

只接 model 不接 clip 的典型症状是：画风变了但触发词完全不起作用。

`strength_model` 和 `strength_clip` 分开调，0.7\~0.9 是常用区间，超过 1.0 容易画面崩坏。多个 LoRA 串联即可，总权重别超 1.5。

## 端口与连线示意

![LoraLoader 端口与连线示意](/svg/LoraLoader.svg)

## 实战提示

- 多个 LoRA 串联时总强度建议不超过 1.5，否则容易风格打架、细节崩坏。

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md) · [加载风格模型](/nodes/01/StyleModelLoader.md)
