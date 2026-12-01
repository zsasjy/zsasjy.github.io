> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 裁剪视频（VideoCrop）

<div class="node-meta"><code>VideoCrop</code><span>video</span><span>角色：输出落盘</span></div>

此节点将视频裁剪到以像素定义的矩形区域，仅保留该矩形内的区域。它会保存裁剪结果的临时 MP4 预览，并输出裁剪后的视频。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明                                                                      |
| ------- | ---------- | ------- | ----------------------------------------------------------------------- |
| `video` | VIDEO · 视频 | —（连线输入） | 裁剪到所选矩形区域的视频。当裁剪宽度和高度为 0 时，输出为完整输入视频。裁剪结果还会保存为临时 MP4 文件，并显示为视频预览。       |
| `crop`  | VIDEO_EDIT | —（连线输入） | 以像素为单位的裁剪区域。宽度/高度为 0 时保留完整帧。裁剪矩形提供 `x`、`y`、`width` 和 `height` 值，默认均为 0。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| VIDEO | VIDEO | 视频 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：SaveVideo
- **接线**：把 `VIDEO` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供视频对象。从 `video`、`crop`（\{'crop': \{'x': 0, 'y': 0, 'width': 0, 'height': 0}}） 开始填就能跑起来。典型接法：`LoadVideo` → 本节点 → `SaveVideo`。输出类型是 VIDEO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![VideoCrop 端口与连线示意](/svg/VideoCrop.svg)

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [创建视频](/nodes/07/CreateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存视频](/nodes/07/SaveVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · \[视频切片]\(/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
