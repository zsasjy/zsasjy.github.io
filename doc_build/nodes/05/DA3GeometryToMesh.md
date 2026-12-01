> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 将DA3几何体转换为网格（DA3GeometryToMesh）

<div class="node-meta"><code>DA3GeometryToMesh</code><span>image/geometry estimation</span><span>角色：3D 网格</span></div>

此节点通过反投影深度图并对生成的点云进行三角化，将 DA3_GEOMETRY 数据包转换为 3D 网格。它处理批次中的单张图像，并生成适用于 3D 渲染的带纹理或不带纹理的网格。

## 参数

| 参数                        | 类型           | 默认 / 范围            | 说明                                                                                    |
| ------------------------- | ------------ | ------------------ | ------------------------------------------------------------------------------------- |
| `da3_geometry`            | DA3_GEOMETRY | —（连线输入）            | 包含深度图、可选置信度图、可选天空图和源图像的 DA3_GEOMETRY 数据包                                              |
| `batch_index`             | INT          | 0 \~ 4096          | 要转换批次中的哪张图像。每张图像的顶点数量不同，因此批次无法堆叠（默认值：0）。必须小于输入几何数据的批次大小，否则会引发错误                       |
| `decimation`              | INT          | 1 \~ 8             | 顶点步长。1 = 全分辨率，2 = 一半，依此类推（默认值：1）                                                      |
| `discontinuity_threshold` | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 丢弃 3x3 深度跨度超过此比例的三角形。0 = 关闭（默认值：0.04）                                                 |
| `confidence_threshold`    | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 排除每张图像归一化置信度低于此值的像素。0 = 保留全部，1 = 仅保留置信度最高的单个像素。当几何数据包含置信度图时使用（Small/Base 模型）（默认值：0.1） |
| `use_sky_mask`            | BOOLEAN · 布尔 | true / false       | 从网格中排除天空概率像素（sky >= 0.5）。当几何数据包含天空图时使用（Mono/Metric 模型）（默认值：True）                      |
| `texture`                 | BOOLEAN · 布尔 | true / false       | 将源图像用作基础颜色纹理（默认值：True）                                                                |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| MESH | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `da3_geometry`、`batch_index`（0）、`decimation`（1） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![DA3GeometryToMesh 端口与连线示意](/svg/DA3GeometryToMesh.svg)

## 同类节点

[运行 Depth Anything 3](/nodes/05/DA3Inference.md) · [渲染 Depth Anything 3](/nodes/05/DA3Render.md) · [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md) · [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md) · [MoGe 推理](/nodes/05/MoGeInference.md) · [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md) · [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md) · [MoGe 渲染](/nodes/05/MoGeRender.md)
