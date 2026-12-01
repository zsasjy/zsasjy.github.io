> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanDancerEncodeAudio（WanDancerEncodeAudio）

<div class="node-meta"><code>WanDancerEncodeAudio</code><span>model/conditioning/wan/dancer</span><span>角色：文本工具</span></div>

此节点分析音频片段，并将其转换为一组可指导视频生成模型的特征。它会估算速度和节拍，提取梅尔频谱图、MFCC、色度和起始特征，然后将它们与计算出的帧率一起打包，以实现同步。

## 参数

| 参数                   | 类型         | 默认 / 范围             | 说明             |
| -------------------- | ---------- | ------------------- | -------------- |
| `audio`              | AUDIO · 音频 | —（连线输入）             | AUDIO 波形数据。    |
| `video_frames`       | INT        | 1 \~ 16384，步长 4     | 视频对象，含帧序列与音频轨。 |
| `audio_inject_scale` | FLOAT      | 0.0 \~ 10.0，步长 0.01 | AUDIO 波形数据。    |

## 输出

| 输出                   | 类型                   | 说明                   |
| -------------------- | -------------------- | -------------------- |
| audio_encoder_output | AUDIO_ENCODER_OUTPUT | AUDIO_ENCODER_OUTPUT |
| fps_string           | STRING               | 文本                   |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `audio`、`video_frames`（149）、`audio_inject_scale`（1.0） 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `CLIPTextEncode.text`。输出类型是 AUDIO_ENCODER_OUTPUT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![WanDancerEncodeAudio 端口与连线示意](/svg/WanDancerEncodeAudio.svg)

## 同类节点

[WanDancerVideo](/nodes/03/WanDancerVideo.md)
