> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存视频（SaveVideo）

<div class="node-meta"><code>SaveVideo</code><span>video</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

Save Video 节点将输入视频保存到你的 ComfyUI 输出目录。你可以选择文件名前缀、容器格式、视频编解码器以及质量等编码选项。该节点使用计数器自动生成唯一文件名，并可将工作流元数据嵌入到保存的文件中。 ### 通用输入

## 参数

| 参数                | 类型                    | 默认 / 范围 | 说明                              |
| ----------------- | --------------------- | ------- | ------------------------------- |
| `video`           | VIDEO · 视频            | —（连线输入） | 输入视频，保持不变。                      |
| `filename_prefix` | STRING                | 文本      | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。 |
| `format`          | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | 编码容器与编码器组合，如 mp4/h264。          |
| `codec`（选填）       | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | h264 兼容性最好，prores 适合后期。         |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| video | VIDEO | 视频 |

## 怎么接

- **上游**：LoadVideo / CreateVideo
- **下游**：SaveVideo
- **接线**：把 `video` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

视频链路的终点。`video` 接 `CreateVideo` 的输出，`format` 选 `mp4`，`codec` 选 `h264`。

`filename_prefix` 默认 `video/ComfyUI`，会存到 `output/video/` 目录。

如果只接了 IMAGE 没接 VIDEO，这个节点会报类型不匹配 —— 中间必须过一次 `CreateVideo`。

## 端口与连线示意

![SaveVideo 端口与连线示意](/svg/SaveVideo.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [创建视频](/nodes/07/CreateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · \[视频切片]\(/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频（来自文件夹）](/nodes/07/LoadVideoDataSetFromFolder.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
