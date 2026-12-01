> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空Latent图像（SD3）（EmptySD3LatentImage）

<div class="node-meta"><code>EmptySD3LatentImage</code><span>model/latent/stable diffusion</span><span>角色：潜空间创建</span><span class="star">★ 常用节点</span></div>

EmptySD3LatentImage 创建一个空白的（全零）潜空间图像，其布局符合 Stable Diffusion 3 模型的要求。由于该潜空间图像是空白的，它通常用作生成工作流的起点，由工作流用图像填充。您选择的 `width` 和 `height` 决定最终图像的尺寸。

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

![EmptySD3LatentImage 端口与连线示意](/svg/EmptySD3LatentImage.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
