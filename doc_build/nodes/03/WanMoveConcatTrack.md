> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanMove合并轨道（WanMoveConcatTrack）

<div class="node-meta"><code>WanMoveConcatTrack</code><span>model/conditioning/wan/move</span><span>角色：跟踪轨迹</span></div>

WanMoveConcatTrack 节点将两组运动跟踪数据合并为一个更长的单一序列。它的工作原理是沿各自的维度拼接输入轨迹中的轨迹路径和可见性遮罩。如果只提供了一组轨迹输入，则直接将该数据原样传递出去。

## 参数

| 参数             | 类型     | 默认 / 范围 | 说明 |
| -------------- | ------ | ------- | -- |
| `tracks_1`     | TRACKS | —（连线输入） | —  |
| `tracks_2`（选填） | TRACKS | —（连线输入） | —  |

## 输出

| 输出     | 类型     | 说明     |
| ------ | ------ | ------ |
| TRACKS | TRACKS | TRACKS |

## 怎么接

- **上游**：SAM3_Track / GenerateTracks
- **下游**：WanTrackToVideo / 可视化
- **接线**：输出轨迹数据，接 WanTrackToVideo / WanMoveVisualizeTracks，把运动路径变成视频控制信号。

## 使用案例

从 `tracks_1` 开始填就能跑起来。典型接法：`SAM3_Track` → 本节点 → `WanTrackToVideo`。输出类型是 TRACKS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![WanMoveConcatTrack 端口与连线示意](/svg/WanMoveConcatTrack.svg)

## 同类节点

[生成轨道](/nodes/03/GenerateTracks.md) · [WanMove轨道到视频](/nodes/03/WanMoveTrackToVideo.md) · [WanMove坐标到轨道](/nodes/03/WanMoveTracksFromCoords.md) · [WanMove预览轨道](/nodes/03/WanMoveVisualizeTracks.md) · [WanTrack视频](/nodes/03/WanTrackToVideo.md)
