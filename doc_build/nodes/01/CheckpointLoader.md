> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Ckeckpoint加载器（已弃用）（CheckpointLoader）

<div class="node-meta"><code>CheckpointLoader</code><span>model/loaders</span><span>角色：模型加载</span><span class="star">★ 常用节点</span></div>

CheckpointLoader 节点加载预训练模型检查点及其配置文件。它接收配置文件和检查点文件作为输入，并返回加载后的模型组件——主模型、CLIP 模型和 VAE 模型——供工作流使用。此节点已弃用。

## 参数

| 参数            | 类型    | 默认 / 范围                                                                                                     | 说明                                          |
| ------------- | ----- | ----------------------------------------------------------------------------------------------------------- | ------------------------------------------- |
| `config_name` | COMBO | anything_v3.yaml、v1-inference.yaml、v1-inference_clip_skip_2.yaml、v1-inference_clip_skip_2_fp16.yaml …共 11 项 | —                                           |
| `ckpt_name`   | COMBO | 文件/选项（运行时列出）                                                                                                | 整合包（UNet+CLIP+VAE）文件名，放 models/checkpoints。 |

## 输出

| 输出    | 类型    | 说明    |
| ----- | ----- | ----- |
| 扩散模型  | MODEL | 扩散模型  |
| 文本编码器 | CLIP  | 文本编码器 |
| 自编码器  | VAE   | 自编码器  |

## 怎么接

- **上游**：—
- **下游**：KSampler / 下一个补丁节点
- **接线**：输出 `MODEL` 接 KSampler 的 `model`（中间可插入 LoRA / 补丁节点）；模型家族必须与后面用的 CLIP、VAE、ControlNet 一致。

## 使用案例

属于「模型加载」类节点，向下游提供可采样的模型对象。从 `config_name`（anything_v3.yaml、v1-inference.yaml、v1-inference_clip_skip_2.yaml、v1-inference_clip_skip_2_fp16.yaml …共 11 项）、`ckpt_name`（文件/选项（运行时列出）） 开始填就能跑起来。输出通常接 `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CheckpointLoader 端口与连线示意](/svg/CheckpointLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md) · [加载风格模型](/nodes/01/StyleModelLoader.md)
