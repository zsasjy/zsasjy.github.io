---
title: "修剪视频（高级）（VideoTrim）"
description: "工作流终点：把结果写盘并回传前端预览。"
sidebar: false
---

<div class="node-meta"><code>VideoTrim</code><span>video</span><span>角色：输出落盘</span></div>

此节点通过设置起始时间和时长，将视频剪切到选定的时间窗口。它还提供严格模式，当无法达到请求的时长时会引发错误。

## 参数

| 参数 | 类型 | 默认 / 范围 | 说明 |
| --- | --- | --- | --- |
| `video` | VIDEO · 视频 | —（连线输入） | 修剪后的视频。当修剪窗口为空（起始时间和时长均为 0）时，将原样返回原始视频。 |
| `trim` | VIDEO_EDIT | —（连线输入） | 使用起始/结束帧修剪窗口。该窗口会被转换为起始时间（从视频开始算起的秒数）和时长（秒）。当起始时间和时长均为 0 时，视频将不做任何修剪直接返回。 |
| `strict_duration` | BOOLEAN · 布尔 | true / false | 如果为 True，当无法满足指定时长时，将引发错误。（默认：False） |

## 输出

| 输出 | 类型 | 说明 |
| --- | --- | --- |
| VIDEO | VIDEO | 视频 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：SaveVideo
- **接线**：把 `VIDEO` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供视频对象。从 `video`、`trim`（&#123;'trim': &#123;'start_time': 0.0, 'duration': 0.0&#125;&#125;）、`strict_duration`（False） 开始填就能跑起来。典型接法：`LoadVideo` → 本节点 → `SaveVideo`。输出类型是 VIDEO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VideoTrim 端口与连线示意](/svg/VideoTrim.svg)

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo) · [创建视频](/nodes/07/CreateVideo) · [帧插值](/nodes/07/FrameInterpolate) · [获取视频元素](/nodes/07/GetVideoComponents) · [加载视频](/nodes/07/LoadVideo) · [保存视频](/nodes/07/SaveVideo) · [保存WEBM](/nodes/07/SaveWEBM) · [视频切片](/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder) · [裁剪视频](/nodes/07/VideoCrop)

