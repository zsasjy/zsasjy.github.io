> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空 MiniMax H3 AV 潜空间（EmptyMiniMaxH3LatentAV）

<div class="node-meta"><code>EmptyMiniMaxH3LatentAV</code><span>model/latent/minimax</span><span>角色：潜空间创建</span></div>

此节点为 MiniMax H3 模型创建一个同时包含视频和音频信息的空 latent。您可以定义内容的宽度、高度和长度，节点会生成一个空白 latent，供模型作为生成的起点。时长（长度）会自动向上调整，以适配模型在 24 fps 下所需的 17k+5 帧网格。

## 参数

| 参数       | 类型  | 默认 / 范围           | 说明                                           |
| -------- | --- | ----------------- | -------------------------------------------- |
| `width`  | INT | 32 \~ 16384，步长 32 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height` | INT | 32 \~ 16384，步长 32 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `length` | INT | 5 \~ 3600，步长 17   | 视频模型生成的总帧数，需满足模型帧数约束（如 4n+1）。                |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `width`（1344）、`height`（768）、`length`（124） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![EmptyMiniMaxH3LatentAV 端口与连线示意](/svg/EmptyMiniMaxH3LatentAV.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
