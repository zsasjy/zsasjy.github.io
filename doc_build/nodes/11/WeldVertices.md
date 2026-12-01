> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 焊接顶点（WeldVertices）

<div class="node-meta"><code>WeldVertices</code><span>3d/mesh</span><span>角色：3D 网格</span></div>

Weld Vertices 节点会合并 3D 网格中的重合顶点，使原本各自拥有独立角点的面最终共享相同的顶点。它基于网格边界框的容差，通过网格量化对邻近顶点进行分组，并对每个合并组内的顶点颜色取平均值。当网格以未焊接状态导入（即每个面拥有自己的顶点且没有共享边）时，此节点非常有用，并且可以作为 FillHoles 或 DecimateMesh 等拓扑感知操作之前的预处理步骤。

## 参数

| 参数            | 类型        | 默认 / 范围 | 说明                                                      |
| ------------- | --------- | ------- | ------------------------------------------------------- |
| `mesh`        | MESH · 网格 | —（连线输入） | 焊接后的网格，包含合并的顶点、更新后的面索引以及平均后的顶点颜色（如果输入网格带有颜色）。           |
| `epsilon_rel` | FLOAT     | 浮点数     | 焊接容差（边界框对角线的比例）。1e-5 用于浮点去重；1e-3 用于视觉上接近但不同的顶点。默认：1e-5。 |
| `epsilon_abs` | FLOAT     | 浮点数     | 绝对焊接容差（当大于 0 时覆盖 `epsilon_rel`）。默认：0.0。                 |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `mesh`、`epsilon_rel`（1e-05）、`epsilon_abs`（0.0） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![WeldVertices 端口与连线示意](/svg/WeldVertices.svg)

## 同类节点

[网格简化](/nodes/11/DecimateMesh.md) · [填充孔洞](/nodes/11/FillHoles.md) · [获取网格信息](/nodes/11/GetMeshInfo.md) · [合并网格](/nodes/11/MergeMeshes.md) · [平滑网格法线](/nodes/11/MeshSmoothNormals.md) · [为网格着色](/nodes/11/PaintMesh.md) · [重新网格化网格（窄带 DC）](/nodes/11/RemeshMesh.md) · [渲染网格](/nodes/11/RenderMesh.md) · [旋转网格](/nodes/11/RotateMesh.md)
