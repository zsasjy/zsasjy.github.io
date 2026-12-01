> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 视频切片（Video Slice）

<div class="node-meta"><code>Video Slice</code><span>video</span><span>角色：视频处理</span><span class="star">★ 常用节点</span></div>

视频切片节点允许您从视频中提取特定片段。您可以定义开始时间和持续时间来裁剪视频，或者直接跳过开头帧。如果请求的持续时间超过剩余视频长度，该节点可以返回可用部分或引发错误。

## 参数

| 参数                | 类型           | 默认 / 范围                        | 说明        |
| ----------------- | ------------ | ------------------------------ | --------- |
| `video`           | VIDEO · 视频   | —（连线输入）                        | 裁剪后的视频片段。 |
| `start_time`      | FLOAT        | -100000.0 \~ 100000.0，步长 0.001 | 裁切起点，单位秒。 |
| `duration`        | FLOAT        | 浮点数                            | —         |
| `strict_duration` | BOOLEAN · 布尔 | true / false                   | —         |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| VIDEO | VIDEO | 视频 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：SaveVideo
- **接线**：输出 VIDEO 交给 SaveVideo；上游通常是 LoadVideo 或视频合成节点。

## 使用案例

属于「视频处理」类节点，向下游提供视频对象。从 `video`、`start_time`（0.0）、`duration`（0.0） 开始填就能跑起来。典型接法：`LoadVideo` → 本节点 → `SaveVideo`。输出类型是 VIDEO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

!\[Video Slice 端口与连线示意]\(/svg/Video Slice.svg)

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [创建视频](/nodes/07/CreateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存视频](/nodes/07/SaveVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
