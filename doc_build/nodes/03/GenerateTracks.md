> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 生成轨道（GenerateTracks）

<div class="node-meta"><code>GenerateTracks</code><span>model/conditioning/wan/move</span><span>角色：跟踪轨迹</span></div>

`GenerateTracks` 节点为视频生成创建多条平行的运动路径（轨道）。它定义一条从起始位置到结束位置的主路径，然后生成一组与该路径平行的轨道，均匀间隔。您可以控制路径的形状（直线或贝塞尔曲线）、沿路径移动的速度以及轨道在哪些帧中可见。

## 参数

| 参数               | 类型           | 默认 / 范围                                    | 说明                                           |
| ---------------- | ------------ | ------------------------------------------ | -------------------------------------------- |
| `width`          | INT          | 16 \~ 4096，步长 16                           | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。 |
| `height`         | INT          | 16 \~ 4096，步长 16                           | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。         |
| `start_x`        | FLOAT        | 0.0 \~ 1.0，步长 0.01                         | 区间起始，可为负。                                    |
| `start_y`        | FLOAT        | 0.0 \~ 1.0，步长 0.01                         | 区间起始，可为负。                                    |
| `end_x`          | FLOAT        | 0.0 \~ 1.0，步长 0.01                         | 区间结束，不含。                                     |
| `end_y`          | FLOAT        | 0.0 \~ 1.0，步长 0.01                         | 区间结束，不含。                                     |
| `num_frames`     | INT          | 1 \~ 1024                                  | —                                            |
| `num_tracks`     | INT          | 1 \~ 100                                   | —                                            |
| `track_spread`   | FLOAT        | 0.0 \~ 1.0，步长 0.001                        | —                                            |
| `bezier`         | BOOLEAN · 布尔 | true / false                               | —                                            |
| `mid_x`          | FLOAT        | 0.0 \~ 1.0，步长 0.01                         | —                                            |
| `mid_y`          | FLOAT        | 0.0 \~ 1.0，步长 0.01                         | —                                            |
| `interpolation`  | COMBO        | linear、ease_in、ease_out、ease_in_out …共 5 项 | —                                            |
| `track_mask`（选填） | MASK · 遮罩    | —（连线输入）                                    | —                                            |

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

从 `width`（832）、`height`（480）、`start_x`（0.0） 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `WanTrackToVideo`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![GenerateTracks 端口与连线示意](/svg/GenerateTracks.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[WanMove合并轨道](/nodes/03/WanMoveConcatTrack.md) · [WanMove轨道到视频](/nodes/03/WanMoveTrackToVideo.md) · [WanMove坐标到轨道](/nodes/03/WanMoveTracksFromCoords.md) · [WanMove预览轨道](/nodes/03/WanMoveVisualizeTracks.md) · [WanTrack视频](/nodes/03/WanTrackToVideo.md)
