> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# WanMove坐标到轨道（WanMoveTracksFromCoords）

<div class="node-meta"><code>WanMoveTracksFromCoords</code><span>model/conditioning/wan/move</span><span>角色：跟踪轨迹</span></div>

WanMoveTracksFromCoords 节点根据 JSON 格式的坐标字符串创建运动轨迹。它将坐标数据转换为可供其他视频处理节点使用的轨迹格式，并且可以选择应用遮罩来控制轨迹随时间的可见性。

## 参数

| 参数                 | 类型        | 默认 / 范围 | 说明 |
| ------------------ | --------- | ------- | -- |
| `track_coords`（选填） | STRING    | 文本      | —  |
| `track_mask`（选填）   | MASK · 遮罩 | —（连线输入） | —  |

## 输出

| 输出           | 类型     | 说明     |
| ------------ | ------ | ------ |
| TRACKS       | TRACKS | TRACKS |
| track_length | INT    | 整数     |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / 分割检测
- **下游**：WanTrackToVideo / 可视化
- **接线**：输出轨迹数据，接 WanTrackToVideo / WanMoveVisualizeTracks，把运动路径变成视频控制信号。

## 使用案例

从 `track_coords`（\[]）、`track_mask` 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `WanTrackToVideo`。输出类型是 TRACKS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![WanMoveTracksFromCoords 端口与连线示意](/svg/WanMoveTracksFromCoords.svg)

## 同类节点

[生成轨道](/nodes/03/GenerateTracks.md) · [WanMove合并轨道](/nodes/03/WanMoveConcatTrack.md) · [WanMove轨道到视频](/nodes/03/WanMoveTrackToVideo.md) · [WanMove预览轨道](/nodes/03/WanMoveVisualizeTracks.md) · [WanTrack视频](/nodes/03/WanTrackToVideo.md)
