> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SDPoseKeypointExtractor（SDPoseKeypointExtractor）

<div class="node-meta"><code>SDPoseKeypointExtractor</code><span>image/detection</span><span>角色：功能节点</span></div>

此节点使用SDPose模型从输入图像中检测人体姿态关键点。它可以处理完整图像或由边界框定义的特定区域，并以OpenPose格式输出检测到的关键点，其中包含每个人的坐标以及每个关键点的置信度分数。

## 参数

| 参数           | 类型                 | 默认 / 范围    | 说明                                                        |
| ------------ | ------------------ | ---------- | --------------------------------------------------------- |
| `model`      | MODEL · 扩散模型       | —（连线输入）    | 用于关键点检测的SDPose模型。必须是一个具有`heatmap_head`属性的模型，具体来自SDPose仓库。 |
| `vae`        | VAE · 自编码器         | —（连线输入）    | 用于将输入图像编码到潜在空间以进行处理的VAE模型。                                |
| `image`      | IMAGE · 图像         | —（连线输入）    | 用于提取姿态关键点的输入图像或图像批次。                                      |
| `batch_size` | INT                | 1 \~ 10000 | 在全图像模式下（即未提供`bboxes`时）一次处理的图像数量。这可以加快处理速度。（默认值：16）        |
| `bboxes`（选填） | BOUNDING_BOX · 包围盒 | —（连线输入）    | 可选边界框，用于更精确的检测。多人检测时需要。如果提供，节点将从每个指定区域提取关键点。              |

## 输出

| 输出        | 类型            | 说明            |
| --------- | ------------- | ------------- |
| keypoints | POSE_KEYPOINT | POSE_KEYPOINT |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：同类型下游
- **接线**：上游由 CheckpointLoaderSimple / UNETLoader 提供 `model`，输出 `keypoints`（POSE_KEYPOINT） 交给 同类型下游。

## 使用案例

从 `model`、`vae`、`image` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `同类型下游`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![SDPoseKeypointExtractor 端口与连线示意](/svg/SDPoseKeypointExtractor.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md)
