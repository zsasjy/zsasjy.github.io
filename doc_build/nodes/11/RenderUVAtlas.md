> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 渲染 UV 图集（RenderUVAtlas）

<div class="node-meta"><code>RenderUVAtlas</code><span>3d/texturing</span><span>角色：图像处理</span></div>

将网格的 UV 布局渲染为图像。每个连通的 UV 区域（chart）都会填充为不同颜色，区域边界边在深灰色背景上以黑色描边。

## 参数

| 参数           | 类型        | 默认 / 范围          | 说明              |
| ------------ | --------- | ---------------- | --------------- |
| `mesh`       | MESH · 网格 | —（连线输入）          | MESH，含顶点/面片/材质。 |
| `resolution` | INT       | 64 \~ 4096，步长 64 | —               |

## 输出

| 输出    | 类型    | 说明 |
| ----- | ----- | -- |
| image | IMAGE | 图像 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `mesh`、`resolution`（1024） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![RenderUVAtlas 端口与连线示意](/svg/RenderUVAtlas.svg)

## 同类节点

[将纹理应用到网格](/nodes/11/ApplyTextureToMesh.md) · [烘焙环境光遮蔽](/nodes/11/BakeAmbientOcclusion.md) · [从网格烘焙法线贴图](/nodes/11/BakeNormalMapFromMesh.md) · [从体素烘焙纹理](/nodes/11/BakeTextureFromVoxel.md) · [网格纹理转图像](/nodes/11/MeshTextureToImage.md) · [展开网格 UV](/nodes/11/UnwrapMesh.md)
