> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 平滑处理 SAM3D Body 姿态数据（SAM3DBody_Smooth）

<div class="node-meta"><code>SAM3DBody_Smooth</code><span>image/detection</span><span>角色：功能节点</span></div>

平滑 SAM3D 身体姿态数据（Smooth SAM3D Body Pose Data）节点通过随时间对运动进行平均，减少一系列 3D 身体姿态中的帧间抖动。相机与外观数据会被完全平滑，而当主体快速旋转时，网格几何体的平滑程度会更低，因此快速旋转不会被抹平。

## 参数

| 参数                           | 类型            | 默认 / 范围            | 说明                           |
| ---------------------------- | ------------- | ------------------ | ---------------------------- |
| `mhr_pose_data`              | MHR_POSE_DATA | —（连线输入）            | 经过平滑处理的 MHR 姿态数据序列，其帧间抖动已减少。 |
| `strength`                   | FLOAT         | 0.0 \~ 1.0，步长 0.05 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。  |
| `method`                     | COMBO         | gaussian、savgol    | —                            |
| `window`                     | INT           | 1 \~ 51，步长 2       | —                            |
| `rotation_threshold_degrees` | FLOAT         | 0.0 \~ 90.0，步长 1.0 | 顺时针为正，单位度。                   |

## 输出

| 输出            | 类型            | 说明            |
| ------------- | ------------- | ------------- |
| mhr_pose_data | MHR_POSE_DATA | MHR_POSE_DATA |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `mhr_pose_data`，输出 `mhr_pose_data`（MHR_POSE_DATA） 交给 同类型下游。

## 使用案例

从 `mhr_pose_data`、`strength`（1.0）、`method`（savgol） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 MHR_POSE_DATA，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SAM3DBody_Smooth 端口与连线示意](/svg/SAM3DBody_Smooth.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
