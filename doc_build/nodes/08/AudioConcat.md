> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 音频拼接（AudioConcat）

<div class="node-meta"><code>AudioConcat</code><span>audio</span><span>角色：音频处理</span><span class="star">★ 常用节点</span></div>

AudioConcat 节点通过拼接两个音频输入来合并它们。该节点接收两个音频输入，并按照您指定的顺序连接它们，可以将第二个音频放置在第一个音频之前或之后。节点会自动处理不同的音频格式，将单声道音频转换为立体声，并匹配两个输入之间的采样率。

## 参数

| 参数          | 类型         | 默认 / 范围      | 说明     |
| ----------- | ---------- | ------------ | ------ |
| `audio1`    | AUDIO · 音频 | —（连线输入）      | 第一路音频。 |
| `audio2`    | AUDIO · 音频 | —（连线输入）      | 第二路音频。 |
| `direction` | COMBO      | after、before | —      |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| AUDIO | AUDIO | 音频 |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：接在 LoadAudio / 音频解码之后，输出接 SaveAudio 或 CreateVideo 的音轨口。

## 使用案例

属于「音频处理」类节点，向下游提供音频数据。从 `audio1`、`audio2`、`direction`（after） 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![AudioConcat 端口与连线示意](/svg/AudioConcat.svg)

## 同类节点

[音频调整音量](/nodes/08/AudioAdjustVolume.md) · [音频合并](/nodes/08/AudioMerge.md) · [空音频](/nodes/08/EmptyAudio.md) · [音频通道合并](/nodes/08/JoinAudioChannels.md) · [加载音频](/nodes/08/LoadAudio.md) · [预览音频](/nodes/08/PreviewAudio.md) · [保存音频](/nodes/08/SaveAudio.md) · [分离音频通道](/nodes/08/SplitAudioChannels.md) · [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md) · [录制音频](/nodes/08/RecordAudio.md) · [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md) · [保存音频 (MP3)](/nodes/08/SaveAudioMP3.md)
