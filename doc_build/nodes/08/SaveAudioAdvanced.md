> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存音频（高级）（SaveAudioAdvanced）

<div class="node-meta"><code>SaveAudioAdvanced</code><span>audio</span><span>角色：输出落盘</span></div>

将输入音频保存到你的 ComfyUI 输出目录。此节点允许你以多种格式导出音频，包括 FLAC、MP3 和 Opus，并可配置质量设置。 ### 通用输入

## 参数

| 参数                | 类型                    | 默认 / 范围 | 说明                                                            |
| ----------------- | --------------------- | ------- | ------------------------------------------------------------- |
| `audio`           | AUDIO · 音频            | —（连线输入） | 输入音频，在保存后原样传递。                                                |
| `filename_prefix` | STRING                | 文本      | 要保存文件的前缀。可包含格式化标记，如 `%date:yyyy-MM-dd%`。（默认值："audio/ComfyUI"） |
| `format`          | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | 保存音频时使用的文件格式。                                                 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| audio | AUDIO | 音频 |

## 怎么接

- **上游**：LoadAudio / VAEDecodeAudio
- **下游**：SaveAudio / CreateVideo
- **接线**：把 `audio` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供音频数据。从 `audio`、`filename_prefix`（audio/ComfyUI）、`format` 开始填就能跑起来。典型接法：`LoadAudio` → 本节点 → `SaveAudio`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveAudioAdvanced 端口与连线示意](/svg/SaveAudioAdvanced.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[音频调整音量](/nodes/08/AudioAdjustVolume.md) · [音频拼接](/nodes/08/AudioConcat.md) · [音频合并](/nodes/08/AudioMerge.md) · [空音频](/nodes/08/EmptyAudio.md) · [音频通道合并](/nodes/08/JoinAudioChannels.md) · [加载音频](/nodes/08/LoadAudio.md) · [预览音频](/nodes/08/PreviewAudio.md) · [保存音频](/nodes/08/SaveAudio.md) · [分离音频通道](/nodes/08/SplitAudioChannels.md) · [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md) · [录制音频](/nodes/08/RecordAudio.md) · [保存音频 (MP3)](/nodes/08/SaveAudioMP3.md)
