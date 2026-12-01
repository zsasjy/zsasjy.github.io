> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 图像到视频Latent（CosmosPredict2）（CosmosPredict2ImageToVideoLatent）

<div class="node-meta"><code>CosmosPredict2ImageToVideoLatent</code><span>model/conditioning/cosmos</span><span>角色：图像编码</span></div>

为 Cosmos Predict2 图像到视频工作流创建视频潜变量。此节点可以生成指定尺寸和长度的空视频潜变量，或将编码后的起始和/或结束图像插入序列，以便在生成过程中保留这些帧。任何提供的图像都会调整为请求的 `width` 和 `height`，并使用提供的 VAE 编码，然后放置在潜变量序列的开头和/或末尾。

## 参数

| 参数                | 类型         | 默认 / 范围           | 说明                                           |
| ----------------- | ---------- | ----------------- | -------------------------------------------- |
| `vae`             | VAE · 自编码器 | —（连线输入）           | 用于将起始和结束图像编码到潜空间的 VAE 模型                     |
| `width`           | INT        | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`          | INT        | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`          | INT        | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `batch_size`      | INT        | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                          |
| `start_image`（选填） | IMAGE · 图像 | —（连线输入）           | 区间起始，可为负。                                    |
| `end_image`（选填）   | IMAGE · 图像 | —（连线输入）           | 区间结束，不含。                                     |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：VAELoader / CheckpointLoaderSimple
- **下游**：VAEDecode / 下一段采样
- **接线**：把 LoadImage / VAEDecode 出来的 IMAGE 接到 `image`，同家族 VAE 接到 `vae`；输出 LATENT 送进 KSampler 的 `latent_image`——配合 0.4-0.7 的降噪强度就是图生图，先接 SetLatentNoiseMask 则变成局部重绘。

## 使用案例

属于「图像编码」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `vae`、`width`（848）、`height`（480） 开始填就能跑起来。典型接法：`VAELoader` → 本节点 → `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![CosmosPredict2ImageToVideoLatent 端口与连线示意](/svg/CosmosPredict2ImageToVideoLatent.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[图像到视频Latent（Cosmos）](/nodes/03/CosmosImageToVideoLatent.md)
