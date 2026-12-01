> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 音频均衡器（三段）（AudioEqualizer3Band）

<div class="node-meta"><code>AudioEqualizer3Band</code><span>audio</span><span>角色：音频处理</span></div>

音频均衡器（3 频段）节点允许您调整音频波形的低频、中频和高频。它应用三个独立的滤波器：用于低频的低架滤波器、用于中频的峰值滤波器和用于高频的高架滤波器。每个频段都可以通过增益、频率和带宽设置独立控制。

## 参数

| 参数             | 类型         | 默认 / 范围              | 说明          |
| -------------- | ---------- | -------------------- | ----------- |
| `audio`        | AUDIO · 音频 | —（连线输入）              | AUDIO 波形数据。 |
| `low_gain_dB`  | FLOAT      | -24.0 \~ 24.0，步长 0.1 | —           |
| `low_freq`     | INT        | 20 \~ 500            | —           |
| `mid_gain_dB`  | FLOAT      | -24.0 \~ 24.0，步长 0.1 | —           |
| `mid_freq`     | INT        | 200 \~ 4000          | —           |
| `mid_q`        | FLOAT      | 0.1 \~ 10.0，步长 0.1   | —           |
| `high_gain_dB` | FLOAT      | -24.0 \~ 24.0，步长 0.1 | —           |
| `high_freq`    | INT        | 1000 \~ 15000        | —           |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| AUDIO | AUDIO | 音频 |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：接在 LoadAudio / 音频解码之后，输出接 SaveAudio 或 CreateVideo 的音轨口。

## 使用案例

属于「音频处理」类节点，向下游提供音频数据。从 `audio`、`low_gain_dB`（0.0）、`low_freq`（100） 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![AudioEqualizer3Band 端口与连线示意](/svg/AudioEqualizer3Band.svg)

## 同类节点

[音频调整音量](/nodes/08/AudioAdjustVolume.md) · [音频拼接](/nodes/08/AudioConcat.md) · [音频合并](/nodes/08/AudioMerge.md) · [空音频](/nodes/08/EmptyAudio.md) · [音频通道合并](/nodes/08/JoinAudioChannels.md) · [加载音频](/nodes/08/LoadAudio.md) · [预览音频](/nodes/08/PreviewAudio.md) · [保存音频](/nodes/08/SaveAudio.md) · [分离音频通道](/nodes/08/SplitAudioChannels.md) · [录制音频](/nodes/08/RecordAudio.md) · [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md) · [保存音频 (MP3)](/nodes/08/SaveAudioMP3.md)
