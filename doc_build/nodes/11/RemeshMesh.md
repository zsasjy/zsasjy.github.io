> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 重新网格化网格（窄带 DC）（RemeshMesh）

<div class="node-meta"><code>RemeshMesh</code><span>3d/mesh</span><span>角色：3D 网格</span></div>

Remesh Mesh 会围绕原始表面采样窄带距离场，并使用 Dual Contouring 提取，从而以干净、均匀的细分重建网格。这可以规范化杂乱、非流形或自相交的拓扑，并且应在 Decimate Mesh 之前运行，以获得精确的面数。处理在活动计算设备上运行，输出网格保持焊接状态。 ### 通用输入

## 参数

| 参数                      | 类型                    | 默认 / 范围             | 说明                                                              |
| ----------------------- | --------------------- | ------------------- | --------------------------------------------------------------- |
| `mesh`                  | MESH · 网格             | —（连线输入）             | 重新划分网格后的网格，具有均匀细分和焊接拓扑。如果输入中存在顶点颜色，则会保留；任何 UV、法线和切线都不会保留。       |
| `resolution`            | INT                   | 32 \~ 2048          | —                                                               |
| `sign_mode`             | COMFY_DYNAMICCOMBO_V3 | —（连线输入）             | —                                                               |
| `band`                  | FLOAT                 | 0.5 \~ 4.0，步长 0.1   | —                                                               |
| `project_back`          | FLOAT                 | 0.0 \~ 1.0，步长 0.05  | 将顶点朝原始表面线性插值（0 = 纯 DC，1 = 吸附到表面）。（高级，默认：0.0）                    |
| `fix_poles`             | BOOLEAN · 布尔          | true / false        | 折叠价数为 3 的顶点对（DC T 形接缝伪影）。（高级，默认：false）                          |
| `smooth_iters`          | INT                   | 0 \~ 20             | Taubin 平滑迭代次数（0 = 关闭）。2-3 可清理 DC 阶梯状伪影；更高值会过度平滑 QEF 边缘。（默认：0）   |
| `drop_small_components` | FLOAT                 | 0.0 \~ 0.5，步长 0.005 | 丢弃面数低于最大组件该比例的组件。0 表示禁用。（高级，默认：0.01）                            |
| `precluster_max_verts`  | INT                   | 0 \~ 100000000      | 在距离场查询前限制输入顶点数；超过此值的输入会先聚类简化到该值。防止巨大网格出现 OOM。（高级，默认：20,000,000） |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `mesh`、`resolution`（512）、`sign_mode` 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![RemeshMesh 端口与连线示意](/svg/RemeshMesh.svg)

## 同类节点

[网格简化](/nodes/11/DecimateMesh.md) · [填充孔洞](/nodes/11/FillHoles.md) · [获取网格信息](/nodes/11/GetMeshInfo.md) · [合并网格](/nodes/11/MergeMeshes.md) · [平滑网格法线](/nodes/11/MeshSmoothNormals.md) · [为网格着色](/nodes/11/PaintMesh.md) · [渲染网格](/nodes/11/RenderMesh.md) · [旋转网格](/nodes/11/RotateMesh.md) · [焊接顶点](/nodes/11/WeldVertices.md)
