> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 帧插值（FrameInterpolate）

<div class="node-meta"><code>FrameInterpolate</code><span>video</span><span>角色：图像处理</span><span class="star">★ 常用节点</span></div>

Frame Interpolate 节点会在图像序列中的现有帧之间创建新帧，从而有效提高帧率。它使用 AI 模型预测中间帧的外观，可用于创建平滑的慢动作效果，或提升视频的流畅度。

## 参数

| 参数             | 类型           | 默认 / 范围 | 说明                  |
| -------------- | ------------ | ------- | ------------------- |
| `interp_model` | INTERP_MODEL | —（连线输入） | —                   |
| `images`       | IMAGE · 图像   | —（连线输入） | IMAGE 张量批次，可一次处理多张。 |
| `multiplier`   | INT          | 2 \~ 16 | 倍数放大/缩小系数。          |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `interp_model`、`images`、`multiplier`（2） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![FrameInterpolate 端口与连线示意](/svg/FrameInterpolate.svg)

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [创建视频](/nodes/07/CreateVideo.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存视频](/nodes/07/SaveVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · \[视频切片]\(/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
