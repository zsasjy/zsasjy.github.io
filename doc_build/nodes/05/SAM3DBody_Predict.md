> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 运行 SAM3D Body 预测（SAM3DBody_Predict）

<div class="node-meta"><code>SAM3DBody_Predict</code><span>image/detection</span><span>角色：功能节点</span></div>

SAM3D 人体预测在输入图像上运行 3D 人体和手部姿态估计，每帧可检测一个或多个人。可以提供跟踪数据或边界框来提高检测效果；如果两者均未提供，节点将回退到全帧单人体检测。

## 参数

| 参数                    | 类型                 | 默认 / 范围      | 说明                                                |
| --------------------- | ------------------ | ------------ | ------------------------------------------------- |
| `sam3d_body_model`    | SAM3D_BODY_MODEL   | —（连线输入）      | 用于预测的 SAM3D 身体模型。                                 |
| `image`               | IMAGE · 图像         | —（连线输入）      | 要执行身体预测的图像或图像批次。                                  |
| `run_hand_refinement` | BOOLEAN · 布尔       | true / false | 改进手部姿态，但会额外增加推理时间和内存使用。默认值：true。                  |
| `fov`                 | FLOAT              | 浮点数          | 垂直视场角（度）。影响预测的深度和绝对尺度。0 = 回退至约 53°（16:9）。默认值：0.0。 |
| `batch_size`          | INT                | 1 \~ 512     | 作为批次处理的最大人物裁剪数量。较大的值会使用更多 VRAM 以加快推理。默认值：64。      |
| `track_data`（选填）      | SAM3_TRACK_DATA    | —（连线输入）      | 来自 SAM3 视频跟踪的跟踪数据，多人检测时必需。                        |
| `bboxes`（选填）          | BOUNDING_BOX · 包围盒 | —（连线输入）      | 逐帧边界框，用于改善检测效果。可作为跟踪数据的替代方案。                      |

## 输出

| 输出            | 类型            | 说明            |
| ------------- | ------------- | ------------- |
| mhr_pose_data | MHR_POSE_DATA | MHR_POSE_DATA |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `sam3d_body_model`，输出 `mhr_pose_data`（MHR_POSE_DATA） 交给 同类型下游。

## 使用案例

从 `sam3d_body_model`、`image`、`run_hand_refinement`（True） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![SAM3DBody_Predict 端口与连线示意](/svg/SAM3DBody_Predict.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
