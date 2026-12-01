> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 空音频（EmptyAudio）

<div class="node-meta"><code>EmptyAudio</code><span>audio</span><span>角色：音频处理</span><span class="star">★ 常用节点</span></div>

EmptyAudio 节点生成一段指定时长、采样率和声道配置的静音音频片段。它创建一个全零波形，在给定时长内产生完全静音。此节点适用于创建占位音频或在音频工作流中生成静音片段。

## 参数

| 参数            | 类型    | 默认 / 范围                             | 说明 |
| ------------- | ----- | ----------------------------------- | -- |
| `duration`    | FLOAT | 0.0 \~ 18446744073709551615，步长 0.01 | —  |
| `sample_rate` | INT   | 1 \~ 192000                         | —  |
| `channels`    | INT   | 1 \~ 2                              | —  |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| AUDIO | AUDIO | 音频 |

## 怎么接

- **上游**：LoadAudio / 音频 VAE 解码
- **下游**：SaveAudio / CreateVideo
- **接线**：接在 LoadAudio / 音频解码之后，输出接 SaveAudio 或 CreateVideo 的音轨口。

## 使用案例

属于「音频处理」类节点，向下游提供音频数据。从 `duration`（60.0）、`sample_rate`（44100）、`channels`（2） 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![EmptyAudio 端口与连线示意](/svg/EmptyAudio.svg)

## 同类节点

[音频调整音量](/nodes/08/AudioAdjustVolume.md) · [音频拼接](/nodes/08/AudioConcat.md) · [音频合并](/nodes/08/AudioMerge.md) · [音频通道合并](/nodes/08/JoinAudioChannels.md) · [加载音频](/nodes/08/LoadAudio.md) · [预览音频](/nodes/08/PreviewAudio.md) · [保存音频](/nodes/08/SaveAudio.md) · [分离音频通道](/nodes/08/SplitAudioChannels.md) · [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md) · [录制音频](/nodes/08/RecordAudio.md) · [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md) · [保存音频 (MP3)](/nodes/08/SaveAudioMP3.md)
