> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 旋转网格（RotateMesh）

<div class="node-meta"><code>RotateMesh</code><span>3d/mesh</span><span>角色：3D 网格</span></div>

使用欧拉 XYZ 角度（以度为单位）或四元数围绕世界轴旋转 3D 网格。在欧拉 XYZ 模式下，旋转按 X、Y、Z 的顺序应用；在四元数模式下，(w, x, y, z) 四元数会自动归一化。旋转应用于网格的顶点，法线和切线也会随之旋转，以确保光照和着色保持正确。 ### 通用输入

## 参数

| 参数     | 类型                    | 默认 / 范围 | 说明                                                       |
| ------ | --------------------- | ------- | -------------------------------------------------------- |
| `mesh` | MESH · 网格             | —（连线输入） | 旋转后的网格。顶点会被旋转，法线作为方向进行旋转。切线的 X、Y、Z 分量会被旋转，而 W（手性）分量保持不变。 |
| `mode` | COMFY_DYNAMICCOMBO_V3 | —（连线输入） | —                                                        |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `mesh`、`mode` 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![RotateMesh 端口与连线示意](/svg/RotateMesh.svg)

## 同类节点

[网格简化](/nodes/11/DecimateMesh.md) · [填充孔洞](/nodes/11/FillHoles.md) · [获取网格信息](/nodes/11/GetMeshInfo.md) · [合并网格](/nodes/11/MergeMeshes.md) · [平滑网格法线](/nodes/11/MeshSmoothNormals.md) · [为网格着色](/nodes/11/PaintMesh.md) · [重新网格化网格（窄带 DC）](/nodes/11/RemeshMesh.md) · [渲染网格](/nodes/11/RenderMesh.md) · [焊接顶点](/nodes/11/WeldVertices.md)
