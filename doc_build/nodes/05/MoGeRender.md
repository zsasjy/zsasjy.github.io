> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# MoGe 渲染（MoGeRender）

<div class="node-meta"><code>MoGeRender</code><span>image/geometry estimation</span><span>角色：图像处理</span></div>

此节点接收一个 MOGE_GEOMETRY 数据包（由 MoGe 深度/法线估计节点生成），并将其渲染为标准图像格式。你可以选择输出深度图、彩色深度图、法线图或遮罩。

## 参数

| 参数              | 类型            | 默认 / 范围                                                 | 说明                                                                                                                                                                                                                                 |
| --------------- | ------------- | ------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `moge_geometry` | MOGE_GEOMETRY | —（连线输入）                                                 | 来自 MoGe 估计节点的几何数据包。                                                                                                                                                                                                                |
| `output`        | COMBO         | depth、depth_colored、normal_opengl、normal_directx …共 5 项 | 要从几何数据渲染的图像类型。`depth` 输出灰度深度图，`depth_colored` 输出彩色深度图，`normal_opengl` 和 `normal_directx` 输出法线图，`mask` 输出遮罩。DirectX 与 OpenGL 控制法线图的绿通道约定。DirectX：绿色 = -Y 向下（Unreal）。OpenGL：绿色 = +Y 向上（Blender、Substance、Unity、glTF）。（默认值：`"depth"`） |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| IMAGE | IMAGE | 图像 |

## 怎么接

- **上游**：LoadImage / VAEDecode / 上一个图像节点
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `moge_geometry`、`output`（depth） 开始填就能跑起来。典型接法：`LoadImage` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MoGeRender 端口与连线示意](/svg/MoGeRender.svg)

## 同类节点

[将DA3几何体转换为网格](/nodes/05/DA3GeometryToMesh.md) · [运行 Depth Anything 3](/nodes/05/DA3Inference.md) · [渲染 Depth Anything 3](/nodes/05/DA3Render.md) · [Marigold V2 后处理](/nodes/05/MarigoldV2PostProcess.md) · [从 MoGe 几何数据获取视场](/nodes/05/MoGeGeometryToFOV.md) · [MoGe 推理](/nodes/05/MoGeInference.md) · [MoGe 全景推理](/nodes/05/MoGePanoramaInference.md) · [MoGe 点云映射到网格](/nodes/05/MoGePointMapToMesh.md)
