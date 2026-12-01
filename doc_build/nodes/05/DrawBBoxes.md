> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 绘制边界框（DrawBBoxes）

<div class="node-meta"><code>DrawBBoxes</code><span>image/detection</span><span>角色：图像处理</span></div>

DrawBBoxes 节点通过在图像上绘制边界框、标签和置信度分数来可视化目标检测结果。如果未提供输入图像，则会创建一个足够大的空白画布来容纳所有绘制的框。该节点支持批量处理，允许您为多张图像绘制不同的检测结果，或在整批图像中重复相同的检测结果。

## 参数

| 参数          | 类型                 | 默认 / 范围 | 说明                     |
| ----------- | ------------------ | ------- | ---------------------- |
| `bboxes`    | BOUNDING_BOX · 包围盒 | —（连线输入） | 多个 BBOX 组成的列表。         |
| `image`（选填） | IMAGE · 图像         | —（连线输入） | RGB 图像输入；尺寸不一致会被缩放或裁切。 |

## 输出

| 输出        | 类型    | 说明 |
| --------- | ----- | -- |
| out_image | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `bboxes`（\{'x': 0, 'y': 0, 'width': 512, 'height': 512}） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![DrawBBoxes 端口与连线示意](/svg/DrawBBoxes.svg)

## 同类节点

[MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
