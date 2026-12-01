> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 将面部表情转换为 SAM3D Body（SAM3DBody_FaceExpression）

<div class="node-meta"><code>SAM3DBody_FaceExpression</code><span>image/detection</span><span>角色：功能节点</span></div>

此节点通过使用 MediaPipe Face Landmarker 检测图像中的人脸，将每张检测到的人脸与跟踪到的人物进行匹配，并将 52 个 ARKit 混合形状映射到 MHR 的 72 轴表情参数上，从而为 SAM3D 身体添加面部表情。然后它会重新运行身体模型，使输出网格顶点和关键点反映新的表情。

## 参数

| 参数                         | 类型               | 默认 / 范围            | 说明                                                                                     |
| -------------------------- | ---------------- | ------------------ | -------------------------------------------------------------------------------------- |
| `sam3d_body_model`         | SAM3D_BODY_MODEL | —（连线输入）            | 包含面部关键点检测器的 SAM3D 身体模型，用于检测人脸并重新生成身体网格。                                                |
| `mhr_pose_data`            | MHR_POSE_DATA    | —（连线输入）            | 更新后的姿态数据。每个跟踪到的人物的表情参数都被替换为映射后的面部表情，并重新生成网格顶点和关键点以与之匹配。                                |
| `image`                    | IMAGE · 图像       | —（连线输入）            | 用于检测人脸的图像帧。如果图像批次的帧数少于姿态数据，则对剩余的帧复用最后一帧。                                               |
| `strength`                 | FLOAT            | 0.0 \~ 4.0，步长 0.05 | 所有混合形状的全局乘数。>1 表示夸张。默认：1.0。                                                            |
| `mouth_strength`           | FLOAT            | 0.0 \~ 4.0，步长 0.05 | 嘴部/下颌形状的乘数。MediaPipe 的 jawOpen 接近 1.0 时趋于饱和。默认：1.0。                                    |
| `eye_strength`             | FLOAT            | 0.0 \~ 4.0，步长 0.05 | 眼部形状的乘数。MediaPipe 很少超过 0.5；通常需要 2-3 倍。默认：2.0。                                          |
| `brow_strength`            | FLOAT            | 0.0 \~ 4.0，步长 0.05 | 眉毛/脸颊/皱鼻形状的乘数。MediaPipe 输出约为 0.1-0.3；需要 2-3 倍。默认：2.0。                                  |
| `input_threshold`          | FLOAT            | 0.0 \~ 0.5，步长 0.01 | MediaPipe 原始输出的死区（低于该值归零，高于该值进行线性重映射）。默认：0.02。                                         |
| `blendshape_smooth_window` | INT              | 1 \~ 31，步长 2       | 在 MHR 映射之前对 MediaPipe 每帧信号应用的高斯窗口。MediaPipe 的原始输出在静态人脸上逐帧波动 30-70%。1 表示禁用。请使用奇数值。默认：7。 |

## 输出

| 输出            | 类型            | 说明            |
| ------------- | ------------- | ------------- |
| mhr_pose_data | MHR_POSE_DATA | MHR_POSE_DATA |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `sam3d_body_model`，输出 `mhr_pose_data`（MHR_POSE_DATA） 交给 同类型下游。

## 使用案例

从 `sam3d_body_model`、`mhr_pose_data`、`image` 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 MHR_POSE_DATA，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SAM3DBody_FaceExpression 端口与连线示意](/svg/SAM3DBody_FaceExpression.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 检测](/nodes/05/SAM3_Detect.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
