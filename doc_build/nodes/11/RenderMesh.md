> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 渲染网格（RenderMesh）

<div class="node-meta"><code>RenderMesh</code><span>3d/mesh</span><span>角色：图像处理</span></div>

此节点通过光线投射单个视图将 3D 网格渲染为 2D 图像。它可以输出带纹理的网格、顶点颜色、纯色着色表面、表面法线或深度。相机和可选的模型变换可以来自 Load3D / Preview3D 查看器；如果未连接相机，则会自动为默认前视图取景。

## 参数

| 参数                  | 类型                | 默认 / 范围                                 | 说明                                                                          |
| ------------------- | ----------------- | --------------------------------------- | --------------------------------------------------------------------------- |
| `mesh`              | MESH · 网格         | —（连线输入）                                 | MESH，含顶点/面片/材质。                                                             |
| `mode`              | COMBO             | auto、texture、vertex colors、solid …共 6 项 | —                                                                           |
| `width`             | INT               | 64 \~ 4096，步长 8                         | 像素。必须为 8 的倍数（SD1.5 512、SDXL 1024、Flux 1024）。                                |
| `height`            | INT               | 64 \~ 4096，步长 8                         | 像素。必须为 8 的倍数，非正方形建议保持总像素与原模型训练分辨率一致。                                        |
| `background`        | COLOR             | —（连线输入）                                 | —                                                                           |
| `model_3d_info`（选填） | LOAD3D_MODEL_INFO | —（连线输入）                                 | 来自同一 Load3D / Preview3D 查看器的模型变换。将其与 `camera_info` 连接以匹配查看器取景。              |
| `camera_info`（选填）   | LOAD3D_CAMERA     | —（连线输入）                                 | 来自 Load3D / Preview3D 查看器或 Create Camera Info 节点的相机。如果未连接任何相机，则会自动为默认前视图取景。 |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| image | IMAGE | 图像 |
| mask  | MASK  | 遮罩 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `mesh`、`mode`（auto、texture、vertex colors、solid …共 6 项）、`width`（1024） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `VAEEncode`。注意：宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 端口与连线示意

![RenderMesh 端口与连线示意](/svg/RenderMesh.svg)

## 实战提示

- 宽高必须是 8 的倍数；SDXL 建议总像素约 1024²，Flux 建议 1MP 左右。

## 同类节点

[网格简化](/nodes/11/DecimateMesh.md) · [填充孔洞](/nodes/11/FillHoles.md) · [获取网格信息](/nodes/11/GetMeshInfo.md) · [合并网格](/nodes/11/MergeMeshes.md) · [平滑网格法线](/nodes/11/MeshSmoothNormals.md) · [为网格着色](/nodes/11/PaintMesh.md) · [重新网格化网格（窄带 DC）](/nodes/11/RemeshMesh.md) · [旋转网格](/nodes/11/RotateMesh.md) · [焊接顶点](/nodes/11/WeldVertices.md)
