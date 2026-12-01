> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空Latent音频（AceStep）（EmptyAceStepLatentAudio）

<div class="node-meta"><code>EmptyAceStepLatentAudio</code><span>model/latent/ace</span><span>角色：潜空间创建</span></div>

Empty Ace Step 1.0 Latent Audio 节点为选定持续时间创建空的 latent 音频样本。它会填充一批静音（全零）音频 latent，其中长度根据 `seconds` 输入并使用音频处理参数计算得出。这通常用于初始化需要 latent 表示作为起点的音频工作流。

## 参数

| 参数           | 类型    | 默认 / 范围              | 说明                  |
| ------------ | ----- | -------------------- | ------------------- |
| `seconds`    | FLOAT | 1.0 \~ 1000.0，步长 0.1 | —                   |
| `batch_size` | INT   | 1 \~ 4096            | 一次生成的图片数量，显存占用线性增长。 |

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

![EmptyAceStepLatentAudio 端口与连线示意](/svg/EmptyAceStepLatentAudio.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[EmptyAceStep1.5LatentAudio](/nodes/04/EmptyAceStep1.5LatentAudio.md)
