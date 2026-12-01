> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空 MiniMax Music3 潜空间音频（EmptyMiniMaxMusic3LatentAudio）

<div class="node-meta"><code>EmptyMiniMaxMusic3LatentAudio</code><span>model/latent/minimax music</span><span>角色：潜空间创建</span></div>

此节点为 MiniMax Music3 模型创建一个空的（零填充）音频潜变量。它会将请求的秒数时长转换为对应的音频帧数，并生成大小正确的空白潜变量张量，可用作音乐生成的起点。

## 参数

| 参数           | 类型    | 默认 / 范围               | 说明                                                 |
| ------------ | ----- | --------------------- | -------------------------------------------------- |
| `seconds`    | FLOAT | 0.04 \~ 360.0，步长 0.04 | 音频潜变量的时长，单位为秒（默认值：120.0）。该值会转换为音频帧，并限制在模型支持的时长范围内。 |
| `batch_size` | INT   | 1 \~ 4096             | 在一个批次中生成的音频潜变量数量（默认值：1）。                           |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| LATENT | LATENT | 潜空间 |

## 怎么接

- **上游**：—
- **下游**：VAEDecode / 下一段采样
- **接线**：直接接 KSampler（或 SamplerCustom）的 `latent_image`，宽高就是最终出图分辨率；要批量出图就调 `batch_size`，想换比例就改宽高而不是后期裁剪。

## 使用案例

属于「潜空间创建」类节点，向下游提供潜空间数据，通常进采样器或解码器。从 `seconds`（120.0）、`batch_size`（1） 开始填就能跑起来。输出通常接 `VAEDecode`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![EmptyMiniMaxMusic3LatentAudio 端口与连线示意](/svg/EmptyMiniMaxMusic3LatentAudio.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
