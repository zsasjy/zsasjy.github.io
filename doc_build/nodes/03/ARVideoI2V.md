> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ARVideoI2V（ARVideoI2V）

<div class="node-meta"><code>ARVideoI2V</code><span>model/conditioning/autoregressive</span><span>角色：图像编码</span></div>

此节点为使用 Causal Forcing 或 Self-Forcing 的 AR（自回归）视频模型准备图像到视频生成设置。它使用 VAE 将起始图像编码到潜空间，并将其存储在模型的 transformer 选项中，以便视频采样过程可以在去噪前初始化 KV 缓存。它使用相同的文本到视频模型检查点，因此无需单独的图像到视频架构。

## 参数

| 参数            | 类型           | 默认 / 范围          | 说明                                                                                      |
| ------------- | ------------ | ---------------- | --------------------------------------------------------------------------------------- |
| `model`       | MODEL · 扩散模型 | —（连线输入）          | 克隆后的模型，其中编码后的起始图像存储在其 transformer 选项（`ar_config.initial_latent`）中，采样器在去噪前使用它来初始化 KV 缓存。 |
| `vae`         | VAE · 自编码器   | —（连线输入）          | 用于将起始图像编码到潜空间的 VAE 模型。                                                                  |
| `start_image` | IMAGE · 图像   | —（连线输入）          | 区间起始，可为负。                                                                               |
| `width`       | INT          | 16 \~ 8192，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。                                            |
| `height`      | INT          | 16 \~ 8192，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                                                    |
| `length`      | INT          | 1 \~ 1024，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                                                           |
| `batch_size`  | INT          | 1 \~ 64          | 一次生成的图片数量，显存占用线性增长。                                                                     |

## 输出

| 输出     | 类型     | 说明   |
| ------ | ------ | ---- |
| MODEL  | MODEL  | 扩散模型 |
| LATENT | LATENT | 潜空间  |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供可采样的模型对象。从 `model`、`vae`、`start_image` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![ARVideoI2V 端口与连线示意](/svg/ARVideoI2V.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
