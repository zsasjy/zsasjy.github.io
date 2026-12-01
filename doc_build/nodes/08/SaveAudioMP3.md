> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存音频 (MP3)（SaveAudioMP3）

<div class="node-meta"><code>SaveAudioMP3</code><span>audio</span><span>角色：输出落盘</span></div>

SaveAudioMP3 节点将音频数据保存为 MP3 文件。它接收音频输入，并使用可自定义的文件名和质量设置将其导出到输出目录，自动处理文件命名和 MP3 格式转换。**此节点已弃用，并可能在未来的版本中移除。**

## 参数

| 参数                | 类型         | 默认 / 范围      | 说明                              |
| ----------------- | ---------- | ------------ | ------------------------------- |
| `audio`           | AUDIO · 音频 | —（连线输入）      | 已保存为 MP3 文件的音频数据                |
| `filename_prefix` | STRING     | 文本           | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |
| `quality`         | COMBO      | V0、128k、320k | 0-100 或预设档位，越高体积越大。             |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| audio | AUDIO | 音频 |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：把 `audio` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供音频数据。从 `audio`、`filename_prefix`（audio/ComfyUI）、`quality`（V0） 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `SaveAudio`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveAudioMP3 端口与连线示意](/svg/SaveAudioMP3.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[音频调整音量](/nodes/08/AudioAdjustVolume.md) · [音频拼接](/nodes/08/AudioConcat.md) · [音频合并](/nodes/08/AudioMerge.md) · [空音频](/nodes/08/EmptyAudio.md) · [音频通道合并](/nodes/08/JoinAudioChannels.md) · [加载音频](/nodes/08/LoadAudio.md) · [预览音频](/nodes/08/PreviewAudio.md) · [保存音频](/nodes/08/SaveAudio.md) · [分离音频通道](/nodes/08/SplitAudioChannels.md) · [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md) · [录制音频](/nodes/08/RecordAudio.md) · [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md)
