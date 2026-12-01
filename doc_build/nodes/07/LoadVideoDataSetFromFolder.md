> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载视频（来自文件夹）（LoadVideoDataSetFromFolder）

<div class="node-meta"><code>LoadVideoDataSetFromFolder</code><span>video</span><span>角色：视频处理</span></div>

从 ComfyUI 输入目录中的选定文件夹加载视频数据集，并将其作为惰性视频引用列表返回。此节点加载视频数据集：仅当另一个节点实际需要时才会解码帧。支持的格式为 MP4、AVI、MOV、WEBM、MKV 和 FLV。

## 参数

| 参数       | 类型    | 默认 / 范围 | 说明 |
| -------- | ----- | ------- | -- |
| `folder` | COMBO | 3d      | —  |

## 输出

| 输出     | 类型    | 说明 |
| ------ | ----- | -- |
| videos | VIDEO | 视频 |

## 怎么接

- **上游**：VAEDecode（逐帧）/ LoadVideo
- **下游**：SaveVideo
- **接线**：输出 VIDEO 交给 SaveVideo；上游通常是 LoadVideo 或视频合成节点。

## 使用案例

属于「视频处理」类节点，向下游提供视频对象。从 `folder`（3d） 开始填就能跑起来。典型接法：`VAEDecode（逐帧）` → 本节点 → `SaveVideo`。输出类型是 VIDEO，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoadVideoDataSetFromFolder 端口与连线示意](/svg/LoadVideoDataSetFromFolder.svg)

## 同类节点

[ConcatenateVideo](/nodes/07/ConcatenateVideo.md) · [创建视频](/nodes/07/CreateVideo.md) · [帧插值](/nodes/07/FrameInterpolate.md) · [获取视频元素](/nodes/07/GetVideoComponents.md) · [加载视频](/nodes/07/LoadVideo.md) · [保存视频](/nodes/07/SaveVideo.md) · [保存WEBM](/nodes/07/SaveWEBM.md) · \[视频切片]\(/nodes/07/Video Slice) · [采样视频帧](/nodes/07/VideoFrameSample.md) · [加载视频-文本（来自文件夹）](/nodes/07/LoadVideoTextDataSetFromFolder.md) · [裁剪视频](/nodes/07/VideoCrop.md) · [修剪视频（高级）](/nodes/07/VideoTrim.md)
