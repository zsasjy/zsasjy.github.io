> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Pixal3D 多视角条件控制（Pixal3DMultiViewConditioning）

<div class="node-meta"><code>Pixal3DMultiViewConditioning</code><span>model/conditioning/trellis</span><span>角色：条件编码</span></div>

Pixal3D Multi-View Conditioning 节点从固定的轨道相机 rig 构建条件数据：前、左、后、右四个视图彼此相隔 90 度，并完全按照取景构图使用。至少连接对象的一个方形视图，它就会为 Pixal3D 模型准备匹配的正向和负向条件。

## 参数

| 参数                  | 类型                  | 默认 / 范围              | 说明                                                                                     |
| ------------------- | ------------------- | -------------------- | -------------------------------------------------------------------------------------- |
| `clip_vision_model` | CLIP_VISION · 视觉编码器 | —（连线输入）              | 带有捆绑 NAF 权重的 DINOv3 ViT-L/16 ClipVision。                                               |
| `fov`               | FLOAT               | 1.0 \~ 170.0，步长 0.01 | 视图按取景构图计算的水平 FOV（度）：对于 rig 渲染和大多数多视图生成器为 20，对于照片则对其中一个视图使用 MoGeGeometryToFOV。默认值：20.0。 |
| `front`（选填）         | IMAGE · 图像          | —（连线输入）              | —                                                                                      |
| `left`（选填）          | IMAGE · 图像          | —（连线输入）              | 向左侧扩展像素。                                                                               |
| `back`（选填）          | IMAGE · 图像          | —（连线输入）              | —                                                                                      |
| `right`（选填）         | IMAGE · 图像          | —（连线输入）              | 向右侧扩展像素。                                                                               |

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

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip_vision_model`、`fov`（20.0） 开始填就能跑起来。典型接法：`CLIPVisionLoader` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Pixal3DMultiViewConditioning 端口与连线示意](/svg/Pixal3DMultiViewConditioning.svg)

## 同类节点

[Pixal3DConditioning](/nodes/03/Pixal3DConditioning.md) · [Trellis2Conditioning](/nodes/03/Trellis2Conditioning.md) · [Trellis2ShapeStage](/nodes/03/Trellis2ShapeStage.md) · [Trellis2TextureStage](/nodes/03/Trellis2TextureStage.md) · [Trellis2 上采样阶段](/nodes/03/Trellis2UpsampleStage.md)
