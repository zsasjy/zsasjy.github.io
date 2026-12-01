> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载视频（LoadVideo）

<div class="node-meta"><code>LoadVideo</code><span>video</span><span>角色：视频处理</span><span class="star">★ 常用节点</span></div>

Load Video 节点从输入目录加载视频文件，并使其可在工作流中进行处理。它从指定的输入文件夹读取视频文件，并将其输出为可连接到其他视频处理节点的视频数据。

## 参数

| 参数     | 类型    | 默认 / 范围      | 说明 |
| ------ | ----- | ------------ | -- |
| `file` | COMBO | 文件/选项（运行时列出） | —  |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| VIDEO | VIDEO | 视频 |

## 怎么接

- **上游**：VAEDecode（逐帧）/ LoadVideo
- **下游**：SaveVideo
- **接线**：输出 VIDEO 交给 SaveVideo；上游通常是 LoadVideo 或视频合成节点。

## 使用案例

属于「视频处理」类节点，向下游提供视频对象。从 `file`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`VAEDecode（逐帧）` → 本节点 → `SaveVideo`。输出类型是 VIDEO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadVideo 端口与连线示意](/svg/LoadVideo.svg)

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [创建视频](/nodes/07/CreateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [保存视频](/nodes/07/SaveVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · \[视频切片]\(/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
