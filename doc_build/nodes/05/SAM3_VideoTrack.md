> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SAM3 视频跟踪（SAM3_VideoTrack）

<div class="node-meta"><code>SAM3_VideoTrack</code><span>image/detection</span><span>角色：功能节点</span></div>

使用 SAM3 基于记忆的跟踪器跨视频帧跟踪对象。此节点处理一系列视频帧，并在各帧之间保持对象身份；您可以使用初始掩码或文本提示来指定要跟踪的对象，还可以通过文本条件在跟踪过程中检测新对象。

## 参数

| 参数                    | 类型                | 默认 / 范围            | 说明                  |
| --------------------- | ----------------- | ------------------ | ------------------- |
| `images`              | IMAGE · 图像        | —（连线输入）            | IMAGE 张量批次，可一次处理多张。 |
| `model`               | MODEL · 扩散模型      | —（连线输入）            | 用于跟踪的 SAM3 模型       |
| `detection_threshold` | FLOAT             | 0.0 \~ 1.0，步长 0.01 | —                   |
| `max_objects`         | INT               | 0 \~ 64            | 随机/限制范围上界。          |
| `detect_interval`     | INT               | ≥ 1                | —                   |
| `initial_mask`（选填）    | MASK · 遮罩         | —（连线输入）            | —                   |
| `conditioning`（选填）    | CONDITIONING · 条件 | —（连线输入）            | 文本/图像编码后的条件张量。      |

## 输出

| 输出         | 类型              | 说明              |
| ---------- | --------------- | --------------- |
| track_data | SAM3_TRACK_DATA | SAM3_TRACK_DATA |

## 怎么接

- **上游**：LoadImage / VAEDecode
- **下游**：同类型下游
- **接线**：上游由 LoadImage / VAEDecode 提供 `images`，输出 `track_data`（SAM3_TRACK_DATA） 交给 同类型下游。

## 使用案例

从 `images`、`model`、`detection_threshold`（0.5） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `同类型下游`。输出类型是 SAM3_TRACK_DATA，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SAM3_VideoTrack 端口与连线示意](/svg/SAM3_VideoTrack.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md)
