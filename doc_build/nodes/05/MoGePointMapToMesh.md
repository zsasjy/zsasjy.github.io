> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MoGe 点云映射到网格（MoGePointMapToMesh）

<div class="node-meta"><code>MoGePointMapToMesh</code><span>image/geometry estimation</span><span>角色：3D 网格</span></div>

此节点将 MoGe 点图转换为 3D 网格。它获取由 MoGe 深度估计节点生成的几何数据，并将其三角化为带有 UV 坐标和可选纹理的网格。

## 参数

| 参数                        | 类型            | 默认 / 范围            | 说明                                                               |
| ------------------------- | ------------- | ------------------ | ---------------------------------------------------------------- |
| `moge_geometry`           | MOGE_GEOMETRY | —（连线输入）            | 包含点图、深度以及可选源图像的 MoGe 几何数据。                                       |
| `batch_index`             | INT           | 0 \~ 4096          | 要对一批 MoGe 几何数据中的哪张图像进行网格化。每张图像的顶点数不同，因此无法将一批数据堆叠为单个 MESH（默认值：0）。 |
| `decimation`              | INT           | 1 \~ 8             | 顶点步长；1 = 完整分辨率（默认值：1）。                                           |
| `discontinuity_threshold` | FLOAT         | 0.0 \~ 1.0，步长 0.01 | 丢弃 3x3 深度跨度超过此比例的像素。0 = 关闭（默认值：0.04）。                            |
| `texture`                 | BOOLEAN · 布尔  | true / false       | 将源图像作为 baseColor 纹理传递（默认值：True）。                                 |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| MESH | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `moge_geometry`、`batch_index`（0）、`decimation`（1） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MoGePointMapToMesh 端口与连线示意](/svg/MoGePointMapToMesh.svg)

## 同类节点

[将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md) · [运行 Depth Anything 3](/nodes/05/DA3Inference.md) · [渲染 Depth Anything 3](/nodes/05/DA3Render.md) · [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md) · [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md) · [MoGe 推理](/nodes/05/MoGeInference.md) · [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md) · [MoGe 渲染](/nodes/05/MoGeRender.md)
