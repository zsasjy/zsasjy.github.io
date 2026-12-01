> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 渲染 Splat（RenderSplat）

<div class="node-meta"><code>RenderSplat</code><span>3d/splat</span><span>角色：图像处理</span></div>

使用各向异性EWA光栅化器将高斯泼溅渲染为图像，该光栅化器采用定向椭圆泼溅、抗锯齿和从前到后的深度排序渲染。相机来自 `camera_info` 输入，或者您可以将其留空以自动框选泼溅。将帧数设置为大于1，可生成用于输入视频节点的转盘批量图像。

## 参数

| 参数                  | 类型            | 默认 / 范围                 | 说明                                                             |
| ------------------- | ------------- | ----------------------- | -------------------------------------------------------------- |
| `splat`             | SPLAT · 高斯泼溅  | —（连线输入）                 | 要渲染的高斯泼溅数据                                                     |
| `width`             | INT           | 64 \~ 2048，步长 8         | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。                   |
| `height`            | INT           | 64 \~ 2048，步长 8         | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                           |
| `frames`            | INT           | -240 \~ 240             | 视频帧批次。                                                         |
| `splat_scale`       | FLOAT         | 0.1 \~ 5.0，步长 0.05      | SPLAT 点云，用于实时渲染。                                               |
| `sharpen`           | FLOAT         | 1.0 \~ 8.0，步长 0.5       | —                                                              |
| `headlight_shading` | FLOAT         | 0.0 \~ 3.0，步长 0.05      | —                                                              |
| `opacity_threshold` | FLOAT         | 0.0 \~ 1.0，步长 0.01      | 0-1，作为图层叠加时的透明度。                                               |
| `render_style`      | COMBO         | color、clay、depth、normal | —                                                              |
| `background`        | COLOR         | —（连线输入）                 | —                                                              |
| `bg_image`（选填）      | IMAGE · 图像    | —（连线输入）                 | —                                                              |
| `camera_info`（选填）   | LOAD3D_CAMERA | —（连线输入）                 | 用于渲染的相机。可来自 Load3D、Preview3D 或创建相机信息节点。如果为空，则从默认的 3/4 视角自动框选泼溅 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| image | IMAGE | 图像 |
| mask  | MASK  | 遮罩 |

## 怎么接

- **上游**：3D 重建 / File3DToSplat
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `splat`、`width`（1024）、`height`（1024） 开始填就能跑起来。典型接法：`3D 重建` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![RenderSplat 端口与连线示意](/svg/RenderSplat.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[获取 Splat](/nodes/11/File3DToSplat.md) · [获取 Splat 数量](/nodes/11/GetSplatCount.md) · [合并 Splats](/nodes/11/MergeSplat.md) · [创建 3D 文件（由 Splat）](/nodes/11/SplatToFile3D.md) · [从 Splat 提取网格](/nodes/11/SplatToMesh.md) · [变换 Splat](/nodes/11/TransformSplat.md)
