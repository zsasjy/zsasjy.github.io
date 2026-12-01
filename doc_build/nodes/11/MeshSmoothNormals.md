> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 平滑网格法线（MeshSmoothNormals）

<div class="node-meta"><code>MeshSmoothNormals</code><span>3d/mesh</span><span>角色：3D 网格</span></div>

为网格计算平滑的逐顶点法线并将其附加到网格上。没有法线的网格在 glTF 查看器中会以平面（逐面）方式着色；此节点可使其平滑着色。当折痕角度低于 180 时，比阈值更尖锐的边会通过沿边拆分顶点来保持硬边。

## 参数

| 参数             | 类型        | 默认 / 范围             | 说明                                                                      |
| -------------- | --------- | ------------------- | ----------------------------------------------------------------------- |
| `mesh`         | MESH · 网格 | —（连线输入）             | 已附加平滑法线数据的输入网格；当设置了折痕角度时，则是拆分顶点并带有法线的网格。                                |
| `crease_angle` | FLOAT     | 0.0 \~ 180.0，步长 1.0 | 二面角超过此值（度）的边会保持硬边（顶点会被拆分）。180 = 完全平滑；较低值会保留锐利边（例如硬表面约 30-60）。默认值：180.0。 |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `mesh`、`crease_angle`（180.0） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MeshSmoothNormals 端口与连线示意](/svg/MeshSmoothNormals.svg)

## 同类节点

[网格简化](/nodes/11/DecimateMesh.md) · [填充孔洞](/nodes/11/FillHoles.md) · [获取网格信息](/nodes/11/GetMeshInfo.md) · [合并网格](/nodes/11/MergeMeshes.md) · [为网格着色](/nodes/11/PaintMesh.md) · [重新网格化网格（窄带 DC）](/nodes/11/RemeshMesh.md) · [渲染网格](/nodes/11/RenderMesh.md) · [旋转网格](/nodes/11/RotateMesh.md) · [焊接顶点](/nodes/11/WeldVertices.md)
