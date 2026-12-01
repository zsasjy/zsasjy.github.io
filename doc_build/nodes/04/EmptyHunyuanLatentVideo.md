> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空Latent视频（Hunyuan）（EmptyHunyuanLatentVideo）

<div class="node-meta"><code>EmptyHunyuanLatentVideo</code><span>model/latent/hunyuan video</span><span>角色：潜空间创建</span></div>

`EmptyHunyuanLatentVideo` 节点与 `EmptyLatentImage` 节点类似。您可以将其视为用于视频生成的空白画布，其中宽度、高度和长度定义了画布的属性，而批次大小则决定了要创建的画布数量。此节点会创建准备好用于后续视频生成任务的空白画布。

## 参数

| 参数           | 类型  | 默认 / 范围           | 说明                                           |
| ------------ | --- | ----------------- | -------------------------------------------- |
| `width`      | INT | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`     | INT | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length`     | INT | 1 \~ 16384，步长 4   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |
| `batch_size` | INT | 1 \~ 4096         | 一次生成的图片数量，显存占用线性增长。                          |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `width`（848）、`height`（480）、`length`（25） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![EmptyHunyuanLatentVideo 端口与连线示意](/svg/EmptyHunyuanLatentVideo.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[空Latent视频（Hunyuan1.5）](/nodes/04/EmptyHunyuanVideo15Latent.md) · [Hunyuan Video 15 Latent 使用模型放大](/nodes/04/HunyuanVideo15LatentUpscaleWithModel.md)
