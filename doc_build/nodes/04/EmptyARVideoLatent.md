> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# EmptyARVideoLatent（EmptyARVideoLatent）

<div class="node-meta"><code>EmptyARVideoLatent</code><span>model/latent/autoregressive</span><span>角色：潜空间创建</span></div>

EmptyARVideoLatent 节点用于为视频生成创建一个空白潜在表示。它使用指定的宽度、高度、帧数和批次大小构建一个全零张量，可用于初始化视频生成流程。

## 参数

| 参数           | 类型  | 默认 / 范围          | 说明                     |
| ------------ | --- | ---------------- | ---------------------- |
| `width`      | INT | 16 \~ 8192，步长 16 | 视频帧的宽度，以像素为单位（默认值：832） |
| `height`     | INT | 16 \~ 8192，步长 16 | 视频帧的高度，以像素为单位（默认值：480） |
| `length`     | INT | 1 \~ 1024，步长 4   | 视频中的帧数（默认值：81）         |
| `batch_size` | INT | 1 \~ 64          | 单批次中生成的视频数量（默认值：1）     |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `width`（832）、`height`（480）、`length`（81） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![EmptyARVideoLatent 端口与连线示意](/svg/EmptyARVideoLatent.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。
- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
