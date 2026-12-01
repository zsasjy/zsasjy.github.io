> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanMove预览轨道（WanMoveVisualizeTracks）

<div class="node-meta"><code>WanMoveVisualizeTracks</code><span>model/conditioning/wan/move</span><span>角色：图像处理</span></div>

WanMoveVisualizeTracks 节点将运动跟踪数据叠加到一系列图像或视频帧上。它会绘制被跟踪点的可视化表示，包括其运动路径和当前位置，使运动数据可见且更易于分析。

## 参数

| 参数                | 类型         | 默认 / 范围            | 说明                  |
| ----------------- | ---------- | ------------------ | ------------------- |
| `images`          | IMAGE · 图像 | —（连线输入）            | IMAGE 张量批次，可一次处理多张。 |
| `line_resolution` | INT        | 1 \~ 1024          | —                   |
| `circle_size`     | INT        | 1 \~ 128           | —                   |
| `opacity`         | FLOAT      | 0.0 \~ 1.0，步长 0.01 | 0-1，作为图层叠加时的透明度。    |
| `line_width`      | INT        | 1 \~ 128           | —                   |
| `tracks`（选填）      | TRACKS     | —（连线输入）            | —                   |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `images`、`line_resolution`（24）、`circle_size`（12） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![WanMoveVisualizeTracks 端口与连线示意](/svg/WanMoveVisualizeTracks.svg)

## 同类节点

[生成轨道](/nodes/03/GenerateTracks.md) · [WanMove合并轨道](/nodes/03/WanMoveConcatTrack.md) · [WanMove轨道到视频](/nodes/03/WanMoveTrackToVideo.md) · [WanMove坐标到轨道](/nodes/03/WanMoveTracksFromCoords.md) · [WanTrack视频](/nodes/03/WanTrackToVideo.md)
