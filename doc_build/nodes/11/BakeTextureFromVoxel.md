> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 从体素烘焙纹理（BakeTextureFromVoxel）

<div class="node-meta"><code>BakeTextureFromVoxel</code><span>3d/texturing</span><span>角色：图像处理</span></div>

此节点使用网格现有的 UV 布局将 PBR 纹理烘焙到 3D 网格上。它在 UV 空间中对网格进行光栅化，并在每个纹素处从稀疏体素体积中采样颜色和材质属性，输出基础颜色图像以及金属度和粗糙度贴图。它不会展开网格，因此必须在上游连接一个 UV 展开节点；生成的图像旨在与 ApplyTextureToMesh 中的同一网格配对，以保存为 GLB。

## 参数

| 参数                   | 类型        | 默认 / 范围    | 说明                                              |
| -------------------- | --------- | ---------- | ----------------------------------------------- |
| `mesh`               | MESH · 网格 | —（连线输入）    | 要烘焙纹理的 3D 网格。必须已经有 UV 布局；必须在上游连接 UV 展开节点。       |
| `voxel_colors`       | VOXEL     | —（连线输入）    | 包含每体素颜色和可选 PBR 属性（金属度和粗糙度通道）的稀疏体素体积。            |
| `texture_size`       | INT       | 64 \~ 8192 | 正方形 UV 图集分辨率（显示名称为 "resolution"，默认值为 2048）。     |
| `reference_mesh`（选填） | MESH · 网格 | —（连线输入）    | 可选的高密度、简化前网格；在采样前将每个纹素反投影到其真实表面，从而消除粗糙网格上的分面烘焙。 |

## 输出

| 输出         | 类型    | 说明 |
| ---------- | ----- | -- |
| base_color | IMAGE | 图像 |
| metallic   | IMAGE | 图像 |
| roughness  | IMAGE | 图像 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `mesh`、`voxel_colors`、`texture_size`（2048） 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![BakeTextureFromVoxel 端口与连线示意](/svg/BakeTextureFromVoxel.svg)

## 同类节点

[将纹理应用到网格](/nodes/11/ApplyTextureToMesh.md) · [烘焙环境光遮蔽](/nodes/11/BakeAmbientOcclusion.md) · [从网格烘焙法线贴图](/nodes/11/BakeNormalMapFromMesh.md) · [网格纹理转图像](/nodes/11/MeshTextureToImage.md) · [渲染 UV 图集](/nodes/11/RenderUVAtlas.md) · [展开网格 UV](/nodes/11/UnwrapMesh.md)
