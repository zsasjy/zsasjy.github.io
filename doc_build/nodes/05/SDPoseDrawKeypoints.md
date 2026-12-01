> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SDPoseDrawKeypoints（SDPoseDrawKeypoints）

<div class="node-meta"><code>SDPoseDrawKeypoints</code><span>image/detection</span><span>角色：图像处理</span></div>

SDPoseDrawKeypoints 节点接收姿态估计数据（关键点）并将其绘制在空白画布上，形成可视化骨架。它允许你选择性绘制姿态的不同部分，如身体、头部、手部、面部和脚部，并支持自定义线条宽度和点的大小。生成的图像可用于可视化，或作为需要姿态图像的其他节点的输入。

## 参数

| 参数                | 类型            | 默认 / 范围            | 说明                                      |
| ----------------- | ------------- | ------------------ | --------------------------------------- |
| `keypoints`       | POSE_KEYPOINT | —（连线输入）            | 要绘制的姿态关键点数据。该数据通常来自姿态检测节点，可包含一帧或多帧。     |
| `draw_body`       | BOOLEAN · 布尔  | true / false       | 控制是否绘制主身体骨架（默认值：True）。                  |
| `draw_hands`      | BOOLEAN · 布尔  | true / false       | 控制是否绘制手部关键点（默认值：True）。                  |
| `draw_face`       | BOOLEAN · 布尔  | true / false       | 控制是否绘制面部关键点（默认值：True）。                  |
| `draw_feet`       | BOOLEAN · 布尔  | true / false       | 控制是否绘制脚部关键点（默认值：False）。                 |
| `stick_width`     | INT           | 1 \~ 10            | 用于绘制身体和头部骨架的线条宽度（默认值：4）。                |
| `face_point_size` | INT           | 1 \~ 10            | 用于绘制面部关键点的点大小（默认值：3）。                   |
| `score_threshold` | FLOAT         | 0.0 \~ 1.0，步长 0.01 | 关键点被绘制所需的最低置信度分数。低于此值的关键点将被忽略（默认值：0.3）。 |
| `draw_head`       | BOOLEAN · 布尔  | true / false       | —                                       |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `keypoints`、`draw_body`（True）、`draw_hands`（True） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SDPoseDrawKeypoints 端口与连线示意](/svg/SDPoseDrawKeypoints.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md)
