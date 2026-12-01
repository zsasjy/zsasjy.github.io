> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空 HiDream-O1 潜空间图像（EmptyHiDreamO1LatentImage）

<div class="node-meta"><code>EmptyHiDreamO1LatentImage</code><span>model/latent/hidream</span><span>角色：潜空间创建</span></div>

此节点为 HiDream-O1-Image 模型在像素空间中创建一个空潜空间图像。它生成一个填充零的空白张量，作为图像生成的起点，其尺寸由 `width`、`height` 和 `batch_size` 输入定义。

- - HiDream-O1-Image 模型在大约 4 百万像素下进行训练。使用显著较低的分辨率可能会导致图像质量明显下降。
- - 训练分辨率包括：2048x2048, 2304x1728, 1728x2304, 2560x1440, 1440x2560, 2496x1664, 1664x2496, 3104x1312, 1312x3104, 2304x1792, 1792x2304。

## 参数

| 参数           | 类型  | 默认 / 范围          | 说明                                           |
| ------------ | --- | ---------------- | -------------------------------------------- |
| `width`      | INT | 64 \~ 4096，步长 32 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`     | INT | 64 \~ 4096，步长 32 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `batch_size` | INT | 1 \~ 64          | 一次生成的图片数量，显存占用线性增长。                          |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `width`（2048）、`height`（2048）、`batch_size`（1） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![EmptyHiDreamO1LatentImage 端口与连线示意](/svg/EmptyHiDreamO1LatentImage.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
