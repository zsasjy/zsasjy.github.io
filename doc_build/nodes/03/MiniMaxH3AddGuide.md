> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 为 MiniMax H3 添加引导（MiniMaxH3AddGuide）

<div class="node-meta"><code>MiniMaxH3AddGuide</code><span>model/conditioning/minimax</span><span>角色：条件修饰</span></div>

此节点可将图像、短片段、音频，或带音轨的片段锚定到 MiniMax H3 视频的任意帧。它会在所选帧索引处向条件数据添加引导关键帧，并且你可以串联多个此类节点，以在同一视频中锚定多个帧。

## 参数

| 参数              | 类型                | 默认 / 范围       | 说明                                                                           |
| --------------- | ----------------- | ------------- | ---------------------------------------------------------------------------- |
| `positive`      | CONDITIONING · 条件 | —（连线输入）       | 已添加引导关键帧的条件数据，包含解析后的帧索引，并在提供时包含编码后的图像或音频 latent。                             |
| `latent`        | LATENT · 潜空间      | —（连线输入）       | LATENT。                                                                      |
| `frame_idx`     | INT               | -9999 \~ 9999 | 要锚定图像或片段第一帧的帧索引。负值从视频末尾计数。（默认：0）                                             |
| `vae`（选填）       | VAE · 自编码器        | —（连线输入）       | 视频 VAE，在连接图像时需要。                                                             |
| `audio_vae`（选填） | VAE · 自编码器        | —（连线输入）       | 音频 VAE，在连接音频时需要。                                                             |
| `image`（选填）     | IMAGE · 图像        | —（连线输入）       | 要锚定的图像或视频帧。多帧批次会作为片段锚定，并裁剪到模型的有效片段长度：5、22、39...（17k + 5）帧。少于 5 帧的批次仅使用第一张图像。 |
| `audio`（选填）     | AUDIO · 音频        | —（连线输入）       | 要从同一帧索引开始锚定的音轨，会裁剪到视频的剩余时长。                                                  |

## 输出

| 输出       | 类型           | 说明 |
| -------- | ------------ | -- |
| positive | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`latent`、`frame_idx`（0） 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MiniMaxH3AddGuide 端口与连线示意](/svg/MiniMaxH3AddGuide.svg)

## 同类节点

[MiniMax H3 图像转视频](/nodes/03/MiniMaxH3ImageToVideo.md) · [MiniMax H3 参考转视频](/nodes/03/MiniMaxH3ReferenceToVideo.md)
