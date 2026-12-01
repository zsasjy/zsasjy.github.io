> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MediaPipe 人脸网格可视化（MediaPipeFaceMeshVisualize）

<div class="node-meta"><code>MediaPipeFaceMeshVisualize</code><span>image/detection</span><span>角色：图像处理</span></div>

在输入图像上绘制面部特征点及连接线（即面部网格）。此节点利用面部检测节点生成的特征点数据，将检测到的面部特征（如眼睛、鼻子、嘴巴和面部轮廓）可视化呈现。

## 参数

| 参数               | 类型                    | 默认 / 范围 | 说明                                                                                                                |
| ---------------- | --------------------- | ------- | ----------------------------------------------------------------------------------------------------------------- |
| `face_landmarks` | FACE_LANDMARKS        | —（连线输入） | 来自检测节点的面部特征点数据。                                                                                                   |
| `connections`    | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | 决定绘制面部网格的哪些部分。`"all"` 绘制完整网格（面部轮廓、眼睛、眉毛、嘴唇、虹膜、鼻子）。`"fill"` 绘制面部轮廓的实心多边形（剪影遮罩）。`"custom"` 允许单独开关每个特征。（默认值：`"all"`） |
| `color`          | COLOR                 | —（连线输入） | 网格线条和点的颜色。（默认值：`#00ff00`）                                                                                         |
| `thickness`      | INT                   | 0 \~ 8  | 网格线条的像素宽度。设置为 0 可禁用线条绘制。（默认值：1）                                                                                   |
| `point_size`     | INT                   | 0 \~ 16 | 特征点圆点的像素半径。设置为 0 可禁用圆点绘制。（默认值：2）                                                                                  |
| `image`（选填）      | IMAGE · 图像            | —（连线输入） | 绘制了面部特征点网格的输入图像。                                                                                                  |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `face_landmarks`、`connections`、`color`（#00ff00） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MediaPipeFaceMeshVisualize 端口与连线示意](/svg/MediaPipeFaceMeshVisualize.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
