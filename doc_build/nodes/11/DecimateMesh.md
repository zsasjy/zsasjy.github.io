> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 网格简化（DecimateMesh）

<div class="node-meta"><code>DecimateMesh</code><span>3d/mesh</span><span>角色：3D 网格</span></div>

使用 QEM（二次误差度量）简化将 3D 网格简化到目标面数，并在当前计算设备上运行计算。`"midpoint"` 放置模式是 cumesh 忠实预设，可在保留头发等细薄特征的同时提供最佳质量，而 `"qem"` 则将顶点放置在 QEM 最优位置，并可选地提供线和特征边控制。输出网格保持焊接。 ### 通用输入

## 参数

| 参数                  | 类型                    | 默认 / 范围       | 说明                                                     |
| ------------------- | --------------------- | ------------- | ------------------------------------------------------ |
| `mesh`              | MESH · 网格             | —（连线输入）       | 面数减少后的简化网格；连接性保持焊接。                                    |
| `target_face_count` | INT                   | 0 \~ 50000000 | 目标最大面数。0 表示禁用。（默认值：200000）                             |
| `placement_mode`    | COMFY_DYNAMICCOMBO_V3 | —（连线输入）       | midpoint：cumesh 忠实（推荐）。qem：QEM 最优放置。（默认值：`"midpoint"`） |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `mesh`、`target_face_count`（200000）、`placement_mode` 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![DecimateMesh 端口与连线示意](/svg/DecimateMesh.svg)

## 同类节点

[填充孔洞](/nodes/11/FillHoles.md) · [获取网格信息](/nodes/11/GetMeshInfo.md) · [合并网格](/nodes/11/MergeMeshes.md) · [平滑网格法线](/nodes/11/MeshSmoothNormals.md) · [为网格着色](/nodes/11/PaintMesh.md) · [重新网格化网格（窄带 DC）](/nodes/11/RemeshMesh.md) · [渲染网格](/nodes/11/RenderMesh.md) · [旋转网格](/nodes/11/RotateMesh.md) · [焊接顶点](/nodes/11/WeldVertices.md)
