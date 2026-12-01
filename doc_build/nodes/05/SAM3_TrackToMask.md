> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SAM3 跟踪转 mask（SAM3_TrackToMask）

<div class="node-meta"><code>SAM3_TrackToMask</code><span>image/detection</span><span>角色：遮罩处理</span></div>

通过索引编号从 SAM3 跟踪会话中选择特定的跟踪对象，并将其合并为单个输出遮罩。这使您能够从跟踪结果中选择要保留的对象，并忽略不需要的对象。

## 参数

| 参数               | 类型              | 默认 / 范围 | 说明 |
| ---------------- | --------------- | ------- | -- |
| `track_data`     | SAM3_TRACK_DATA | —（连线输入） | —  |
| `object_indices` | STRING          | 文本      | —  |

## 输出

| 输出    | 类型   | 说明 |
| ----- | ---- | -- |
| masks | MASK | 遮罩 |

## 怎么接

- **上游**：LoadImageMask / ImageToMask / SAM3_Detect
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `track_data`、`object_indices`（文本） 开始填就能跑起来。典型接法：`LoadImageMask` → 本节点 → `VAEEncodeForInpaint`。输出类型是 MASK，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SAM3_TrackToMask 端口与连线示意](/svg/SAM3_TrackToMask.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md)
