> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 预览音频（PreviewAudio）

<div class="node-meta"><code>PreviewAudio</code><span>audio</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

Preview Audio 节点让你可以直接在 ComfyUI 中试听音频，而无需将其保存到输出目录。它接收音频输入，检查音频数据是否确实存在，然后通过界面中的预览播放器播放，同时将同一音频作为输出传递下去。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明                                       |
| ------- | ---------- | ------- | ---------------------------------------- |
| `audio` | AUDIO · 音频 | —（连线输入） | 从输入原样传递过来的音频数据，因此该节点可以放置在workflow 的中间环节。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| audio | AUDIO | 音频 |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：把 `audio` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供音频数据。从 `audio` 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `SaveAudio`。输出类型是 AUDIO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![PreviewAudio 端口与连线示意](/svg/PreviewAudio.svg)

## 同类节点

[音频调整音量](/nodes/08/AudioAdjustVolume.md) · [音频拼接](/nodes/08/AudioConcat.md) · [音频合并](/nodes/08/AudioMerge.md) · [空音频](/nodes/08/EmptyAudio.md) · [音频通道合并](/nodes/08/JoinAudioChannels.md) · [加载音频](/nodes/08/LoadAudio.md) · [保存音频](/nodes/08/SaveAudio.md) · [分离音频通道](/nodes/08/SplitAudioChannels.md) · [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md) · [录制音频](/nodes/08/RecordAudio.md) · [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md) · [保存音频 (MP3)](/nodes/08/SaveAudioMP3.md)
