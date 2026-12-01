> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 获取视频元素（GetVideoComponents）

<div class="node-meta"><code>GetVideoComponents</code><span>video</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

Get Video Components 节点从视频文件中提取所有主要元素。它将视频分离为单独的帧，提取音轨，并提供视频的帧率、位深度和色彩空间。这使你能够独立处理每个组件，以便进一步处理或分析。

## 参数

| 参数      | 类型         | 默认 / 范围 | 说明             |
| ------- | ---------- | ------- | -------------- |
| `video` | VIDEO · 视频 | —（连线输入） | 视频对象，含帧序列与音频轨。 |

## 输出

| 输出          | 类型    | 说明   |
| ----------- | ----- | ---- |
| images      | IMAGE | 图像   |
| audio       | AUDIO | 音频   |
| fps         | FLOAT | 浮点   |
| bit_depth   | COMBO | 下拉选项 |
| color_space | COMBO | 下拉选项 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `video` 开始填就能跑起来。典型接法：`LoadVideo` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![GetVideoComponents 端口与连线示意](/svg/GetVideoComponents.svg)

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [创建视频](/nodes/07/CreateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存视频](/nodes/07/SaveVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · \[视频切片]\(/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
