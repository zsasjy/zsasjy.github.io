> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# UNet加载器（UNETLoader）

<div class="node-meta"><code>UNETLoader</code><span>model/loaders</span><span>角色：模型加载</span><span class="star">★ 常用节点</span></div>

UNETLoader 节点用于按名称加载 U-Net 模型，便于在系统中使用预训练的 U-Net 架构。 此节点将检测位于 `ComfyUI/models/diffusion_models` 文件夹中的模型。

## 参数

| 参数             | 类型    | 默认 / 范围                                     | 说明                                               |
| -------------- | ----- | ------------------------------------------- | ------------------------------------------------ |
| `unet_name`    | COMBO | flux3-image-klein-int8-convrot.safetensors  | 仅扩散模型权重，放 models/diffusion_models 或 models/unet。 |
| `weight_dtype` | COMBO | default、fp8_e4m3fn、fp8_e4m3fn_fast、fp8_e5m2 | 注意力权重或混合权重。                                      |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：—
- **下游**：KSampler / 下一个补丁节点
- **接线**：输出 `MODEL` 接 KSampler 的 `model`（中间可插入 LoRA / 补丁节点）；模型家族必须与后面用的 CLIP、VAE、ControlNet 一致。

## 使用案例

加载单独的扩散主干（`models/diffusion_models`），用于 Flux、WAN 这类拆分式模型。

和 `CheckpointLoaderSimple` 的区别：它只给 MODEL，文本编码器和 VAE 要用 `CLIPLoader`、`VAELoader` 分别加载。

`weight_dtype` 选 `default` 一般即可，显存紧张时选 `fp8_e4m3fn`，画质损失很小。

## 端口与连线示意

![UNETLoader 端口与连线示意](/svg/UNETLoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
