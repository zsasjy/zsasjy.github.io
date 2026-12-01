> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 修剪音频时长（TrimAudioDuration）

<div class="node-meta"><code>TrimAudioDuration</code><span>audio</span><span>角色：音频处理</span></div>

TrimAudioDuration 节点允许您从音频文件中裁剪出特定的时间段。您可以指定裁剪的起始时间以及生成的音频片段的时长。该节点通过将时间值转换为音频帧位置，并提取音频波形中的相应部分来实现此功能。

## 参数

| 参数            | 类型         | 默认 / 范围                                               | 说明          |
| ------------- | ---------- | ----------------------------------------------------- | ----------- |
| `audio`       | AUDIO · 音频 | —（连线输入）                                               | AUDIO 波形数据。 |
| `start_index` | FLOAT      | -18446744073709551615 \~ 18446744073709551615，步长 0.01 | 区间起始，可为负。   |
| `duration`    | FLOAT      | 浮点数                                                   | —           |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| AUDIO | AUDIO | 音频 |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：接在 LoadAudio / 音频解码之后，输出接 SaveAudio 或 CreateVideo 的音轨口。

## 使用案例

属于「音频处理」类节点，向下游提供音频数据。从 `audio`、`start_index`（0.0）、`duration`（60.0） 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![TrimAudioDuration 端口与连线示意](/svg/TrimAudioDuration.svg)

## 同类节点

[音频调整音量](/nodes/08/AudioAdjustVolume.md) · [音频拼接](/nodes/08/AudioConcat.md) · [音频合并](/nodes/08/AudioMerge.md) · [空音频](/nodes/08/EmptyAudio.md) · [音频通道合并](/nodes/08/JoinAudioChannels.md) · [加载音频](/nodes/08/LoadAudio.md) · [预览音频](/nodes/08/PreviewAudio.md) · [保存音频](/nodes/08/SaveAudio.md) · [分离音频通道](/nodes/08/SplitAudioChannels.md) · [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md) · [录制音频](/nodes/08/RecordAudio.md) · [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md)
