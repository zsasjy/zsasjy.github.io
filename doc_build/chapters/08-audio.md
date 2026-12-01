> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 08 音频

音频链路与图像同构：波形 → 编码 → 采样 → 解码 → 落盘。做视频配乐时，最后一步是把 AUDIO 接进 CreateVideo 的 audio 口，而不是各存各的。

## 关联工作流

### 音频生成与合成

![音频生成与合成](/svg/wf-audio.svg)

<p class="figcap">音频链路与图像同构：空音频潜空间 → 条件编码 → 采样 → 音频 VAE 解码 → 保存。做视频配乐时把解码结果接进 CreateVideo 的 audio 口即可。</p>

## 本章节点分布

| 分类      | 中文名 | 节点数 |
| ------- | --- | --- |
| `audio` | 音频  | 15  |

## 节点清单

### 音频

<span class="catpath">`audio` · 15 个</span>

| 节点                                                                                 | 角色   | 参数 | 输出            |
| ---------------------------------------------------------------------------------- | ---- | -- | ------------- |
| [音频调整音量](/nodes/08/AudioAdjustVolume.md) ★<br/><code>AudioAdjustVolume</code>      | 音频处理 | 2  | AUDIO         |
| [音频拼接](/nodes/08/AudioConcat.md) ★<br/><code>AudioConcat</code>                    | 音频处理 | 3  | AUDIO         |
| [音频均衡器（三段）](/nodes/08/AudioEqualizer3Band.md)<br/><code>AudioEqualizer3Band</code> | 音频处理 | 8  | AUDIO         |
| [音频合并](/nodes/08/AudioMerge.md) ★<br/><code>AudioMerge</code>                      | 音频处理 | 3  | AUDIO         |
| [空音频](/nodes/08/EmptyAudio.md) ★<br/><code>EmptyAudio</code>                       | 音频处理 | 3  | AUDIO         |
| [音频通道合并](/nodes/08/JoinAudioChannels.md) ★<br/><code>JoinAudioChannels</code>      | 音频处理 | 2  | AUDIO         |
| [加载音频](/nodes/08/LoadAudio.md) ★<br/><code>LoadAudio</code>                        | 音频处理 | 1  | AUDIO         |
| [预览音频](/nodes/08/PreviewAudio.md) ★<br/><code>PreviewAudio</code>                  | 输出落盘 | 1  | AUDIO         |
| [录制音频](/nodes/08/RecordAudio.md)<br/><code>RecordAudio</code>                      | 音频处理 | 1  | AUDIO         |
| [保存音频](/nodes/08/SaveAudio.md) ★<br/><code>SaveAudio</code>                        | 输出落盘 | 2  | AUDIO         |
| [保存音频（高级）](/nodes/08/SaveAudioAdvanced.md)<br/><code>SaveAudioAdvanced</code>      | 输出落盘 | 3  | AUDIO         |
| [保存音频 (MP3)](/nodes/08/SaveAudioMP3.md)<br/><code>SaveAudioMP3</code>              | 输出落盘 | 3  | AUDIO         |
| [保存音频 (Opus)](/nodes/08/SaveAudioOpus.md)<br/><code>SaveAudioOpus</code>           | 输出落盘 | 3  | AUDIO         |
| [分离音频通道](/nodes/08/SplitAudioChannels.md) ★<br/><code>SplitAudioChannels</code>    | 音频处理 | 1  | AUDIO / AUDIO |
| [修剪音频时长](/nodes/08/TrimAudioDuration.md)<br/><code>TrimAudioDuration</code>        | 音频处理 | 3  | AUDIO         |
