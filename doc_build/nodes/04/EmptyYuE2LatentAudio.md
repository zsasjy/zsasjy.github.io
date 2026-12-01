> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空 YuE2 潜空间音频（EmptyYuE2LatentAudio）

<div class="node-meta"><code>EmptyYuE2LatentAudio</code><span>model/latent/yue2</span><span>角色：潜空间创建</span></div>

此节点为 YuE2 创建一个空音频 latent，其大小根据所选时长和批次数量确定。它会生成静默的占位音频数据，后续节点可在音频生成过程中填充这些数据。

## 参数

| 参数           | 类型    | 默认 / 范围                | 说明                                                         |
| ------------ | ----- | ---------------------- | ---------------------------------------------------------- |
| `seconds`    | FLOAT | 0.04 \~ 1000.0，步长 0.04 | 要创建的音频 latent 的长度，以秒为单位（默认：120.0）。latent 帧数根据此值计算，最少为 1 帧。 |
| `batch_size` | INT   | 1 \~ 4096              | 在一个批次中创建的音频 latent 数量（默认：1）。                               |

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

![EmptyYuE2LatentAudio 端口与连线示意](/svg/EmptyYuE2LatentAudio.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。
