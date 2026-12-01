> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 渲染 Depth Anything 3（DA3Render）

<div class="node-meta"><code>DA3Render</code><span>image/geometry estimation</span><span>角色：图像处理</span></div>

此节点用于从 Depth Anything 3 几何数据渲染可视化结果。根据所选输出模式，可输出深度图、置信度图或天空遮罩。

## 参数

| 参数             | 类型                    | 默认 / 范围 | 说明                                                                                                                                                                        |
| -------------- | --------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `da3_geometry` | DA3_GEOMETRY          | —（连线输入） | 包含深度数据以及可选的天空和置信度张量的 Depth Anything 3 几何数据包                                                                                                                               |
| `output`       | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | 要渲染的可视化类型。<br>- depth：归一化的灰度深度图像。<br>- depth_colored：通过 Turbo 颜色映射的深度。<br>- sky_mask：天空概率，范围 \[0, 1]（仅适用于 Mono/Metric 模型）。<br>- confidence：归一化的深度置信度（仅适用于 Small/Base 模型）。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `da3_geometry`、`output` 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![DA3Render 端口与连线示意](/svg/DA3Render.svg)

## 同类节点

[将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md) · [运行 Depth Anything 3](/nodes/05/DA3Inference.md) · [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md) · [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md) · [MoGe 推理](/nodes/05/MoGeInference.md) · [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md) · [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md) · [MoGe 渲染](/nodes/05/MoGeRender.md)
