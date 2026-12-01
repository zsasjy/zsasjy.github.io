> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空Latent图像（ChromaRadiance）（EmptyChromaRadianceLatentImage）

<div class="node-meta"><code>EmptyChromaRadianceLatentImage</code><span>model/latent/chroma radiance</span><span>角色：潜空间创建</span></div>

EmptyChromaRadianceLatentImage 节点会创建一个具有你指定尺寸的空白潜空间图像，用于 Chroma Radiance 工作流。它会生成一个填充为零的张量，作为潜空间操作的起点，让你可以定义该空白潜空间图像的 `width`、`height` 和 `batch_size`。

## 参数

| 参数           | 类型  | 默认 / 范围           | 说明                                           |
| ------------ | --- | ----------------- | -------------------------------------------- |
| `width`      | INT | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`     | INT | 16 \~ 16384，步长 16 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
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

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `width`（1024）、`height`（1024）、`batch_size`（1） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![EmptyChromaRadianceLatentImage 端口与连线示意](/svg/EmptyChromaRadianceLatentImage.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
