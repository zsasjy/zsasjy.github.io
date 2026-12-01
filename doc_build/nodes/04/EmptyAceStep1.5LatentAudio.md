> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# EmptyAceStep1.5LatentAudio（EmptyAceStep1.5LatentAudio）

<div class="node-meta"><code>EmptyAceStep1.5LatentAudio</code><span>model/latent/ace</span><span>角色：潜空间创建</span></div>

Empty Ace Step 1.5 Latent Audio 节点会为音频生成工作流创建一个空的（静音）音频 latent 张量。它会构建一个包含 64 个通道的 latent，其时序长度根据所请求的时长计算得出，并将其标记为音频数据，以供下游音频节点使用。

## 参数

| 参数           | 类型    | 默认 / 范围               | 说明                                                                             |
| ------------ | ----- | --------------------- | ------------------------------------------------------------------------------ |
| `seconds`    | FLOAT | 1.0 \~ 1000.0，步长 0.01 | 要生成的音频时长，以秒为单位（默认值：120.0）。latent 长度按 `seconds * 48000 / 1920` 计算，并四舍五入到最接近的整数。 |
| `batch_size` | INT   | 1 \~ 4096             | 批次中 latent 图像的数量（默认值：1）。                                                       |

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

![EmptyAceStep1.5LatentAudio 端口与连线示意](/svg/EmptyAceStep1.5LatentAudio.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[空Latent音频（AceStep）](/nodes/04/EmptyAceStepLatentAudio.md)
