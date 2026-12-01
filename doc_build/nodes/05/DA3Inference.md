> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 运行 Depth Anything 3（DA3Inference）

<div class="node-meta"><code>DA3Inference</code><span>image/geometry estimation</span><span>角色：功能节点</span></div>

此节点在图像上运行 Depth Anything 3 模型，以估算深度和几何信息。在多视图模式下，多张图像作为同一场景的不同视图被一起处理，以生成几何一致的深度图和相机位姿。

## 参数

| 参数              | 类型                    | 默认 / 范围                               | 说明                                                                                             |
| --------------- | --------------------- | ------------------------------------- | ---------------------------------------------------------------------------------------------- |
| `da3_model`     | DA3_MODEL             | —（连线输入）                               | 用于推理的 Depth Anything 3 模型                                                                      |
| `image`         | IMAGE · 图像            | —（连线输入）                               | 要处理的输入图像或图像集                                                                                   |
| `resolution`    | INT                   | 140 \~ 2520，步长 14                     | 模型运行的分辨率（最长边，14 的倍数）。数值越低，运行速度越快且显存占用越少。数值越高，生成的细节越丰富。输出结果会上采样回原始尺寸（默认值：504）                   |
| `resize_method` | COMBO                 | upper_bound_resize、lower_bound_resize | upper_bound_resize：缩放使最长边等于分辨率（限制显存，默认值）。lower_bound_resize：缩放使最短边等于分辨率（在长/宽图像上保留更多细节，但占用更多显存） |
| `mode`          | COMFY_DYNAMICCOMBO_V3 | —（连线输入）                               | mono：单视图图像处理（适用于任何模型变体）。multiview：所有图像一起处理，以获得几何一致性和相机位姿估计（仅适用于 Small 和 Base 模型）               |

## 输出

| 输出           | 类型           | 说明           |
| ------------ | ------------ | ------------ |
| da3_geometry | DA3_GEOMETRY | DA3_GEOMETRY |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `da3_model`，输出 `da3_geometry`（DA3_GEOMETRY） 交给 同类型下游。

## 使用案例

从 `da3_model`、`image`、`resolution`（504） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。输出类型是 DA3_GEOMETRY，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![DA3Inference 端口与连线示意](/svg/DA3Inference.svg)

## 同类节点

[将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md) · [渲染 Depth Anything 3](/nodes/05/DA3Render.md) · [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md) · [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md) · [MoGe 推理](/nodes/05/MoGeInference.md) · [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md) · [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md) · [MoGe 渲染](/nodes/05/MoGeRender.md)
