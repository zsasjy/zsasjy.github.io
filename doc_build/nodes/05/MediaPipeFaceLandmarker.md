> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MediaPipe 人脸标记器（MediaPipeFaceLandmarker）

<div class="node-meta"><code>MediaPipeFaceLandmarker</code><span>image/detection</span><span>角色：包围盒</span></div>

使用 MediaPipe 的 BlazeFace 和 FaceMesh 模型检测图像中的人脸，并识别每张人脸上的 468 个面部特征点（关键点）。该节点还计算用于面部表情分析的 ARKit-52 混合变形系数。节点可批量处理多张图像，并输出每张检测到的人脸的特征点数据和边界框。

## 参数

| 参数                       | 类型                   | 默认 / 范围                    | 说明                                                                                                                                              |
| ------------------------ | -------------------- | -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `face_detection_model`   | FACE_DETECTION_MODEL | —（连线输入）                    | 用于特征点检测的 MediaPipe 人脸检测模型。                                                                                                                      |
| `image`                  | IMAGE · 图像           | —（连线输入）                    | 用于检测人脸的输入图像或图像批次。                                                                                                                               |
| `detector_variant`       | COMBO                | short、full、both            | 人脸检测器范围。`"short"` 针对近距离人脸（距相机约 2 米以内）进行了优化；`"full"` 覆盖更远/更小的人脸（最远约 5 米），但速度较慢。`"both"` 同时运行两种检测器，并保留每帧检测到人脸数量更多的结果（检测成本约增加一倍）。默认值：`"short"`。    |
| `num_faces`              | INT                  | 0 \~ 16                    | 每帧返回的最大人脸数量。0 表示无上限（返回所有检测到的人脸）。默认值：1。                                                                                                          |
| `min_confidence`         | FLOAT                | 0.0 \~ 1.0，步长 0.01         | BlazeFace 评分阈值。较低的值有助于捕捉较小或被遮挡的人脸。默认值：0.5。                                                                                                      |
| `missing_frame_fallback` | COMBO                | empty、previous、interpolate | 批次中检测失败时的逐帧处理行为。`"empty"` 使该帧无人脸数据。`"previous"` 复制最近一次成功的检测结果。`"interpolate"` 在相邻成功帧之间对特征点/边界框/混合变形进行线性插值。多人脸：通过贪心边界框中心最近邻算法跨帧配对。默认值：`"empty"`。 |

## 输出

| 输出             | 类型             | 说明             |
| -------------- | -------------- | -------------- |
| face_landmarks | FACE_LANDMARKS | FACE_LANDMARKS |
| bboxes         | BOUNDING_BOX   | 包围盒            |

## 怎么接

- **上游**：—（手动填坐标）
- **下游**：CropByBBoxes / DrawBBoxes / BBox 列表
- **接线**：输出包围盒，接 CropByBBoxes / DrawBBoxes / 局部处理节点，用来把「某块区域」参数化。

## 使用案例

从 `face_detection_model`、`image`、`detector_variant`（short） 开始填就能跑起来。输出通常接 `CropByBBoxes`。输出类型是 FACE_LANDMARKS，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MediaPipeFaceLandmarker 端口与连线示意](/svg/MediaPipeFaceLandmarker.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
