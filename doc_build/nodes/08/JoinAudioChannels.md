> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 音频通道合并（JoinAudioChannels）

<div class="node-meta"><code>JoinAudioChannels</code><span>audio</span><span>角色：音频处理</span><span class="star">★ 常用节点</span></div>

合并音频通道节点将两个独立的单声道音频输入合并为单个立体声音频输出。它接收左声道和右声道，确保它们具有兼容的采样率和长度，然后将它们合并为双声道音频波形。

## 参数

| 参数            | 类型         | 默认 / 范围 | 说明                     |
| ------------- | ---------- | ------- | ---------------------- |
| `audio_left`  | AUDIO · 音频 | —（连线输入） | 用作最终立体声音频中左声道的单声道音频数据。 |
| `audio_right` | AUDIO · 音频 | —（连线输入） | 用作最终立体声音频中右声道的单声道音频数据。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| audio | AUDIO | 音频 |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：接在 LoadAudio / 音频解码之后，输出接 SaveAudio 或 CreateVideo 的音轨口。

## 使用案例

属于「音频处理」类节点，向下游提供音频数据。从 `audio_left`、`audio_right` 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![JoinAudioChannels 端口与连线示意](/svg/JoinAudioChannels.svg)

## 同类节点

[音频调整音量](/nodes/08/AudioAdjustVolume.md) · [音频拼接](/nodes/08/AudioConcat.md) · [音频合并](/nodes/08/AudioMerge.md) · [空音频](/nodes/08/EmptyAudio.md) · [加载音频](/nodes/08/LoadAudio.md) · [预览音频](/nodes/08/PreviewAudio.md) · [保存音频](/nodes/08/SaveAudio.md) · [分离音频通道](/nodes/08/SplitAudioChannels.md) · [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md) · [录制音频](/nodes/08/RecordAudio.md) · [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md) · [保存音频 (MP3)](/nodes/08/SaveAudioMP3.md)
