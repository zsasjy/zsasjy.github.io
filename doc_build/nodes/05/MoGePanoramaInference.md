> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MoGe 全景推理（MoGePanoramaInference）

<div class="node-meta"><code>MoGePanoramaInference</code><span>image/geometry estimation</span><span>角色：功能节点</span></div>

此节点对等距柱状全景图执行深度估计。它将全景图分割为 12 个透视视图，在每个视图上运行 MoGe 深度估计模型，然后将各视图结果合并回覆盖完整全景图的单张深度图。每个视图预测的法线和度量尺度会被忽略，因为各视图的尺度无法在重叠接缝处对齐。

## 参数

| 参数                 | 类型         | 默认 / 范围     | 说明                                                                                          |
| ------------------ | ---------- | ----------- | ------------------------------------------------------------------------------------------- |
| `moge_model`       | MOGE_MODEL | —（连线输入）     | 用于推理的 MoGe 模型。                                                                              |
| `image`            | IMAGE · 图像 | —（连线输入）     | 等距柱状全景图（任意宽高比）。此节点仅接受单张图像；传入一批图像会引发错误。仅使用前 3 个颜色通道（RGB）。                                    |
| `resolution_level` | INT        | 0 \~ 9      | 每个视图的细节级别（0 = 最快，9 = 最详细）（默认值：9）。                                                           |
| `split_resolution` | INT        | 256 \~ 1024 | 每个透视分割的分辨率（默认值：512）。                                                                        |
| `merge_resolution` | INT        | 256 \~ 8192 | 合并后的等距柱状距离图的长边分辨率（默认值：1920）。                                                                |
| `batch_size`       | INT        | 1 \~ 12     | 每批推理处理的视图数（总共 12 个分割视图）（默认值：4）。                                                             |
| `refine_steps`     | INT        | 0 \~ 8      | 仅适用于 MoGe-3：对预测深度执行稀疏体积细化遍数。更多遍数可锐化精细细节和边缘，成本大致呈线性增长。0 表示禁用细化。MoGe-1 / MoGe-2 会忽略此项（默认值：3）。 |

## 输出

| 输出            | 类型            | 说明            |
| ------------- | ------------- | ------------- |
| moge_geometry | MOGE_GEOMETRY | MOGE_GEOMETRY |

## 怎么接

- **上游**：同类型上游
- **下游**：同类型下游
- **接线**：上游由 同类型上游 提供 `moge_model`，输出 `moge_geometry`（MOGE_GEOMETRY） 交给 同类型下游。

## 使用案例

从 `moge_model`、`image`、`resolution_level`（9） 开始填就能跑起来。典型接法：`同类型上游` → 本节点 → `同类型下游`。注意：批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 端口与连线示意

![MoGePanoramaInference 端口与连线示意](/svg/MoGePanoramaInference.svg)

## 实战提示

- 批量出图显存占用线性增长，爆显存时优先降 batch 而不是降分辨率。

## 同类节点

[将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md) · [运行 Depth Anything 3](/nodes/05/DA3Inference.md) · [渲染 Depth Anything 3](/nodes/05/DA3Render.md) · [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md) · [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md) · [MoGe 推理](/nodes/05/MoGeInference.md) · [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md) · [MoGe 渲染](/nodes/05/MoGeRender.md)
