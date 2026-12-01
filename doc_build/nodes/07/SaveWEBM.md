> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存WEBM（SaveWEBM）

<div class="node-meta"><code>SaveWEBM</code><span>video</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

SaveWEBM 节点将一系列图像保存为 WEBM 视频文件。它接收多张输入图像，并使用 VP9 或 AV1 编解码器，按照可配置的质量设置和帧率将其编码为视频。生成的视频文件会保存到输出目录，并带有包括提示信息在内的元数据。

## 参数

| 参数                | 类型         | 默认 / 范围                | 说明                                               |
| ----------------- | ---------- | ---------------------- | ------------------------------------------------ |
| `images`          | IMAGE · 图像 | —（连线输入）                | 输入图像，在视频保存后原样传递。                                 |
| `filename_prefix` | STRING     | 文本                     | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。                  |
| `codec`           | COMBO      | vp9、av1                | h264 兼容性最好，prores 适合后期。                          |
| `fps`             | FLOAT      | 0.01 \~ 1000.0，步长 0.01 | 每秒帧数，决定视频播放速度与时长。                                |
| `crf`             | FLOAT      | 0 \~ 63.0，步长 1         | `crf` 越高，质量越低且文件越小；`crf` 越低，质量越高且文件越大（默认值：32.0）。 |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| images | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

属于「输出落盘」类节点，向下游提供图像数据。从 `images`、`filename_prefix`（ComfyUI）、`codec`（vp9、av1） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![SaveWEBM 端口与连线示意](/svg/SaveWEBM.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [创建视频](/nodes/07/CreateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存视频](/nodes/07/SaveVideo.md) · \[视频切片]\(/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
