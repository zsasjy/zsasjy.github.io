> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 录制音频（RecordAudio）

<div class="node-meta"><code>RecordAudio</code><span>audio</span><span>角色：音频处理</span></div>

RecordAudio 节点用于加载通过音频录制界面录制或选择的音频文件。它会处理音频文件，并将其转换为工作流中其他音频处理节点可用的波形格式。该节点会自动检测采样率，并准备好音频数据以供进一步处理。

## 参数

| 参数      | 类型           | 默认 / 范围 | 说明                 |
| ------- | ------------ | ------- | ------------------ |
| `audio` | AUDIO_RECORD | —（连线输入） | 包含波形和采样率信息的已处理音频数据 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| AUDIO | AUDIO | 音频 |

## 怎么接

- **上游**：LoadAudio / 音频 VAE 解码
- **下游**：SaveAudio / CreateVideo
- **接线**：接在 LoadAudio / 音频解码之后，输出接 SaveAudio 或 CreateVideo 的音轨口。

## 使用案例

属于「音频处理」类节点，向下游提供音频数据。从 `audio` 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![RecordAudio 端口与连线示意](/svg/RecordAudio.svg)

## 同类节点

[音频调整音量](/nodes/08/AudioAdjustVolume.md) · [音频拼接](/nodes/08/AudioConcat.md) · [音频合并](/nodes/08/AudioMerge.md) · [空音频](/nodes/08/EmptyAudio.md) · [音频通道合并](/nodes/08/JoinAudioChannels.md) · [加载音频](/nodes/08/LoadAudio.md) · [预览音频](/nodes/08/PreviewAudio.md) · [保存音频](/nodes/08/SaveAudio.md) · [分离音频通道](/nodes/08/SplitAudioChannels.md) · [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md) · [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md) · [保存音频 (MP3)](/nodes/08/SaveAudioMP3.md)
