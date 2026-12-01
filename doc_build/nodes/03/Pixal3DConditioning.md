> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Pixal3DConditioning（Pixal3DConditioning）

<div class="node-meta"><code>Pixal3DConditioning</code><span>model/conditioning/trellis</span><span>角色：条件编码</span></div>

Pixal3DConditioning 节点为 Trellis2 3D 生成流程准备图像条件。它使用 DINOv3 视觉模型从输入图像中以两种分辨率（512 和 1024）提取视觉特征，然后将其组织为可按阶段使用的特征图，并可选地由 NAF 模型增强。相机信息从水平视场角推导得出，用于构建投影变换矩阵，该节点输出一个正向条件对（图像派生特征加上投影数据）和一个负向条件对（置零的特征张量），用于无分类器引导。

## 参数

| 参数                  | 类型                  | 默认 / 范围              | 说明                       |
| ------------------- | ------------------- | -------------------- | ------------------------ |
| `clip_vision_model` | CLIP_VISION · 视觉编码器 | —（连线输入）              | 把提示词编码成条件的文本塔，必须与模型家族匹配。 |
| `image`             | IMAGE · 图像          | —（连线输入）              | RGB 图像输入；尺寸不一致会被缩放或裁切。   |
| `camera_angle_x`    | FLOAT               | 1.0 \~ 170.0，步长 0.01 | —                        |

## 输出

| 输出       | 类型           | 说明 |
| -------- | ------------ | -- |
| positive | CONDITIONING | 条件 |
| negative | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPVisionLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip_vision_model`、`image`、`camera_angle_x`（49.13） 开始填就能跑起来。典型接法：`CLIPVisionLoader` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Pixal3DConditioning 端口与连线示意](/svg/Pixal3DConditioning.svg)

## 同类节点

[Pixal3D 多视角条件控制](/nodes/03/Pixal3DMultiViewConditioning.md) · [Trellis2Conditioning](/nodes/03/Trellis2Conditioning.md) · [Trellis2ShapeStage](/nodes/03/Trellis2ShapeStage.md) · [Trellis2TextureStage](/nodes/03/Trellis2TextureStage.md) · [Trellis2 上采样阶段](/nodes/03/Trellis2UpsampleStage.md)
