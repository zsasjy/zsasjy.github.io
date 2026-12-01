> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 加载 SAM3D Body 模型（SAM3DBody_Loader）

<div class="node-meta"><code>SAM3DBody_Loader</code><span>image/detection</span><span>角色：功能节点</span></div>

加载存储在检测文件夹中的检查点文件中的 SAM3D Body 模型，并准备用于 3D 身体检测。该节点加载模型权重，检测并应用量化设置（如果存在），并包装模型以实现自动内存管理。

## 参数

| 参数           | 类型    | 默认 / 范围      | 说明                                    |
| ------------ | ----- | ------------ | ------------------------------------- |
| `model_file` | COMBO | 文件/选项（运行时列出） | 要加载的 SAM3D Body 检查点文件。该文件必须放置在检测文件夹中。 |

## 输出

| 输出               | 类型               | 说明               |
| ---------------- | ---------------- | ---------------- |
| sam3d_body_model | SAM3D_BODY_MODEL | SAM3D_BODY_MODEL |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：本节点无需上游连线，输出 `sam3d_body_model` 供下游使用。

## 使用案例

从 `model_file`（文件/选项（运行时列出）） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 SAM3D_BODY_MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SAM3DBody_Loader 端口与连线示意](/svg/SAM3DBody_Loader.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
