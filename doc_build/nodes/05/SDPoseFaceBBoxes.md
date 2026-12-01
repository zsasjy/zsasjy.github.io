> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SDPoseFaceBBoxes（SDPoseFaceBBoxes）

<div class="node-meta"><code>SDPoseFaceBBoxes</code><span>image/detection</span><span>角色：包围盒</span></div>

SDPoseFaceBBoxes 节点处理姿态关键点数据，用于检测并生成人脸周围的边界框。它会分析每一帧中每个人的二维面部关键点，基于这些点计算边界框，并可调整框的大小和形状。生成的边界框格式与 SDPose 工作流中的其他节点（如 SDPoseKeypointExtractor）兼容。

## 参数

| 参数             | 类型            | 默认 / 范围            | 说明                                     |
| -------------- | ------------- | ------------------ | -------------------------------------- |
| `keypoints`    | POSE_KEYPOINT | —（连线输入）            | 包含每帧检测到的人体及其身体/面部关键点信息的姿态关键点数据。        |
| `scale`        | FLOAT         | 1.0 \~ 10.0，步长 0.1 | 每个检测到人脸周围边界框面积的乘数。值越大，生成的框越大。（默认值：1.5） |
| `force_square` | BOOLEAN · 布尔  | true / false       | 扩展较短的边界框轴，使裁剪区域始终为正方形。（默认值：True）       |

## 输出

| 输出     | 类型           | 说明  |
| ------ | ------------ | --- |
| bboxes | BOUNDING_BOX | 包围盒 |

## 怎么接

- **上游**：—（手动填坐标）
- **下游**：CropByBBoxes / DrawBBoxes / BBox 列表
- **接线**：输出包围盒，接 CropByBBoxes / DrawBBoxes / 局部处理节点，用来把「某块区域」参数化。

## 使用案例

从 `keypoints`、`scale`（1.5）、`force_square`（True） 开始填就能跑起来。输出通常接 `CropByBBoxes`。输出类型是 BOUNDING_BOX，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SDPoseFaceBBoxes 端口与连线示意](/svg/SDPoseFaceBBoxes.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md)
