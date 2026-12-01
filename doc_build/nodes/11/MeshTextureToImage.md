> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 网格纹理转图像（MeshTextureToImage）

<div class="node-meta"><code>MeshTextureToImage</code><span>3d/texturing</span><span>角色：图像处理</span></div>

此节点提取网格的烘焙纹理，并将其作为独立图像返回：基础颜色、金属度、粗糙度、环境光遮蔽和法线贴图。未烘焙的纹理通道会以中性默认值返回——环境光遮蔽为白色，法线贴图为纯蓝色。

## 参数

| 参数     | 类型        | 默认 / 范围 | 说明              |
| ------ | --------- | ------- | --------------- |
| `mesh` | MESH · 网格 | —（连线输入） | MESH，含顶点/面片/材质。 |

## 输出

| 输出         | 类型    | 说明 |
| ---------- | ----- | -- |
| base_color | IMAGE | 图像 |
| metallic   | IMAGE | 图像 |
| roughness  | IMAGE | 图像 |
| occlusion  | IMAGE | 图像 |
| normal_map | IMAGE | 图像 |

## 怎么接

- **上游**：Load3D / 3D 生成模型
- **下游**：VAEEncode / SaveImage / 下一个图像节点
- **接线**：接在 LoadImage 或 VAEDecode 之后，处理结果再交给 VAEEncode（重绘）、SaveImage（出图）或下一个图像节点；这类节点可以任意串联成处理流水线。

## 使用案例

属于「图像处理」类节点，向下游提供图像数据。从 `mesh` 开始填就能跑起来。典型接法：`Load3D` → 本节点 → `VAEEncode`。输出类型是 IMAGE，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![MeshTextureToImage 端口与连线示意](/svg/MeshTextureToImage.svg)

## 同类节点

[将纹理应用到网格](/nodes/11/ApplyTextureToMesh.md) · [烘焙环境光遮蔽](/nodes/11/BakeAmbientOcclusion.md) · [从网格烘焙法线贴图](/nodes/11/BakeNormalMapFromMesh.md) · [从体素烘焙纹理](/nodes/11/BakeTextureFromVoxel.md) · [渲染 UV 图集](/nodes/11/RenderUVAtlas.md) · [展开网格 UV](/nodes/11/UnwrapMesh.md)
