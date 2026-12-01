> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# RT-DETR 检测（RTDETR_detect）

<div class="node-meta"><code>RTDETR_detect</code><span>image/detection</span><span>角色：包围盒</span></div>

RT-DETR Detect 节点使用 RT-DETR 模型对输入图像执行目标检测。该节点可识别物体，返回物体周围的边界框，并根据 COCO 数据集类别为其标注。你可以按置信度分数、物体类别筛选结果，并限制检测总数。

## 参数

| 参数               | 类型           | 默认 / 范围                        | 说明                                                       |
| ---------------- | ------------ | ------------------------------ | -------------------------------------------------------- |
| `model`          | MODEL · 扩散模型 | —（连线输入）                        | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `image`          | IMAGE · 图像   | —（连线输入）                        | RGB 图像输入；尺寸不一致会被缩放或裁切。                                   |
| `threshold`      | FLOAT        | 浮点数                            | 超过该值的像素被保留为白色。                                           |
| `class_name`     | COMBO        | all、person、bicycle、car …共 41 项 | —                                                        |
| `max_detections` | INT          | 整数                             | 随机/限制范围上界。                                               |

## 输出

| 输出     | 类型           | 说明  |
| ------ | ------------ | --- |
| bboxes | BOUNDING_BOX | 包围盒 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：CropByBBoxes / DrawBBoxes / BBox 列表
- **接线**：输出包围盒，接 CropByBBoxes / DrawBBoxes / 局部处理节点，用来把「某块区域」参数化。

## 使用案例

从 `model`、`image`、`threshold`（0.5） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CropByBBoxes`。输出类型是 BOUNDING_BOX，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![RTDETR_detect 端口与连线示意](/svg/RTDETR_detect.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
