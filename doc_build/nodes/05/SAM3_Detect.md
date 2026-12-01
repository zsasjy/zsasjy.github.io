> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SAM3 检测（SAM3_Detect）

<div class="node-meta"><code>SAM3_Detect</code><span>image/detection</span><span>角色：遮罩处理</span></div>

SAM3 检测节点使用文本描述、边界框或点提示执行开放词汇检测和分割。它可以根据您在文本中描述的内容、绘制框的位置或点击点的位置来识别和分割图像中的对象。

## 参数

| 参数                    | 类型                 | 默认 / 范围            | 说明                          |
| --------------------- | ------------------ | ------------------ | --------------------------- |
| `model`               | MODEL · 扩散模型       | —（连线输入）            | 用于检测和分割的 SAM3 模型            |
| `image`               | IMAGE · 图像         | —（连线输入）            | RGB 图像输入；尺寸不一致会被缩放或裁切。      |
| `threshold`           | FLOAT              | 0.0 \~ 1.0，步长 0.01 | 超过该值的像素被保留为白色。              |
| `refine_iterations`   | INT                | 0 \~ 5             | —                           |
| `individual_masks`    | BOOLEAN · 布尔       | true / false       | —                           |
| `conditioning`（选填）    | CONDITIONING · 条件  | —（连线输入）            | 文本/图像编码后的条件张量。              |
| `bboxes`（选填）          | BOUNDING_BOX · 包围盒 | —（连线输入）            | 多个 BBOX 组成的列表。              |
| `positive_coords`（选填） | STRING             | 文本                 | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative_coords`（选填） | STRING             | 文本                 | 你不希望出现的内容，CFG>1 时才生效。       |

## 输出

| 输出     | 类型           | 说明  |
| ------ | ------------ | --- |
| masks  | MASK         | 遮罩  |
| bboxes | BOUNDING_BOX | 包围盒 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：VAEEncodeForInpaint / SetLatentNoiseMask / ImageCompositeMasked
- **接线**：上游接 LoadImageMask / ImageToMask / 检测类节点的 MASK，输出去 VAEEncodeForInpaint、SetLatentNoiseMask 或 ImageCompositeMasked；白色为生效区，记得羽化边缘。

## 使用案例

属于「遮罩处理」类节点，向下游提供遮罩数据。从 `model`、`image`、`threshold`（0.5） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `VAEEncodeForInpaint`。输出类型是 MASK，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SAM3_Detect 端口与连线示意](/svg/SAM3_Detect.svg)

## 同类节点

[绘制边界框](/nodes/05/DrawBBoxes.md) · [MediaPipe 人脸标记器](/nodes/05/MediaPipeFaceLandmarker.md) · [MediaPipe 人脸蒙版](/nodes/05/MediaPipeFaceMask.md) · [MediaPipe 人脸网格可视化](/nodes/05/MediaPipeFaceMeshVisualize.md) · [RT-DETR 检测](/nodes/05/RTDETR_detect.md) · [将面部表情转换为 SAM3D Body](/nodes/05/SAM3DBody_FaceExpression.md) · [加载 SAM3D Body 模型](/nodes/05/SAM3DBody_Loader.md) · [运行 SAM3D Body 预测](/nodes/05/SAM3DBody_Predict.md) · [渲染 3D 身体姿势](/nodes/05/SAM3DBody_Render.md) · [平滑处理 SAM3D Body 姿态数据](/nodes/05/SAM3DBody_Smooth.md) · [SAM3 跟踪预览](/nodes/05/SAM3_TrackPreview.md) · [SAM3 跟踪转 mask](/nodes/05/SAM3_TrackToMask.md)
