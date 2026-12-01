> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ConcatenateVideo（ConcatenateVideo）

<div class="node-meta"><code>ConcatenateVideo</code><span>video</span><span>角色：视频处理</span><span class="star">★ 常用节点</span></div>

将多个视频片段拼接为单个视频，并保持它们连接时的顺序。兼容的已编码输入会在不解码的情况下合并，并且可以提供可选的独立音轨来替换原始音频。

## 参数

| 参数                   | 类型                | 默认 / 范围       | 说明                                                                    |
| -------------------- | ----------------- | ------------- | --------------------------------------------------------------------- |
| `videos`             | COMFY_AUTOGROW_V3 | —（连线输入）       | 按输入顺序拼接的视频片段。连接 1 到 100 个视频；每个视频会显示为单独的输入槽，标记为 `video_1`、`video_2` 等。 |
| `codec`              | COMBO             | auto、h264、av1 | 用于编码视频张量的编解码器。自动模式使用 H.264；兼容的已编码输入保持不变。默认值："auto"                    |
| `complete_audio`（选填） | AUDIO · 音频        | —（连线输入）       | 可选的完整音轨，用于拼接后的视频。会覆盖输入视频携带的音频。                                        |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| VIDEO | VIDEO | 视频 |

## 怎么接

- **上游**：VAEDecode（逐帧）/ LoadVideo
- **下游**：SaveVideo
- **接线**：输出 VIDEO 交给 SaveVideo；上游通常是 LoadVideo 或视频合成节点。

## 使用案例

属于「视频处理」类节点，向下游提供视频对象。从 `videos`、`codec`（auto） 开始填就能跑起来。典型接法：`VAEDecode（逐帧）` → 本节点 → `SaveVideo`。输出类型是 VIDEO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![ConcatenateVideo 端口与连线示意](/svg/ConcatenateVideo.svg)

## 同类节点

[创建视频](/nodes/07/CreateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存视频](/nodes/07/SaveVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · \[视频切片]\(/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
