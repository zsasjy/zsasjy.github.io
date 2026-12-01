> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 填充孔洞（FillHoles）

<div class="node-meta"><code>FillHoles</code><span>3d/mesh</span><span>角色：3D 网格</span></div>

此节点通过检测开放边界边并创建新面来闭合它们，从而填充 3D 网格中的孔洞。它在 GPU 上运行，保留现有几何体和 UV，并可处理单个网格、网格列表或网格批次。

## 参数

| 参数                 | 类型           | 默认 / 范围      | 说明                                                  |
| ------------------ | ------------ | ------------ | --------------------------------------------------- |
| `mesh`             | MESH · 网格    | —（连线输入）      | 已填充孔洞的网格，与输入批次格式匹配。                                 |
| `max_perimeter`    | FLOAT        | 浮点数          | 要填充的最大孔洞周长。0 表示禁用。（默认值：0.03）                        |
| `weld_epsilon_rel` | FLOAT        | 浮点数          | 预焊接容差（边界框对角线的比例）；边界检测需要已焊接的顶点。0 表示跳过。（默认值：1e-5）     |
| `max_vertices`     | INT          | 3 \~ 1024    | 限制每个周期的边界顶点数；质心扇形填充仅适用于小型近平面孔洞。保持 ≤16。（默认值：16）      |
| `fill_chains`      | BOOLEAN · 布尔 | true / false | 同时填充开放链（不仅仅是闭合环）。可能产生噪声；OFF 与 cumesh 一致。（默认值：False） |

## 输出

| 输出   | 类型   | 说明 |
| ---- | ---- | -- |
| mesh | MESH | 网格 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：SaveGLB / RenderMesh
- **接线**：上游接 3D 生成模型或 Load3D，输出接 RenderMesh（出图）、SaveGLB（导出）或下一个网格处理节点；注意单位与坐标系保持一致。

## 使用案例

从 `mesh`、`max_perimeter`（0.03）、`weld_epsilon_rel`（1e-05） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `SaveGLB`。输出类型是 MESH，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![FillHoles 端口与连线示意](/svg/FillHoles.svg)

## 同类节点

[网格简化](/nodes/11/DecimateMesh.md) · [获取网格信息](/nodes/11/GetMeshInfo.md) · [合并网格](/nodes/11/MergeMeshes.md) · [平滑网格法线](/nodes/11/MeshSmoothNormals.md) · [为网格着色](/nodes/11/PaintMesh.md) · [重新网格化网格（窄带 DC）](/nodes/11/RemeshMesh.md) · [渲染网格](/nodes/11/RenderMesh.md) · [旋转网格](/nodes/11/RotateMesh.md) · [焊接顶点](/nodes/11/WeldVertices.md)
