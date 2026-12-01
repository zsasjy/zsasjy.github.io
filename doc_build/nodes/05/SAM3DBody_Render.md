> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 渲染 3D 身体姿势（SAM3DBody_Render）

<div class="node-meta"><code>SAM3DBody_Render</code><span>image/detection</span><span>角色：图像处理</span></div>

使用可选样式将 3D 身体姿态数据渲染为图像。此节点可接受来自 SAM3D 身体追踪器（MHR）的姿态数据，或来自外部 Y-up 骨架（如 Kimodo）的姿态数据，并可将渲染结果合成到可选背景图像之上（未提供背景时则合成到黑色画布上）。可用的渲染样式包括：带阴影的 3D 网格、二值剪影、2D 与 3D OpenPose 风格骨架，以及 SCAIL 风格的身体胶囊。 ### 通用输入

## 参数

| 参数                | 类型                             | 默认 / 范围         | 说明                                                                                                                   |
| ----------------- | ------------------------------ | --------------- | -------------------------------------------------------------------------------------------------------------------- |
| `pose_data`       | MHR_POSE_DATA,KIMODO_POSE_DATA | —（连线输入）         | MHR 姿态数据，或外部 Y-up 骨架姿态数据（KimodoSample）。对于在其 `_skeleton_override` 中携带 OpenPose 关节映射的外部骨架（KimodoSample 即如此），所有渲染样式均可用。 |
| `width`           | INT                            | 0 \~ 16384，步长 8 | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。                                                                         |
| `height`          | INT                            | 0 \~ 16384，步长 8 | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                                                                                 |
| `render_style`    | COMFY_DYNAMICCOMBO_V3          | —（连线输入）         | —                                                                                                                    |
| `background`（选填）  | IMAGE · 图像                     | —（连线输入）         | —                                                                                                                    |
| `camera_info`（选填） | LOAD3D_CAMERA                  | —（连线输入）         | 机位、焦距、朝向。                                                                                                            |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| image | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `pose_data`、`width`（0）、`height`（0） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![SAM3DBody_Render 端口与连线示意](/svg/SAM3DBody_Render.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
