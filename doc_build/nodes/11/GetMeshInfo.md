> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 获取网格信息（GetMeshInfo）

<div class="node-meta"><code>GetMeshInfo</code><span>3d/mesh</span><span>角色：3D 网格</span></div>

Get Mesh Info 用于报告网格中的顶点数和面数，以及它所包含的属性（例如 UV、顶点颜色、法线、纹理）。该报告会显示在节点上，并作为文本输出返回，而网格本身则原样传递。

## 参数

| 参数     | 类型        | 默认 / 范围 | 说明              |
| ------ | --------- | ------- | --------------- |
| `mesh` | MESH · 网格 | —（连线输入） | 原始网格，未经任何修改地传递。 |

## 输出

| 输出   | 类型     | 说明 |
| ---- | ------ | -- |
| mesh | MESH   | 网格 |
| info | STRING | 文本 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `mesh` 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![GetMeshInfo 端口与连线示意](/svg/GetMeshInfo.svg)

## 同类节点

[网格简化](/nodes/11/DecimateMesh.md) · [填充孔洞](/nodes/11/FillHoles.md) · [合并网格](/nodes/11/MergeMeshes.md) · [平滑网格法线](/nodes/11/MeshSmoothNormals.md) · [为网格着色](/nodes/11/PaintMesh.md) · [重新网格化网格（窄带 DC）](/nodes/11/RemeshMesh.md) · [渲染网格](/nodes/11/RenderMesh.md) · [旋转网格](/nodes/11/RotateMesh.md) · [焊接顶点](/nodes/11/WeldVertices.md)
