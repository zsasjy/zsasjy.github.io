> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SAM3 跟踪预览（SAM3_TrackPreview）

<div class="node-meta"><code>SAM3_TrackPreview</code><span>image/detection</span><span>角色：输出落盘</span></div>

此节点创建跟踪对象的视频预览，为每个跟踪对象绘制不同颜色的叠加层和数字标签。它不输出任何图像或视频张量，而是将生成的预览视频直接保存到临时文件中。

## 参数

| 参数           | 类型              | 默认 / 范围             | 说明                  |
| ------------ | --------------- | ------------------- | ------------------- |
| `track_data` | SAM3_TRACK_DATA | —（连线输入）             | —                   |
| `opacity`    | FLOAT           | 0.0 \~ 1.0，步长 0.05  | 0-1，作为图层叠加时的透明度。    |
| `fps`        | FLOAT           | 1.0 \~ 120.0，步长 1.0 | 每秒帧数，决定视频播放速度与时长。   |
| `images`（选填） | IMAGE · 图像      | —（连线输入）             | IMAGE 张量批次，可一次处理多张。 |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：VAEDecode / CreateVideo / SaveAudio
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「SAM3 跟踪预览」是链路末端节点，本身不再向下游输出。从 `track_data`、`opacity`（0.5）、`fps`（24.0） 开始填就能跑起来。典型上游是 `VAEDecode`。

## 端口与连线示意

![SAM3_TrackPreview 端口与连线示意](/svg/SAM3_TrackPreview.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
