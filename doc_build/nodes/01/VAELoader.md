> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载VAE（VAELoader）

<div class="node-meta"><code>VAELoader</code><span>model/loaders</span><span>角色：VAE 加载</span><span class="star">★ 常用节点</span></div>

此节点会检测位于 `ComfyUI/models/vae` 文件夹中的模型，同时也会读取 extra_model_paths.yaml 文件中配置的其他路径下的模型。有时，您可能需要**刷新 ComfyUI 界面**，以便它能够读取相应文件夹中的模型文件。 VAELoader 节点专为加载变分自编码器（VAE）模型而设计，特别适用于处理标准 VAE 和近似 VAE。它支持按名称加载 VAE，包括对 'taesd' 和 'taesdxl' 模型的特殊处理，并能根据 VAE 的具体配置动态调整。

## 参数

| 参数         | 类型    | 默认 / 范围                           | 说明                                          |
| ---------- | ----- | --------------------------------- | ------------------------------------------- |
| `vae_name` | COMBO | flux2-vae.safetensors、pixel_space | 从 models/vae 选择；SD1.5 常用 vae-ft-mse-840000。 |

## 输出

| 输出   | 类型  | 说明   |
| ---- | --- | ---- |
| 自编码器 | VAE | 自编码器 |

## 怎么接

- **上游**：—（读 models/vae）
- **下游**：VAEDecode / VAEEncode
- **接线**：输出 VAE 接 VAEDecode 的 `vae` 或 VAEEncode 的 `vae`；换 VAE 是最快的画质微调手段。

## 使用案例

加载独立的 VAE 文件（`models/vae`），用于拆分式模型或者想换 VAE 改善色彩的情况。

输出接 `VAEDecode.vae` 和 `VAEEncode.vae`，两处必须用同一个 —— 编码和解码用了不同 VAE，出来的图会糊成一片。

常见场景：SD1.5 出图发灰，换 `vae-ft-mse-840000` 能明显改善。

## 端口与连线示意

![VAELoader 端口与连线示意](/svg/VAELoader.svg)

## 同类节点

[ClipLoader](/nodes/01/CLIPLoader.md) · [加载CLIP视觉](/nodes/01/CLIPVisionLoader.md) · [Ckeckpoint加载器（已弃用）](/nodes/01/CheckpointLoader.md) · [Checkpoint加载器（简易）](/nodes/01/CheckpointLoaderSimple.md) · [加载ControlNet模型](/nodes/01/ControlNetLoader.md) · [加载ControlNet模型（diff）](/nodes/01/DiffControlNetLoader.md) · [Diffusers加载器](/nodes/01/DiffusersLoader.md) · [双CLIP加载器](/nodes/01/DualCLIPLoader.md) · [超网络加载器](/nodes/01/HypernetworkLoader.md) · [Checkpoint加载器（仅图像）](/nodes/01/ImageOnlyCheckpointLoader.md) · [加载LoRA](/nodes/01/LoraLoader.md) · [LoRA加载器（仅模型）](/nodes/01/LoraLoaderModelOnly.md)
